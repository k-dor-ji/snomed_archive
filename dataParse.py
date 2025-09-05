import sqlite3
import random

# Receives user input and checks for ID or name for further data parsing, includes some data validation methods
def concept_input():
    flag = False
    input_type = 0
    user_input = ""
    while not flag:
        user_input = input("Enter a concept ID or complete name: ")
        #Determines the type of input to supplmenet the ID validation function, which will be used to find either the concept number or term in the description.db
        if user_input.isdigit():
            flag = True
            input_type = 1
        elif (any(char.isalpha() for char in user_input) or any(char in ('(', ')') for char in user_input)) and not any(
                char.isdigit() for char in user_input):
            flag = True
        if not flag:
            print("Please enter a valid input: \n")
    return user_input, input_type

# Maintains capitalization of the first letter and converts the remaining alphabetical characters to lowercase
def lowercase_except_first(text):
    result = ''
    first_letter = True

    for char in text:
        if char.isalpha():
            if first_letter:
                result += char.upper()
                first_letter = False
            else:
                result += char.lower()  # Convert other letters to lowercase
        else:
            result += char

    return result

# Validates a concept ID or a term from two databases, returns the input along with  boolean flag determining the type of input
def id_validation(concept, input_type):
    valid_flag = False
    if input_type:
        conn = sqlite3.connect('db/concept.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Concept WHERE id = ? AND active = 1 ", (concept,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result is not None:
            result = result[0]
            valid_flag = True
        else:
            return valid_flag
    else:
        conn = sqlite3.connect('db/description.db')
        cursor = conn.cursor()
        current = lowercase_except_first(concept)
        cursor.execute("SELECT * FROM Description WHERE term = ? AND active = 1 ", (current,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result is not None:
            result = result[2]
            valid_flag = True
        else:
            return valid_flag

    return result, valid_flag

# Retrieves and prints the fully specified name of a concept from the description.db database and returns it as a string as long as the input_type parameter is true
def print_name(concept, input_type):
    #Specific identifier for FSN in description.db
    fully_specified_name = '900000000000003001'
    if input_type:
        conn = sqlite3.connect('db/description.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Description WHERE conceptId = ? AND active = 1 AND typeId = 900000000000003001 ",
                       (concept,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        result = result[4]
        result = "The title of the concept is: " + result
        return result
    return ""

# Retrieves the parent concepts of a given concept ID from two databases, extracts their descriptions, sorts them alphabetically, prints them, and returns them as a list.
def parent_concept(concept_id):
    parent_term = []
    conn = sqlite3.connect('db/relationship.db')
    cursor = conn.cursor()
    #Appropriate conditions are set based on snomedct database structure to retrieve the correct relationship ID
    cursor.execute("SELECT * FROM Relation WHERE sourceId = ? AND active = 1 AND typeID = 116680003", (concept_id,))
    result = cursor.fetchall()
    for item in result:
        parent_term.append(item[3])
    cursor.close()
    conn.close()
    conn = sqlite3.connect('db/description.db')
    cursor = conn.cursor()
    result = []
    #Description.db is accessed to further retrieve the term of the relationship found above
    for parent in parent_term:
        cursor.execute("SELECT * FROM Description WHERE conceptId = ? AND active = 1 AND typeId = 900000000000003001",
                       (parent,))
        current_parent_row = cursor.fetchone()
        result.append(current_parent_row[4])
    cursor.close()
    conn.close()
    result.sort()
    print("The parent(s) of the concept is/are (" + str(len(result)) + "): ")
    for parent in result:
        print(parent)
    return result

# Retrieves the children concepts of a given concept ID from two databases, extracts their descriptions, sorts them alphabetically, prints them, and returns them as a list.
def children_concept(concept_id):
    children_term = []
    conn = sqlite3.connect('db/relationship.db')
    cursor = conn.cursor()
    #Appropriate conditions are set based on snomedct database structure to retrieve the correct relationship ID
    cursor.execute("SELECT * FROM Relation WHERE destinationId = ? AND active = 1 AND typeID = 116680003",
                   (concept_id,))
    result = cursor.fetchall()
    for item in result:
        children_term.append(item[2])
    cursor.close()
    conn.close()
    conn = sqlite3.connect('db/description.db')
    cursor = conn.cursor()
    result = []
    #Description.db is accessed to further retrieve the term of the relationship found above
    for children in children_term:
        cursor.execute("SELECT * FROM Description WHERE conceptId = ? AND active = 1 AND typeId = 900000000000003001",
                       (children,))
        current_children_row = cursor.fetchone()
        result.append(current_children_row[4])
    cursor.close()
    conn.close()
    result.sort()
    print("The children of the concept is/are (" + str(len(result)) + "): ")
    for children in result:
        print(children)
    return result

# Retrieves the lateral relationships of a given concept ID from two databases, extracts their descriptions and types, sorts them alphabetically, prints them with additional information, and returns them as a list
def lateral_relationship(concept_id):
    lateral_term = []
    lateral_group = []
    lateral_type = []
    #Creates a connection using sqlite to the relationship database
    conn = sqlite3.connect('db/relationship.db')
    cursor = conn.cursor()
    #Appropriate conditions are set based on the structure of snomedct to retrieve the relationship information
    cursor.execute("SELECT * FROM Relation WHERE sourceId = ? AND active = 1 AND typeId != 116680003",
                   (concept_id,))
    result = cursor.fetchall()
    for item in result:
        lateral_term.append(item[3])
        lateral_group.append(item[4])
        lateral_type.append(item[5])
    cursor.close()
    conn.close()
    conn = sqlite3.connect('db/description.db')
    cursor = conn.cursor()
    result = []
    result_type = []
    #Retrieve the term of the lateral relationships from the description.db file
    for cid in lateral_term:
        cursor.execute("SELECT * FROM Description WHERE conceptId = ? AND active = 1 AND typeId = 900000000000003001 ",
                       (cid,))
        current_row = cursor.fetchone()
        result.append(current_row[4])
    for cid in lateral_type:
        cursor.execute("SELECT * FROM Description WHERE conceptId = ? AND active = 1 AND typeId = 900000000000003001 ",
                       (cid,))
        current_row = cursor.fetchone()
        result_type.append(current_row[4])
    cursor.close()
    conn.close()
    result.sort()

    print("The lateral relationships are (" + str(len(result)) + "): ")

    for i in range(0, len(lateral_group)):
        print("Group " + str(lateral_group[i]) + ": " + str(result_type[i]) + " → " +
              str(result[i]))
    return result

#Retrieves the parent relationships and counts the occurences
def parent_concept_counter(concept_id):
    # Connect to the relationship database
    conn = sqlite3.connect('db/relationship.db')
    cursor = conn.cursor()

    # Retrieve the parent concept IDs
    cursor.execute("SELECT * FROM Relation WHERE sourceId = ? AND active = 1 AND typeID = 116680003", (concept_id,))
    result = len(cursor.fetchall())
    cursor.close()
    conn.close()
    return result

#Retrieves the children relationships and counts the occurences
def children_concept_counter(concept_id):
    # Connect to the relationship database
    conn = sqlite3.connect('db/relationship.db')
    cursor = conn.cursor()
    # Retrieve the child concept IDs
    cursor.execute("SELECT * FROM Relation WHERE destinationId = ? AND active = 1 AND typeID = 116680003",
                   (concept_id,))
    result = len(cursor.fetchall())
    cursor.close()
    conn.close()
    # Return the count of unique children concepts found
    return result

#Retrieves the lateral relationships and counts the occurences
def lateral_relationship_counter(concept_id):

    #Creates a connection using sqlite to the relationship database
    conn = sqlite3.connect('db/relationship.db')
    cursor = conn.cursor()

    #Appropriate conditions are set based on the structure of snomedct to retrieve the relationship information
    cursor.execute("SELECT * FROM Relation WHERE sourceId = ? AND active = 1 AND typeId != 116680003",
                   (concept_id,))
    result = len(cursor.fetchall())
    cursor.close()
    conn.close()
    return result

#Searches through the merged concepts table in concept.db and returns terms with the tag that are active
def search_concepts_by_tag(tag):
    try:
        # Connect to the SQLite database
        conn = sqlite3.connect('db/concept.db')
        cursor = conn.cursor()

        # Define the search query
        search_query = f"""
            SELECT term
            FROM MergedConcepts
            WHERE term LIKE '%({tag})' AND active = 1
        """

        # Execute the search query
        cursor.execute(search_query)

        # Fetch and return the results
        results = cursor.fetchall()
        return results

    except sqlite3.Error as e:
        print("Error:", e)
        return None

    finally:
        # Close the cursor and connection
        cursor.close()
        conn.close()

#Shuffles and returns the list that is retrieved from the search_concepts_by_tag function
def shuffle(input_list):
    # Shuffle the input list
    random.shuffle(input_list)

    # return the first 50 elements
    return input_list[:min(50, len(input_list))]

#Checks for one word difference between phrases
def word_difference(words):
    matches = []

    # Iterate through each word in the list
    for i, word1 in enumerate(words):
        # Iterate through the remaining words in the list
        for j in range(i + 1, len(words)):
            word2 = words[j]

            # Split the words into units (words)
            units1 = word1.split()
            units2 = word2.split()

            # Check if the number of units is the same
            if len(units1) == len(units2):
                diff_count = 0

                # Compare units
                for unit1, unit2 in zip(units1, units2):
                    if unit1 != unit2:
                        diff_count += 1

                # If the words differ by only one word, add them to the matches list
                if diff_count == 1:
                    matches.append((word1, word2))

    return matches

def main():
    tag = input("Enter a tag: ")
    results = search_concepts_by_tag(tag)
    for phrase in results:
        print(phrase)
    print('\n')
    shuffled = shuffle(results)
    for row in shuffled:
        print(row)
    
    #input_words = ['A B C D', 'A B C E', 'A B B D', 'c c c c', 'myocardial infarction', 'myocardial j']
    #matches = word_difference(input_words)
    #for match in matches:
    #    print(match)

    #print(id_validation("myocardial infarction", False))
    #print(lateral_relationship_counter(""))
#
    #c_input = concept_input()
    #id_bool = id_validation(c_input[0], c_input[1])
#
    #if id_bool:
    #    print(print_name(id_bool[0], c_input[1]))
    #    print('\n')
    #    parent_concept(id_bool[0])
    #    print('\n')
    #    children_concept(id_bool[0])
    #    print('\n')
    #    lateral_relationship(id_bool[0])
    #else:
    #    print("Concept ID is not active.")


if __name__ == "__main__":
    main()


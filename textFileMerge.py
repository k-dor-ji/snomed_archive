import os

def merge_files(directory):
    # Get a list of all files in the directory
    files = os.listdir(directory)
    
    # Continue merging until only one file remains
    while len(files) > 1:
        # Take two files at a time for merging
        for i in range(0, len(files), 2):
            # Get the file paths for merging
            file1_path = os.path.join(directory, files[i])
            # If there's only one file left, just rename it to the final output file
            if i + 1 < len(files):
                file2_path = os.path.join(directory, files[i+1])
                # Read the contents of the files
                with open(file1_path, 'r') as file1, open(file2_path, 'r') as file2:
                    merged_content = file1.read() + '\n' + file2.read()
                # Write the merged content to a new file
                with open(file1_path, 'w') as merged_file:
                    merged_file.write(merged_content)
                # Remove the second file
                os.remove(file2_path)
        # Update the list of files after merging
        files = os.listdir(directory)
    
    print("Merging completed. Final file:", files[0])

# Example usage:
directory_path = 'checks copy'
merge_files(directory_path)

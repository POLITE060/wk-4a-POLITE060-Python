# Read from the original file
with open("original.txt", "r") as infile:
    content = infile.read()

# Modify the content (example: convert to uppercase)
modified_content = content.upper()

# Write to a new file
with open("modified.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been modified and saved as 'modified.txt'")
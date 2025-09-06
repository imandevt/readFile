
# File Read & Write Challenge with Error Handling

# Step 1: Ask the user for a filename
filename = input("Enter the filename you want to read: ")

try:
    # Step 2: Try to open and read the file
    with open(filename, "r") as f:
        content = f.read()

    # Step 3: Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Step 4: Write the modified content into a new file
    with open("modified_" + filename, "w") as f:
        f.write("----- MODIFIED CONTENT -----\n\n")
        f.write(modified_content)

    # Step 5: Print success message
    print(f"✅ Success! A new file 'modified_{filename}' has been created.")

except FileNotFoundError:
    print("❌ Error: The file you entered does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")


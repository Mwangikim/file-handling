# File Read & Write Challenge 🖋️
# Error Handling Lab 🧪
# Author: [Your Name]

def main():
    # Step 1: Ask the user for the filename
    filename = input("Enter the filename to process: ")

    try:
        # Step 2: Try opening and reading the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Step 3: Modify the content (convert to uppercase here)
        modified_content = content.upper()

        # Step 4: Write the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File processed successfully! Modified file saved as '{new_filename}'")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied. You don’t have access to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()

def read_and_write_file():
    try:
        # Ask the user for the filename to read
        input_file = input("Enter the filename to read: ").strip()

        # Try opening the file
        with open(input_file, "r") as file:
            content = file.read()

        # Modify the content (example: make all text uppercase)
        modified_content = content.upper()

        # Write to a new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"✅ File processed successfully! Modified file saved as: {output_file}")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
read_and_write_file()

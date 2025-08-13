def modify_file(input_filename, output_filename):
    try:
        with open(input_filename, 'r') as infile:
            content = infile.read()

        # Modify content (e.g., convert to uppercase)
        modified_content = content.upper()

        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to {output_filename}")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage:
modify_file('input.txt', 'output.txt')

def get_file_content():
    filename = input("Enter the filename to read: ")
    try:
        with open(filename, 'r') as file:
            content = file.read()
        print("File read successfully!")
        return content
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You do not have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    return None

# Example usage:
file_content = get_file_content()
if file_content is not None:
    print(file_content)

def run_file_handling():
    filename = "notes.txt"

    try:
        note1 = input("Enter a short note/message: ")
        with open(filename, "w") as file:
            file.write(note1 + "\n")
        print(f"Successfully saved to {filename}.")

        print("\n--- Reading file content ---")
        with open(filename, "r") as file:
            print(file.read())

        note2 = input("Enter another note to append: ")
        with open(filename, "a") as file:
            file.write(note2 + "\n")

        print("\n--- Updated file content ---")
        with open(filename, "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("Error: The file could not be found.")
    except PermissionError:
        print("Error: You do not have permission to access this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_file_handling()
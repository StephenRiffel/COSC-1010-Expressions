def main():
    filename = input("Enter the file name: ")

    try:
        with open(filename, 'r') as file:
            for count in range(5):
                line = file.readline()

                if line == "":
                    break

                print(line, end="")

    except FileNotFoundError:
        print("File not found.")

main()

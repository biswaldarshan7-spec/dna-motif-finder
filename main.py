def read_file(file_name):
    try:
        with open(file_name,"r") as file:
            dna = file.read()
        return dna 
    except FileNotFoundError:
        return None


file_name = input("Enter the file name: ")
if not file_name:
    print("Input can't be empty.\nPlease enter a file name.")
else:
    dna = read_file(file_name)
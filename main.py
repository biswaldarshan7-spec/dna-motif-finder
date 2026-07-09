def read_file(file_name):
    try:
        with open(file_name,"r") as file:
            dna = file.read()
        return dna 
    except FileNotFoundError:
        return None

def validate_dna(dna):
    dna = dna.upper()
    dna = dna.replace(" ","")
    for letter in dna:
            if letter not in "ATGC":
                 return False, letter
    return True, dna

def find_motif(dna,motif):
    positions = []
    for i in range(len(dna) - len(motif) + 1):
        if dna[i:i+len(motif)] == motif:
            positions.append(i)
    return positions

file_name = input("Enter the file name: ")
if not file_name:
    print("Input can't be empty.\nPlease enter a file name.")
else:
    dna = read_file(file_name)
    if dna is None:
        print("File not found.\nPlease enter a valid file name.")
    else:
        valid_dna,result_dna = validate_dna(dna)
        if not valid_dna:
            print(f"The DNA sequence is not valid. Found {result_dna}.\nOnly letters A,T,G,C are allowed.")
        else:
            cleaned_dna = result_dna
            dna_length = len(cleaned_dna)
            motif = input("Enter motif: ")
            if not motif:
                print("Input can't be empty.\nPlease enter a motif.")
            else:
                valid_motif,result_motif = validate_dna(motif)
                if not valid_motif:
                    print(f"The motif is not valid. Found {result_motif}.\nOnly letters A,T,G,C are allowed.")
                else:
                    cleaned_motif = result_motif
                    motif_length = len(cleaned_motif)
                    if motif_length > dna_length:
                        print("motif length is greater than the DNA length.\nPlease enter a smaller motif.")
                    else:
                        positions = find_motif(cleaned_dna,cleaned_motif)
                        match_count = len(positions)

                        # printing output
                        print("======================================")
                        print("          DNA Motif Finder")
                        print("======================================")
                        print()
                        print(f"DNA Length    : {dna_length}")
                        print(f"Motif         : {cleaned_motif}")
                        print()
                        print(f"Matches Found : {match_count}")
                        print()
                        if match_count == 0:
                            print("No occurrences of motif were found.")
                            print()
                            print("==================================")
                        else:
                            print("Positions (1-based)")
                            print("-------------------")
                            for position in positions:
                                print(position+1)
                            print()
                            print("======================================")
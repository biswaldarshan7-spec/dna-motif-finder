# DNA Motif Finder

A Python bioinformatics project that searches for DNA motifs within a DNA sequence stored in a text file.

## Technologies Used

- Python 3

## Features

- Reads DNA sequences from a text file
- Handles missing files gracefully
- Validates DNA sequences
- Validates DNA motifs
- Ignores spaces
- Accepts lowercase and uppercase letters
- Searches for all occurrences of a DNA motif
- Displays motif positions using 1-based indexing
- Handles motifs longer than the DNA sequence
- Displays a clean analysis report

## Sample Input

The repository includes a sample file named `dna.txt` that you can use to test the program immediately.

Example motif:

```text
GCT
```

## Example Output

```text
======================================
          DNA Motif Finder
======================================

DNA Length    : 57
Motif         : GCT

Matches Found : 7

Positions (1-based)
-------------------
6
11
23
35
44
48
53

======================================
```

## Skills Practiced

- Python functions
- File handling
- Exception handling
- Lists
- Loops
- String slicing
- Input validation
- Algorithm design
- Code reuse
- Refactoring
- Git and GitHub workflow

## Future Improvements

- Support multiple motifs
- Highlight matched sequences
- Search using FASTA files
- Allow overlapping and non-overlapping searches
- Search motifs using regular expressions
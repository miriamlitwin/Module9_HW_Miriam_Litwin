import os

DOCS_DIR = "docs"   #assigns my directory as docs.
poem = []   #assigns my initial poem list to append later on.
reversed_poem = []   #assigns my initial reversed poem list to append later on.

poem_path = os.path.join(DOCS_DIR, "poem.txt")   #assigns my folder "poem.text" to poem path.
reversed_path = os.path.join(DOCS_DIR, "poem2.txt")   #assigns my folder "poem2.txt" to reversed path.

def read():
    """
    Reads the poem into a list, "poem".
    """
    with open(poem_path, "r") as f:   #reads the file located at poem_path.
        for lines in f:
            poem.append(lines)   #appends each line of the poem to a list.
    print(poem)

def reverse():
    """
    Reverses the poem into a list, "reversed_poem" and saves it in a docs folder, "poem2".
    """
    global poem
    for i in range(len(poem) -1, -1, -1):   #reads each line of my poem backwords.
        reversed_poem.append(poem[i])
    print(reversed_poem)

    with open(reversed_path, "w") as f:   #reads the file located at reversed_path.
        f.writelines(reversed_poem)   #writes in my reversed poem.

def append():
    """
    Appends to the reversed poem why I like this poem and my name.
    :return:
    """
    global poem
    with open(reversed_path, "a") as f:   #reads the file located at reversed path and appends my comments.
        f.write("This is one of my favorite poems because it portrays the impression a"
                    " simple smile can have; \n it is more powerful than one might think. \n")
        f.write("Miriam Litwin")

def main():
    """
    Calls the functions in an organized fashion.
    """
    read()
    reverse()
    read()
    append()


if __name__ == "__main__":
    main()
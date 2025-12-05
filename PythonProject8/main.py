import os

DOCS_DIR = "docs"   #assigns my directory as docs.
poem = []   #initializes a poem list to append later on.
reversed_poem = []   #initializes a reversed poem list to append later on.

poem_path = os.path.join(DOCS_DIR, "poem_original.txt")   #assigns my folder "poem_original.txt" to poem path.
reversed_path = os.path.join(DOCS_DIR, "poem_remix.txt")   #assigns my folder "poem_remix.txt" to reversed path.

def read():
    """
    Reads the poem into a list, "poem" and prints it to the screen.
    """
    try:
        with open(poem_path, "r") as f:   #reads the file located at poem_path.
            for line in f:
                 poem.append(line.strip("\n"))  #appends each line of the poem to a list, poem.
    except FileNotFoundError as e:
        print("The file was not found", e)

    poem1_string = "\n".join(poem)  # joins the list with newlines.
    print("-----------------Original Poem-----------------")
    print(poem1_string)   #prints the original poem to the screen.


def reverse():
    """
    Reverses the poem into a list, "reversed_poem".
    """
    global poem
    for i in range(len(poem) -1, -1, -1):
        reversed_poem.append(poem[i].strip("\n"))   #appends the poem reversed to a list, reversed_poem.
    return reversed_poem

def replace_words(reversed_poem):
    """
    Replaces the word "was" with the word "is", saves the new poem in a docs folder, "poem_remix.txt",
    and prints it to the screen.
    """
    for i in range(len(reversed_poem)):
        words = reversed_poem[i].split()   #splits the list of lines into a list of words.
        new_words = ["is" if w.lower() == "was" else w for w in words]   #replaces the word.
        reversed_poem[i] = " ".join(new_words)  #rebuild line
    print(reversed_poem)

    poem2_string = "\n".join(reversed_poem)   #joins the list with newlines.
    try:
        with open(reversed_path, "w") as f:
            f.write(poem2_string)    #stores the remixed poem into a new file, poem_remix.txt.
    except FileNotFoundError as e:
        print("The file was not found", e)

    print("-----------------Remixed Poem-----------------")
    print(poem2_string)   #prints the remixed poem to the screen.


def append():
    """
    Appends to the reversed poem why I like this poem and my name.
    """
    global poem
    with open(reversed_path, "a") as f:   #reads the file located at reversed path and appends my comments.
        f.write("\n")
        f.write("-----""\n")
        f.write("Remixed by: Miriam Litwin""\n")
        f.write("I reversed the lines and changed the word 'was' to the word 'is'""\n")


def main():
    """
    Calls the functions in an organized fashion.
    """
    read()
    reverse()
    replace_words(reversed_poem)
    append()


if __name__ == "__main__":
    main()


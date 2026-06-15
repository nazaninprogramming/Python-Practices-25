""" Retrun Fanction Practices and Making File. """

# Note Return Type :


def greet(first_name):
    """ prints a greeting with the person's first name. """
    print(f"hi {first_name}")


print(greet("Nazanin"))


# Return Type :


def get_greeting(first_name):
    """ prints a greeting with the person's first name. """
    return f"hi {first_name}"


MESSAGE = get_greeting("Nazanin")
print(MESSAGE)
file = open("content.txt", "w",
            encoding="utf-8")
file.write(MESSAGE)

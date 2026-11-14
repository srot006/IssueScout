
# IssueScout - Version 1

print("==============================")
print("       WELCOME TO ISSUESCOUT")
print("==============================")

# Get user information
name = input("\nEnter your name: ")

print("\nHello", name, "!")

# Available programming languages
def show_languages(language_list):
    print("\nHere are the programming languages we support:")

    for lang in language_list:
        print("-", lang)

languages = ["python", "java", "c++", "javascript", "ruby"]
show_languages(languages)

# Check whether a language is supported

def check_language(language):
    if language in languages:
        return True
    else:
        return False


# Ask until the user enters a supported language

while True:

    language = input("\nWhich language do you prefer? ").lower()

    if check_language(language):
        print("Language accepted!")
        print("Finding", language, "projects for you!")
        break

    else:
        print("Sorry! Unsupported language.")
        print("Please try again.")

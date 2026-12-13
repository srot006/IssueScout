from urllib import response

import requests
import webbrowser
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


def search_issues(language):
    url = "https://api.github.com/search/issues"

    print("\nChoose your difficulty:")
    print("1. Good First Issue")
    print("2. Help Wanted")

    choice = input("Enter 1 or 2: ")

    if choice == "1":
      label = "good first issue"
    elif choice == "2":
      label = "help wanted"
    else:
      print("Invalid choice!")
      return

    params = {
        "q": f'is:issue is:open label:"{label}" label:"size: small" -label:claimed language:{language}',
        "per_page": 10,
        "sort":"updated",
        "order":"desc"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()

        print("\nGitHub connection successful!")
        print("Issues found:", data["total_count"])
        print("Showing:", len(data["items"]), "issues")

        for index, issue in enumerate(data["items"], start=1):
            print(f"\n{index}. Title:", issue["title"])

            repo_name = issue["repository_url"].replace(
                "https://api.github.com/repos/", ""
            )
            print("Repository:", repo_name)

            print("Link:", issue["html_url"])

            labels = [item["name"] for item in issue["labels"]]
            print("Labels:", ", ".join(labels))

        choice = input("\nEnter issue number to open (0 to skip): ")

        if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(data["items"]):
                issue_url = data["items"][choice - 1]["html_url"]
                webbrowser.open(issue_url)
                print("Opening issue in your browser!")

            elif choice == 0:
                print("No issue selected.")

            else:
                print("Invalid issue number!")

        else:
            print("Please enter a number!")

    else:
        print("Something went wrong:", response.status_code)

    

# Ask until the user enters a supported language
while True:

    language = input("\nWhich language do you prefer? ").lower()

    if check_language(language):
        print("Language accepted!")
        print("Finding", language, "projects for you!")
        search_issues(language)
        break

    else:
        print("Sorry! Unsupported language.")
        print("Please try again.")


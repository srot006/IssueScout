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



def search_issues(language, page=1):

    url = "https://api.github.com/search/issues"

    # Choose issue difficulty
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

    # Search pages continuously
    while True:

        params = {
            "q": f'is:issue is:open label:"{label}" label:"size: small" -label:claimed language:{language}',
            "per_page": 50,
            "page": page,
            "sort": "updated",
            "order": "desc"
        }
        try:    
          response = requests.get(url, params=params,timeout=10)
        except requests.exceptions.RequestException as e:
         print("Error connecting to GitHub API:", e)
         break 

        if response.status_code == 200:

            data = response.json()
            index = 0
            # Display search information
            print("\nGitHub connection successful!")
            print("Issues found:", data["total_count"])
            print("Page:", page)

            # Display issues
            seen_repositories = set()
            index = 0
            for issue in data["items"]:

                repo_name = issue["repository_url"].replace(
                    "https://api.github.com/repos/", ""
                )
                if repo_name in seen_repositories:
                      continue

                seen_repositories.add(repo_name)
                index += 1
                print(f"\n{index}. Title:", issue["title"])

                print("Repository:", repo_name)
                repo_api_url = issue["repository_url"]

                repo_response = requests.get(repo_api_url, timeout=10)

                if repo_response.status_code == 200:

                   repo_data = repo_response.json()

                   print("Description:", repo_data["description"] or "No description available")
                   print("Stars:", repo_data["stargazers_count"])
                   print("Repository Link:", repo_data["html_url"])
                   print("Language:", repo_data["language"] or "Not specified")
                print("Link:", issue["html_url"])

                labels = [item["name"] for item in issue["labels"]]

                print("Labels:", ", ".join(labels))
            print("Showing:", index, "unique repositories")
            # Check whether issues are available
            if not data["items"]:

                print("No issues found on this page.")

            else:

                # Open a selected issue
                choice = input(
                    "\nEnter issue number to open (0 to skip): "
                )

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

            # Pagination
            if page * 50 < data["total_count"]:

                print("\nNext page available!")

                next_page = input(
                    "Do you want to see the next page? (y/n): "
                )

                if next_page.lower() == "y":

                    page += 1

                    continue

            print("\nEnd of search results.")

            break

        elif response.status_code == 403:
            print("GitHub API rate limit reached!")
            print("Please wait a while and try again.")
            break

        else:
            print("Something went wrong:", response.status_code)
            break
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


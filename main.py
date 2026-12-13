from urllib import response

import requests
import webbrowser

# IssueScout - Version 1

# Available programming languages
languages = ["python", "java", "c++", "javascript", "ruby"]


def show_languages(language_list):
    print("\nHere are the programming languages we support:")

    for lang in language_list:
        print("-", lang)


def main():

    print("==============================")
    print("       WELCOME TO ISSUESCOUT")
    print("==============================")

    # Get user information
    name = input("\nEnter your name: ")

    print("\nHello", name, "!")

    show_languages(languages)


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


# Your existing language-selection loop will go here


# Check whether a language is supported

def check_language(language):
    if language in languages:
        return True
    else:
        return False




def search_issues(language, page=1):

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

    seen_repositories = set()
    pending_issues = []

    api_page = page
    display_page = 1
    total_count = 0
    max_results = 1000

    while True:

        unique_issues = []

        # Collect 10 unique repositories
        while len(unique_issues) < 10:

            # Use already collected issues first
            if pending_issues:
                unique_issues.append(pending_issues.pop(0))
                continue

            # Stop when GitHub results are exhausted
            if (api_page - 1) * 50 >= max_results:
                break

            params = {
                "q": f'is:issue is:open label:"{label}" label:"size: small" -label:claimed language:{language}',
                "per_page": 50,
                "page": api_page,
                "sort": "updated",
                "order": "desc"
            }

            try:
                response = requests.get(
                    url, params=params, timeout=10
                )
            except requests.exceptions.RequestException as e:
                print("Error connecting to GitHub API:", e)
                return

            if response.status_code == 403:
                print("GitHub API rate limit reached!")
                print("Please wait a while and try again.")
                return

            if response.status_code != 200:
                print("Something went wrong:", response.status_code)
                return

            data = response.json()

            total_count = data["total_count"]
            max_results = min(total_count, 1000)

            print("\nGitHub connection successful!")

            # Save only new repositories
            for issue in data["items"]:

                repo_name = issue["repository_url"].replace(
                    "https://api.github.com/repos/", ""
                )

                if repo_name not in seen_repositories:
                    seen_repositories.add(repo_name)
                    pending_issues.append(issue)

            api_page += 1

        print("\nIssues found:", total_count)
        print("Page:", display_page)

        if not unique_issues:
            print("No more unique repositories available.")
            break

        # Display collected repositories
        for index, issue in enumerate(unique_issues, start=1):

            repo_name = issue["repository_url"].replace(
                "https://api.github.com/repos/", ""
            )

            print(f"\n{index}. Title:", issue["title"])
            print("Repository:", repo_name)

            try:
                repo_response = requests.get(
                    issue["repository_url"], timeout=10
                )

                if repo_response.status_code == 200:
                    repo_data = repo_response.json()

                    print("Description:", repo_data["description"] or "No description available")
                    print("Stars:", repo_data["stargazers_count"])
                    print("Repository Link:", repo_data["html_url"])
                    print("Language:", repo_data["language"] or "Not specified")

            except requests.exceptions.RequestException:
                print("Repository details unavailable.")

            print("Link:", issue["html_url"])

            labels = [item["name"] for item in issue["labels"]]
            print("Labels:", ", ".join(labels))

        print("Showing:", len(unique_issues), "unique repositories")

        # Select an issue
        selected = input(
            "\nEnter issue number to open (0 to skip): "
        )

        if selected.isdigit():

            selected = int(selected)

            if 1 <= selected <= len(unique_issues):
                issue_url = unique_issues[selected - 1]["html_url"]
                webbrowser.open(issue_url)
                print("Opening issue in your browser!")

            elif selected == 0:
                print("No issue selected.")

            else:
                print("Invalid issue number!")

        else:
            print("Please enter a number!")

        # Check whether more results may exist
        more_available = (
            bool(pending_issues)
            or (api_page - 1) * 50 < max_results
        )

        if more_available:

            print("\nNext page available!")

            next_page = input(
                "Do you want to see the next page? (y/n): "
            )

            if next_page.lower() == "y":
                display_page += 1
                continue

        print("\nEnd of search results.")
        break

if __name__ == "__main__":
    main()

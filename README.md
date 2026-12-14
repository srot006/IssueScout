
# IssueScout 🔍

**Find beginner-friendly open-source issues and take your first step towards contributing!**

IssueScout is a Python-based tool that helps developers discover beginner-friendly GitHub issues based on their preferred programming language and contribution difficulty.

## 🎯 Project Goal

Contributing to open-source projects can be challenging for beginners, especially when finding suitable issues.

IssueScout simplifies this process by searching GitHub for small, beginner-friendly issues and allowing users to explore and open them directly.

## 🚀 Features

- **Language-Based Search:** Find open GitHub issues based on your preferred programming language.
- **Difficulty Selection:** Choose between Good First Issue and Help Wanted.
- **Small Issue Filtering:** Focus on beginner-friendly issues labelled as small.
- **Exclude Claimed Issues:** Automatically filter out issues labelled as claimed.
- **Unique Repository Filtering:** Display only one issue per repository and avoid duplicates across pages.
- **Smart Pagination:** Automatically fetch additional API pages to collect up to 10 unique repositories per displayed page.
- **Detailed Issue Information:** View issue titles, repository names, descriptions, star counts, programming languages, and labels.
- **Direct Browser Access:** Open your selected GitHub issue directly in your browser.
- **Input Validation:** Handle unsupported languages and invalid selections.
- **API Error Handling:** Handle connection errors, GitHub rate limits, and unsuccessful API responses.
- **Browser-Based Search:** Search GitHub issues directly through your browser without relying on GitHub API availability.
- **Flexible Issue Filtering:** Search by programming language and difficulty without requiring every repository to use the same labels.

## 🛠️ Technologies Used

- Python
- GitHub REST API
- Requests Library
- Webbrowser Module
- Git & GitHub

## ⚙️ How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/srot006/IssueScout.git
   ```

2. Navigate to the project folder:

   ```bash
   cd IssueScout
   ```

3. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the project:

   ```bash
   python main.py
   ```

## 🔍 Search Options

IssueScout provides two ways to find open-source issues:

1. **API Search:** Fetch and display GitHub issues directly in the terminal.
2. **Browser Search:** Open filtered GitHub issue results directly in your browser.

Choose your preferred search method when prompted.


## 📌 Project Status

**Active Development 🚧**

IssueScout is currently being developed, with plans to introduce more features and improve the open-source issue discovery experience.

## 👩‍💻 Author

**Srotoswini**

GitHub: [srot006](https://github.com/srot006)

from main import check_language, filter_unique_repositories

def test_valid_language():
    assert check_language("python") == True

def test_invalid_language():
    assert check_language("randomlanguage") == False
def test_filter_unique_repositories():

    issues = [
        {"repository_url": "https://api.github.com/repos/user/project1"},
        {"repository_url": "https://api.github.com/repos/user/project1"},
        {"repository_url": "https://api.github.com/repos/user/project2"}
    ]

    seen_repositories = set()

    result = filter_unique_repositories(issues, seen_repositories)

    assert len(result) == 2

def test_filter_empty_issues():

    issues = []
    seen_repositories = set()

    result = filter_unique_repositories(issues, seen_repositories)

    assert result == []    
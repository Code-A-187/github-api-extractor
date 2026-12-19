import requests

def main():
    owner = "fastapi"
    repo = "fastapi"

    url = f"https://api.github.com/repos/{owner}/{repo}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        repo_name = data["name"]
        full_name = data["full_name"]
        description = data["description"]

        print("Repository:", repo_name)
        print("Full name:", full_name)
        print("Description:", description)

    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"Request faild: {error}")

if __name__ == "__main__":
    main()
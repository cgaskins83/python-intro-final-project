import requests

API_URL = "https://openlibrary.org/search.json"  


def fetch_data(author):
    """Search Open Library for books by an author.  Returns the raw JSON response, or an empty list on failure."""
    params = {
        "author": author, 
        "fields": "title, author_name, first_publish_year,edition_count",
        "limit": 50,
    }
    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    pass


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_data("zddd")
    if not data:
        return

    print(type(data))
    print(data.keys())
    books = data.get("docs", [])
    print(len(books))
    if books:
        print(books[0])

if __name__ == "__main__":
    main()

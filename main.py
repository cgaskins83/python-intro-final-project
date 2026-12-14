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
    """Pulls the list of only the books we want."""
    books = data.get("docs", [])
    results = []

    for book in books:
        authors = book.get("author_name") or []
        results.append({
            "title": book.get("title", "Unknown title"),
            "author": authors[0] if authors else "Unknown author", 
            "year": book.get("first_publish_year"), 
            "editions": book.get("edition_count", 0), 
        })

    return results    

def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    # TEMPORARY test version. We'll replace this in Step 4.
    data = fetch_data("dickey")
    if not data:
        return

    books = process_data(data)
    if not books:
        print("No books found.")
        return

    print(f"Fetched {len(books)} books.")
    for book in books[:3]:
        print(book)

if __name__ == "__main__":
    main()

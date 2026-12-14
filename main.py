import requests

API_URL = "https://openlibrary.org/search.json"  


def fetch_data(search_type, search_text):
    """Search Open Library for books by an author or title.  Returns the raw JSON response, or an empty list on failure."""
    params = {
        "fields": "title, author_name, first_publish_year,edition_count",
        "limit": 50,
    }

    params[search_type] = search_text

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

def sort_by_year(books):
    """Return books sorted by year"""
    with_year = [book for book in books if book["year"] is not None]
    without_year = [book for book in books if book["year"] is None]

    sorted_books = sorted(with_year, key=lambda book: book["year"])
    for book in without_year:
        sorted_books.append(book)
    return sorted_books

def display_results(books):
    """Print results to the terminal in a readable format."""
    if not books:
        print("No books found.")
        return

    print(f"\n{len(books)} book(s) found: ")
    print("-" * 40)

    for book in books:
        year = book["year"]
        if year is None:
            year = "Unknown"

        print(book["title"])
        print(f"  Author:   {book['author']}")
        print(f"  Year:     {year}")
        print(f"  Editions: {book['editions']:,}")
        print("-" * 40)

def run_search(search_type):
    search_text = input(f"Enter the {search_type} to search for: ").strip()
    if not search_text:
        print("Please type something to search for.")
        return

    data = fetch_data(search_type, search_text)
    if not data: 
        return

    books = sort_by_year(process_data(data))
    display_results(books)

def show_menu():
    print("\nWhat would you like to do?")
    print(" 1. Search for an author")
    print(" 2. Search by title")
    print(" 3. Quit")

def main():
    print("Welcome to the Open Library Book Finder!")
    books = []

    while True: 
        show_menu()
        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            run_search("author")
        elif choice == "2":
            run_search("title")
        elif choice == "3":
            print("Goodbye!")
            break
        else: 
            print(f"'{choice}' is not an option. Please choose 1-3. ")
 


if __name__ == "__main__":
    main()

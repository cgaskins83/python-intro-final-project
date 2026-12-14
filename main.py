import requests
from datetime import datetime
import csv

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

def to_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

def is_valid(book):
    title = book.get("title") or ""
    title = title.strip()
    return title != "" and title != "Unknown title"

def clean_data(books):
    current_year = int(datetime.now().strftime("%Y"))
    valid_books = [book for book in books if is_valid(book)]

    cleaned = []
    seen = set()

    for book in valid_books:
        title = book["title"].strip()

        author = (book.get("author") or "").strip()
        if not author:
            author = "Unknown author"

        key = f"{title.lower()} | {author.lower()}"
        if key in seen: 
            continue
        seen.add(key)

        year = to_int(book.get("year"))
        if year is not None and year > current_year:
            year = None

        editions = to_int(book.get("editions"))
        if editions is None or editions < 0:
            editions = 0

        cleaned.append({
            "title": title, 
            "author": author,
            "year": year, 
            "editions": editions,
        })        

    return cleaned

def make_filename(search_text):
    """Building a csv file name with today's date"""
    today = datetime.now().strftime("%Y-%m-%d")
    name = search_text.strip().lower().replace(" ", "_").replace("/", "-")
    return f"{name}_{today}.csv"

def export_to_csv(records, filename):
    """Create csv from list"""
    if not records:
        print("No records to export.")
        return

    fieldnames = list(records[0].keys())

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print(f"Exported {len(records)} records to {filename}.")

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

def ask_for_search(search_type):
    """Ask user what to search for"""
    search_text = input(f"Enter the {search_type} to search for: ").strip()
    if not search_text:
        print("Please type something to search for.") 
    return search_text       

def run_search(search_type, search_text):
    """Search and show results"""
    data = fetch_data(search_type, search_text)
    if not data: 
        return []

    books = sort_by_year(process_data(data))
    display_results(books)
    return books

def show_menu():
    """Print choices list"""
    print("\nWhat would you like to do?")
    print(" 1. Search for an author")
    print(" 2. Search by title")
    print(" 3. Export last search to CSV")
    print(" 4. Quit")

def main():
    """Runs book finder until user quits"""
    print("Welcome to the Open Library Book Finder!")
    last_books = []
    last_search = ""

    while True: 
        show_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            search_text = ask_for_search("author")
            if search_text:
                last_books = run_search("author", search_text)
                last_search = search_text

        elif choice == "2":
            search_text = ask_for_search("title")
            if search_text:
                last_books = run_search("title", search_text)

        elif choice == "3":
            if not last_books:
                print("There are no search results to export yet. Start with option 1 or 2")
                continue
            cleaned = clean_data(last_books)
            print(f"Cleaned {len(last_books)} records down to {len(cleaned)}.")
            export_to_csv(cleaned, make_filename(last_search))


        elif choice == "4":
            print("Goodbye!")
            break
        
        else: 
            print(f"'{choice}' is not an option. Please choose 1-4. ")
 


if __name__ == "__main__":
    main()

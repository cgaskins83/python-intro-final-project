# Open Library Book Finder

A command-line tool that searches the Open Library by author or by book title and shows the matching books sorted from oldest to newest.

## API

This project uses the [Open Library Search API](https://openlibrary.org/developers/api):

```
https://openlibrary.org/search.json
```

The program sends either an `author` or a `title` query parameter, along with `fields` (to return only title, author, first publish year, and edition count) and `limit=50`. The API is free and does not need an API key.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the program:

```bash
python3 main.py
```

A menu appears with three choices.

## CLI Interactions

- **1. Search by author**: type an author's name to see up to 50 of their books, sorted from oldest to newest. Each book shows its title, first author, first publish year, and number of editions.
- **2. Search by title**: type a book title, or words from a title, to see matching books from any author, sorted from oldest to newest.
- **3. Quit**: exits the program.



## Notes

- Open Library matches the words you type. Searching for an author's last name can return books by several authors, and a title search returns every title containing your words. Typing a full name or full title gives more focused results.
- Each book shows only its first listed author.
- Books with no publish year are shown as "Unknown" and listed at the end.
- **Filter by region** — enter a region name to see all matching records
- **Look up by name** — enter a name to see details for one specific record

# Open Library Book Finder
# Open Library Book Finder

A command-line tool that searches the Open Library by author or by book title and shows the matching books sorted from oldest to newest.
A command-line tool that searches the Open Library by author or by book title and shows the matching books sorted from oldest to newest.

## API

This project uses the [Open Library Search API](https://openlibrary.org/developers/api):

```
https://openlibrary.org/search.json
```

The program sends either an `author` or a `title` query parameter, along with `fields` (to return only title, author, first publish year, and edition count) and `limit=50`. The API is free and does not need an API key.
This project uses the [Open Library Search API](https://openlibrary.org/developers/api):

```
https://openlibrary.org/search.json
```

The program sends either an `author` or a `title` query parameter, along with `fields` (to return only title, author, first publish year, and edition count) and `limit=50`. The API is free and does not need an API key.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/python-intro-final-project.git
   git clone https://github.com/YOUR-USERNAME/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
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

Run the program:

```bash
python3 main.py
python3 main.py
```

A menu appears with four choices.

## CLI Interactions

- **1. Search by author**: type an author's name to see up to 50 of their books, sorted from oldest to newest. Each book shows its title, first author, first publish year, and number of editions.
- **2. Search by title**: type a book title, or words from a title, to see matching books from any author, sorted from oldest to newest.
- **3. Export last search to CSV**: cleans the results of your most recent search and saves them as a CSV file named after your search and today's date (for example, `alice_walker_2026-12-13.csv`).
- **4. Quit**: exits the program.

## Extension Track

I chose **Option B: Data Pipeline**. Option 3 in the menu cleans the most recent search results and exports them to a CSV file using `csv.DictWriter`. A sample export is included in this repository: `alice_walker_YYYY-MM-DD.csv`.

## Data Cleaning Decisions

The CSV includes four fields: title, author, first publish year, and edition count. I left out subjects and co-authors because those are long lists that don't fit well in a single spreadsheet cell, so each book keeps only its first listed author. Books with a missing or blank title are skipped, because a row with no title isn't useful. Books with a missing author are kept and labeled "Unknown author", and repeated books with the same title and author (ignoring capitalization) are removed, keeping the earliest one. Year and edition count are converted to whole numbers with `int()` inside a try/except: a missing, invalid, or future year (checked against today's date with `datetime`) is left blank instead of being set to 0, since 0 would look like a real year, and a missing or invalid edition count becomes 0.

**Decisions I chose not to automate:**
- **Capitalization:** some author names have unusual capitals (for example, "Janet STERNBURG"). I didn't change them, because automatic fixes like `.title()` would break real names such as *bell hooks* or *McCarthy*.
- **Near-duplicates:** *In love & trouble* and *In Love and Trouble* are probably the same book, but "&" and "and" are different text, so they are both kept.


## Video Demo

[Watch the demo] (https://youtu.be/JkGMFFOd0cI)

## Notes

Unexpected input is handled without crashing:
- Choosing anything other than 1–4 shows a message and the menu again.
- Pressing Enter without typing a search shows "Please type something to search for.
- Exporting before a successful search shows a message instead of creating an empty file.
- A search with no matches shows "No books found."

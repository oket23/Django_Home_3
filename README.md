# Literature Library - Dynamic Routing & Redirection

A web application built with Django that serves as a library for writers and their top books. This project demonstrates advanced URL routing techniques, dynamic path parameters, query string processing, and redirection logic.

## Problem Statement
The goal of this project is to implement a multi-page web application with complex routing requirements:
1. **Dynamic Path Parameters:** Handling URLs with variables to fetch specific data (e.g., `/writers/Hemingway/`, `/books/1/`).
2. **Deep Linking:** Structuring URLs logically for nested resources (e.g., `/writers/Hemingway/The_Old_Man_and_the_Sea/`).
3. **Query String Processing:** Parsing GET parameters (`?writers=Hemingway&year=1926`) to filter and display specific data.
4. **Data Validation & Redirects:** Redirecting users gracefully to a parent category when a requested writer, book, or rank is not found, rather than showing a 404 error.

## Technology Stack
- **Backend:** Python, Django 6.0+
- **Frontend:** HTML5, Inline CSS
- **Routing:** Django path converters (`<str:name>`, `<int:rank>`)
- **Logic:** Django `redirect` for handling invalid data requests

## Architecture Overview
The application expands upon basic Django concepts:
1. **Mock Data Layer (`views.py`)**: Utilizes Python dictionaries (`WRITERS`, `TOP_BOOKS`) to simulate a database for writers, their biographies, books, and top rankings.
2. **Redirection Engine (`views.py`)**: Implements logic to verify the existence of data. If a resource is missing (e.g., an invalid author name), it uses `redirect()` to send users to the main `/writers/` directory seamlessly.
3. **Reusable UI Components (`views.py`)**: Implements a `render_page` helper function to inject a consistent navigation bar and page structure into every `HttpResponse`, simulating a base template layout.

## Project Structure
```text
.
├── literature/           # Main application containing the logic
│   ├── urls.py           # App-level routing (path converters)
│   └── views.py          # Functional views, mock data, and redirect logic
├── myproject/            # Django project configuration
│   ├── settings.py       # Global config (registered apps)
│   └── urls.py           # Root URL routing
├── .gitignore            # Git exclusion rules
├── manage.py             # Django project management script
└── README.md             # Project documentation
```

## How to Run Locally

1. Clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # For Windows:
   venv\Scripts\activate
   # For Linux/macOS:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install django
   ```
4. Start the local development server:
   ```bash
   python manage.py runserver
   ```
5. Open your browser and test the routing:
   - **Home:** `http://127.0.0.1:8000/`
   - **Path Variable Test:** `http://127.0.0.1:8000/books/1/` (Should show the #1 book)
   - **Redirect Test:** `http://127.0.0.1:8000/writers/Tolkien/` (Should redirect to the Writers list)
   - **Query String Test:** `http://127.0.0.1:8000/writers/?writers=Hemingway&year=1926` (Should filter books by year)

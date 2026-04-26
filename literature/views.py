from django.http import HttpResponse
from django.shortcuts import redirect

WRITERS = {
    "Hemingway": {
        "name": "Ернест Гемінґвей",
        "bio": "Американський письменник та журналіст, лауреат Нобелівської премії.",
        "books": {
            "The_Old_Man_and_the_Sea": {"title": "Старий і море", "year": 1952},
            "The_Sun_Also_Rises": {"title": "Фієста. І сонце сходить", "year": 1926},
            "For_Whom_the_Bell_Tolls": {"title": "По кому подзвін", "year": 1940}
        }
    },
    "Shakespeare": {
        "name": "Вільям Шекспір",
        "bio": "Видатний англійський драматург та поет.",
        "books": {
            "Hamlet": {"title": "Гамлет", "year": 1601},
            "Romeo_and_Juliet": {"title": "Ромео і Джульєтта", "year": 1597}
        }
    }
}

TOP_BOOKS = {
    1: "«Старий і море» — Ернест Гемінґвей",
    2: "«1984» — Джордж Орвелл",
    3: "«Гамлет» — Вільям Шекспір"
}

def render_page(title, content):
    return HttpResponse(f"""
    <html>
    <head><title>{title}</title></head>
    <body style="font-family: sans-serif; padding: 20px;">
        <nav style="margin-bottom: 20px;">
            <a href="/">Головна</a> | 
            <a href="/writers/">Письменники</a> | 
            <a href="/books/">Топ книг</a>
        </nav>
        <h1>{title}</h1>
        {content}
    </body>
    </html>
    """)


def home(request):
    return render_page("Головна", "<p>Вітаємо у нашій бібліотеці!</p>")


def top_books_list(request):
    html = "<ul>"
    for rank, book in TOP_BOOKS.items():
        html += f"<li><a href='/books/{rank}/'>#{rank} - {book}</a></li>"
    html += "</ul>"
    return render_page("Топ найкращих книг", html)


def writers_list(request):
    writer_query = request.GET.get('writers')
    year_query = request.GET.get('year')

    if writer_query and year_query:
        if writer_query in WRITERS:
            books = WRITERS[writer_query]['books']
            matching_books = [info['title'] for key, info in books.items() if str(info['year']) == year_query]

            if matching_books:
                books_html = "".join([f"<li>{b}</li>" for b in matching_books])
                return render_page(f"Книги {writer_query} за {year_query} рік", f"<ul>{books_html}</ul>")
            else:
                return redirect('writer_detail', name=writer_query)
        else:
            return redirect('writers_list')

    html = "<ul>"
    for slug, data in WRITERS.items():
        html += f"<li><a href='/writers/{slug}/'>{data['name']}</a></li>"
    html += "</ul>"
    return render_page("Письменники", html)


def writer_detail(request, name):
    if name not in WRITERS:
        return redirect('writers_list')

    writer = WRITERS[name]
    html = f"<p><strong>Біографія:</strong> {writer['bio']}</p><h3>Книги:</h3><ul>"
    for book_slug, book_info in writer['books'].items():
        html += f"<li><a href='/writers/{name}/{book_slug}/'>{book_info['title']} ({book_info['year']})</a></li>"
    html += "</ul>"

    return render_page(writer['name'], html)


def top_book_detail(request, rank):
    if rank not in TOP_BOOKS:
        return redirect('top_books_list')

    return render_page(f"Книга №{rank}",
                       f"<p>На {rank}-му місці у нашому рейтингу: <strong>{TOP_BOOKS[rank]}</strong></p>")


def book_by_writer(request, name, book_slug):
    if name not in WRITERS or book_slug not in WRITERS[name]['books']:
        return redirect('writer_detail', name=name)

    book = WRITERS[name]['books'][book_slug]
    html = f"<p><strong>Назва:</strong> {book['title']}</p><p><strong>Рік видання:</strong> {book['year']}</p>"
    return render_page(f"Книга: {book['title']}", html)
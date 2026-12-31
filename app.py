from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

# Temporary storage without database
books = []

HTML = """
<h1>Library Management System</h1>

<form action="/add" method="post">
    <input name="title" placeholder="Book Title" required>
    <input name="author" placeholder="Author" required>
    <button type="submit">Add Book</button>
</form>

<form action="/" method="get">
    <input name="search" placeholder="Search Book">
    <button type="submit">Search</button>
</form>

<h2>Available Books</h2>

<ul>
{% for book in books %}
<li>
    {{ book.title }} - {{ book.author }}
    <a href="/delete/{{ loop.index0 }}">Delete</a>
</li>
{% endfor %}
</ul>
"""

@app.route("/")
def home():
    search = request.args.get("search", "").lower()

    filtered_books = [
        book for book in books
        if search in book["title"].lower()
    ]

    return render_template_string(
        HTML, books=filtered_books
    )


@app.route("/add", methods=["POST"])
def add_book():
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if title and author:
        books.append({
            "title": title,
            "author": author
        })

    return redirect("/")


@app.route("/delete/<int:index>")
def delete_book(index):
    if 0 <= index < len(books):
        books.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

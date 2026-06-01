from flask import Flask, request, jsonify

# REST api for a book list, kept in memory (resets when i stop it).
# shows the basic CRUD pattern without a database to keep it simple.
# pip install flask, then python app.py

app = Flask(__name__)

# my fake "database" is just a list of dicts
books = [
    {"id": 1, "title": "The Pragmatic Programmer", "author": "Hunt & Thomas"},
    {"id": 2, "title": "Clean Code", "author": "Robert Martin"},
]
next_id = 3  # keep track of the next id to hand out


@app.route("/books", methods=["GET"])
def list_books():
    return jsonify(books)


@app.route("/books/<int:bid>", methods=["GET"])
def get_book(bid):
    # find the book with that id
    book = next((b for b in books if b["id"] == bid), None)
    if not book:
        return jsonify({"error": "not found"}), 404
    return jsonify(book)


@app.route("/books", methods=["POST"])
def add_book():
    global next_id
    data = request.json
    book = {"id": next_id, "title": data["title"], "author": data["author"]}
    books.append(book)
    next_id += 1
    return jsonify(book), 201


@app.route("/books/<int:bid>", methods=["DELETE"])
def delete_book(bid):
    global books
    books = [b for b in books if b["id"] != bid]
    return jsonify({"deleted": bid})


if __name__ == "__main__":
    app.run(debug=True)

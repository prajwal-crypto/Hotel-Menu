from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy login credentials
USER_CREDENTIALS = {"username": "admin", "password": "1234"}

# Food menu items
menu = [
    {"id": 1, "name": "Chicken Biryani", "price": 250, "photo": "https://i.ibb.co/nBf1vpb/chicken-biryani.jpg"},
    {"id": 2, "name": "Paneer Butter Masala", "price": 180, "photo": "https://i.ibb.co/f0bP7kk/paneer-butter-masala.jpg"},
    {"id": 3, "name": "Masala Dosa", "price": 80, "photo": "https://i.ibb.co/2M4dmvJ/masala-dosa.jpg"},
    {"id": 4, "name": "Veg Fried Rice", "price": 120, "photo": "https://i.ibb.co/GJxYvMg/veg-fried-rice.jpg"},
    {"id": 5, "name": "Pizza Margherita", "price": 220, "photo": "https://i.ibb.co/ZBZz8N1/pizza-margherita.jpg"},
]

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == USER_CREDENTIALS["username"] and password == USER_CREDENTIALS["password"]:
            session["user"] = username
            session["cart"] = []
            return redirect(url_for("menu_page"))
        else:
            return render_template("login.html", error="Invalid credentials!")
    return render_template("login.html", error=None)

@app.route("/menu")
def menu_page():
    if "user" not in session:
        return redirect(url_for("login"))
    cart_count = len(session.get("cart", []))
    return render_template("menu.html", menu=menu, user=session["user"], cart_count=cart_count)

@app.route("/add_to_cart/<int:item_id>")
def add_to_cart(item_id):
    if "cart" not in session:
        session["cart"] = []
    for item in menu:
        if item["id"] == item_id:
            session["cart"].append(item)
            break
    session.modified = True
    return redirect(url_for("menu_page"))

@app.route("/cart")
def view_cart():
    cart = session.get("cart", [])
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)

if __name__ == "__main__":
    app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy login credentials
USER_CREDENTIALS = {"username": "admin", "password": "1234"}

# Food menu items (all fixed!)
menu = [
    {"id": 1, "name": "Chicken Biryani", "price": 250, "photo": "https://www.thespruceeats.com/thmb/XDBL9gA6A6nYWUdsRZ3QwH084rk=/1500x0/filters:no_upscale():max_bytes(150000):strip_icc()/SES-chicken-biryani-recipe-7367850-hero-A-ed211926bb0e4ca1be510695c15ce111.jpg"},
    {"id": 2, "name": "Paneer Butter Masala", "price": 180, "photo": "https://i.ibb.co/f0bP7kk/paneer-butter-masala.jpg"},
    {"id": 3, "name": "Masala Dosa", "price": 80, "photo": "https://i.ibb.co/2M4dmvJ/masala-dosa.jpg"},
    {"id": 4, "name": "Veg Fried Rice", "price": 120, "photo": "https://i.ibb.co/GJxYvMg/veg-fried-rice.jpg"},
    {"id": 5, "name": "Pizza Margherita", "price": 220, "photo": "https://i.ibb.co/ZBZz8N1/pizza-margherita.jpg"},
    {"id": 6, "name": "Mutton Curry", "price": 300, "photo": "https://i.ibb.co/Xkwn5mN/mutton-curry.jpg"},
    {"id": 7, "name": "Idli Sambar", "price": 60, "photo": "https://i.ibb.co/nDPpTwj/idli-sambar.jpg"},
    {"id": 8, "name": "Fish Fry", "price": 220, "photo": "https://i.ibb.co/Y7fjDT8/fish-fry.jpg"},
    {"id": 9, "name": "Chole Bhature", "price": 100, "photo": "https://i.ibb.co/j4pHJnS/chole-bhature.jpg"},
    {"id": 10, "name": "Dal Tadka", "price": 90, "photo": "https://i.ibb.co/YcQ7ygj/dal-tadka.jpg"},
    {"id": 11, "name": "Butter Naan", "price": 40, "photo": "https://i.ibb.co/Q7RdxjP/butter-naan.jpg"},
    {"id": 12, "name": "Tandoori Chicken", "price": 280, "photo": "https://i.ibb.co/0h2BMLC/tandoori-chicken.jpg"},
    {"id": 13, "name": "Pasta Alfredo", "price": 150, "photo": "https://i.ibb.co/Y0yQ6Jz/pasta-alfredo.jpg"},
    {"id": 14, "name": "Burger & Fries", "price": 180, "photo": "https://i.ibb.co/nf2z5JL/burger-fries.jpg"},
    {"id": 15, "name": "Pizza Veggie", "price": 220, "photo": "https://i.ibb.co/ZBZz8N1/pizza-margherita.jpg"},
    {"id": 16, "name": "Spring Rolls", "price": 120, "photo": "https://i.ibb.co/8Kgy2LQ/spring-rolls.jpg"},
    {"id": 17, "name": "Chicken Shawarma", "price": 160, "photo": "https://i.ibb.co/X7kTtGP/chicken-shawarma.jpg"},
    {"id": 18, "name": "Egg Curry", "price": 110, "photo": "https://i.ibb.co/vDcZ9HB/egg-curry.jpg"},
    {"id": 19, "name": "Pani Puri", "price": 50, "photo": "https://i.ibb.co/tD4bwN7/pani-puri.jpg"},
    {"id": 20, "name": "Samosa", "price": 30, "photo": "https://i.ibb.co/9ySyf8N/samosa.jpg"},
    {"id": 21, "name": "Rasgulla", "price": 40, "photo": "https://i.ibb.co/WcVbydL/rasgulla.jpg"},
    {"id": 22, "name": "Gulab Jamun", "price": 50, "photo": "https://i.ibb.co/DV5S8PG/gulab-jamun.jpg"}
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


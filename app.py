from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy login credentials
USER_CREDENTIALS = {"username": "admin", "password": "1234"}

# Food menu items (all fixed!)
menu = [
    {"id": 1, "name": "Chicken Biryani", "price": 250, "photo": "https://www.thespruceeats.com/thmb/XDBL9gA6A6nYWUdsRZ3QwH084rk=/1500x0/filters:no_upscale():max_bytes(150000):strip_icc()/SES-chicken-biryani-recipe-7367850-hero-A-ed211926bb0e4ca1be510695c15ce111.jpg"},
    {"id": 2, "name": "Paneer Butter Masala", "price": 180, "photo": "https://www.indianhealthyrecipes.com/wp-content/uploads/2021/03/matar-paneer.jpg"},
    {"id": 3, "name": "Masala Dosa", "price": 80, "photo": "https://th.bing.com/th/id/OIP.kXS6IAFLLO0Rl1gz8Bb7dAHaE8?w=285&h=190&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 4, "name": "Veg Fried Rice", "price": 120, "photo": "https://recipesofhome.com/wp-content/uploads/2020/06/veg-fried-rice-recipe.jpg"},
    {"id": 5, "name": "Pizza Margherita", "price": 220, "photo": "https://www.vegrecipesofindia.com/wp-content/uploads/2016/12/margherita-pizza-recipe.jpg"},
    {"id": 6, "name": "Mutton Curry", "price": 300, "photo": "https://www.licious.in/blog/wp-content/uploads/2020/12/Mutton-Curry.jpg"},
    {"id": 7, "name": "Idli Sambar", "price": 60, "photo": "https://shwetainthekitchen.com/wp-content/uploads/2022/01/Idli-Sambar.jpg"},
    {"id": 8, "name": "Fish Fry", "price": 220, "photo": "https://th.bing.com/th/id/OIP.Kn4wigV0swo8pDzYeMDAvwHaFH?w=224&h=180&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 9, "name": "Chole Bhature", "price": 100, "photo":"https://th.bing.com/th/id/OIP.lRgh2-SckqVc3iC38t2alQHaE8?w=300&h=200&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 10, "name": "Dal Tadka", "price": 90, "photo": "https://th.bing.com/th/id/OIP.Fd03nm5ec7KRVhP0g41FbwHaF8?w=230&h=185&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 11, "name": "Butter Naan", "price": 40, "photo": "https://th.bing.com/th/id/OIP.GUmnNFy2LGo3HyiJ1QPwkwHaLH?w=186&h=279&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 12, "name": "Tandoori Chicken", "price": 280, "photo": "https://th.bing.com/th/id/OIP.IZsm5UkA-S74vclelmerBAHaHa?w=198&h=197&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 13, "name": "Pasta Alfredo", "price": 150, "photo": "https://images.aws.nestle.recipes/resized/cc72869fabfc2bdfa036fd1fe0e2bad8_creamy_alfredo_pasta_long_left_1080_850.jpg"},
    {"id": 14, "name": "Burger & Fries", "price": 180, "photo": "https://th.bing.com/th/id/OIP.irfXyioGVdZ6eygxSS-yUwHaE8?w=302&h=201&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"},
    {"id": 15, "name": "Pizza Veggie", "price": 220, "photo": "https://th.bing.com/th/id/R.402f767cfa6f596328f6385a05cf9d01?rik=edvyo0Inr2kZjQ&riu=http%3a%2f%2fwww.vegrecipesofindia.com%2fwp-content%2fuploads%2f2016%2f12%2fclassic-margherita-pizza-recipe.jpg&ehk=pKZYkXzmUqL7imrg6w33iQcdws3dBHpj4ZsUKk3Wz7w%3d&risl=&pid=ImgRaw&r=0"},
    {"id": 16, "name": "Spring Rolls", "price": 120, "photo": "https://www.marionskitchen.com/wp-content/uploads/2019/02/20170828_spring-roll-FB-Live-3-1024x1024.jpg"},
    {"id": 17, "name": "Chicken Shawarma", "price": 160, "photo": "https://dinnerthendessert.com/wp-content/uploads/2021/05/Chicken-Shawarma-10.jpg"},
    {"id": 18, "name": "Egg Curry", "price": 110, "photo": "https://gingerskillet.com/wp-content/uploads/2020/12/IPEggCurry-4.jpg"},
    {"id": 19, "name": "Pani Puri", "price": 50, "photo": "https://tse1.mm.bing.net/th/id/OIP.W4LA8ZeBFHxE3l4ID6SiWwHaHa?rs=1&pid=ImgDetMain&o=7&rm=3"},
    {"id": 20, "name": "Samosa", "price": 30, "photo": "https://tse3.mm.bing.net/th/id/OIP.eAYHR_UAXGHezCIl5S83DgHaEv?rs=1&pid=ImgDetMain&o=7&rm=3"},
    {"id": 21, "name": "Rasgulla", "price": 40, "photo": "https://dudhratan.in/wp-content/uploads/2024/02/632260f1-e174-497a-a01c-157aa76c022e.jpg"},
    {"id": 22, "name": "Gulab Jamun", "price": 50, "photo": "https://th.bing.com/th/id/OIP.CAtBpWIDodCzw7gVR5MS1wHaE-?w=300&h=200&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"}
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


from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from models import db, Product

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///products.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

    if Product.query.count() == 0:
        products = [
            Product(
                name="Brake Pad",
                description="Premium quality brake pad for smooth braking.",
                image="brakepad.jpg"
            ),
            Product(
                name="Oil Filter",
                description="High quality oil filter for engine protection.",
                image="oilfilter.jpg"
            ),
            Product(
                name="Shock Absorber",
                description="Durable shock absorber for comfortable rides.",
                image="shock.jpg"
            )
        ]

        db.session.add_all(products)
        db.session.commit()


@app.route("/")
def home():
    products = Product.query.limit(6).all()
    return render_template("index.html", products=products)


@app.route("/products")
def products():
    products = Product.query.all()
    return render_template("products.html", products=products)


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
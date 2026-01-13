import requests
from flask import Flask, render_template, redirect, url_for
from cafes import Cafes
from cafe import Cafe
from flask_bootstrap import Bootstrap5
from forms import SearchCafe, AddCafe
from werkzeug.exceptions import NotFound

app = Flask("__main__")
app.config["SECRET_KEY"] = "secret"

bootstrap = Bootstrap5(app)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/all")
def get_all():
    url = "http://127.0.0.1:5005" + "/all"

    payload = {}
    headers = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    cafes = Cafes(**response.json())

    return render_template("all.html", cafes=cafes.cafes)


@app.route("/search", methods=["GET", "POST"])
def search():
    form = SearchCafe()

    if form.validate_on_submit():
        url = "http://127.0.0.1:5005" + "/search?loc=" + form.location.data

        payload = {}
        headers = {}

        response = requests.request("GET", url, headers=headers, data=payload)

        if response.status_code == 404:
            raise NotFound(response.json()["error"])

        cafes = Cafes(**response.json())

        print(cafes)

        return render_template("search.html", form=form, cafes=cafes.cafes)

    return render_template("search.html", form=form)


@app.route("/add", methods=["GET", "POST"])
def add():
    form = AddCafe()

    if form.validate_on_submit():
        url = "http://127.0.0.1:5005" + "/add"


        payload = {
            "name": form.name.data,
            "map_url": form.map_url.data,
            "img_url": form.img_url.data,
            "location": form.location.data,
            "seats": form.seats.data,
            "has_toilet": form.has_toilet.data,
            "has_wifi": form.has_wifi.data,
            "has_sockets": form.has_sockets.data,
            "can_take_calls": form.can_take_calls.data,
            "coffee_price": form.coffee_price.data,
        }
        headers = {}

        requests.request("POST", url, headers=headers, data=payload)

        return redirect(url_for("home"))


    return render_template("add.html", form=form)


@app.route("/random")
def get_random():
    url = "http://127.0.0.1:5005" + "/random"

    payload = {}
    headers = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    cafe = Cafe(**response.json()["cafe"])

    return render_template("cafe.html", cafe=cafe)

@app.route("/cafe/<int:id>")
def get_cafe(id):
    url = "http://127.0.0.1:5005" + "/all"

    payload = {}
    headers = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    cafe = response.json()["cafes"]

    print(cafe)

    return render_template("cafe.html", cafe=cafe)


@app.errorhandler(NotFound)
def handle_404_error(error):
    return render_template("error.html", message=error)


if __name__ == "__main__":
    app.run()

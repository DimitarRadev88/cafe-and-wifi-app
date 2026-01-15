import requests
from flask import Flask, render_template, redirect, url_for, request, flash, get_flashed_messages
from cafes import Cafes
from cafe import Cafe
from flask_bootstrap import Bootstrap5
from forms import SearchCafe, AddCafe, UpdatePrice, ReportClosed
from werkzeug.exceptions import NotFound

app = Flask("__main__")
app.config["SECRET_KEY"] = "secret"

bootstrap = Bootstrap5(app)


@app.route("/")
def home():


    if get_flashed_messages():
        flash(get_flashed_messages().pop())

    return render_template("index.html")


@app.route("/all")
def get_all():
    url = "http://127.0.0.1:5005" + "/all"

    payload = {}
    headers = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    cafes = Cafes(**response.json())

    return render_template("all.html", cafes=cafes.cafes_list)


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

        return render_template("search.html", form=form, cafes=cafes.cafes_list)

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

        response = requests.request("POST", url, headers=headers, data=payload)

        flash(response.text)

        return render_template("add.html", form=form)


    return render_template("add.html", form=form)


@app.route("/random")
def get_random():
    url = "http://127.0.0.1:5005" + "/random"

    payload = {}
    headers = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    cafe = Cafe(**response.json()["cafe"])

    return redirect(url_for("get_cafe", cafe_id=cafe.id))

@app.route("/cafe/<int:cafe_id>", methods=["GET", "POST"])
def get_cafe(cafe_id):
    url = "http://127.0.0.1:5005" + "/all"

    payload = {}
    headers = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    cafes =  Cafes(**response.json())

    cafe = None
    for c in cafes.cafes_list:
        if int(c["id"]) == cafe_id:
            cafe = Cafe(**c)

    if not cafe:
        raise NotFound("Cafe not found!")

    form = UpdatePrice()
    if request.method == "GET":
        form.price.data = cafe.coffee_price

    if form.validate_on_submit():

        return redirect(url_for("update", cafe_id=cafe.id, price=form.price.data))

    report_closed = ReportClosed()


    return render_template("cafe.html", cafe=cafe, form=form, report_closed=report_closed)

@app.route("/update/<cafe_id>/<price>", methods=["GET", "PATCH"])
def update(cafe_id, price):

    url = "http://127.0.0.1:5005" +  "/update-price/" + cafe_id

    payload = {}
    headers = {}
    params = {
        "new_price": price
    }

    response = requests.request("PATCH", url, headers=headers, data=payload, params=params)

    flash(response.text)
    return redirect(url_for("get_cafe", cafe_id=cafe_id))

@app.route("/delete/<cafe_id>", methods=["POST"])
def delete(cafe_id):
    url = "http://127.0.0.1:5005" + "/report-closed/" + cafe_id

    params = {
        "api_key": "TopSecretAPIKey"
    }
    payload = {}
    headers = {}

    response = requests.request("DELETE", url, headers=headers, data=payload, params=params)

    flash(response.text)

    return redirect(url_for("home"))


@app.errorhandler(NotFound)
def handle_404_error(error):
    return render_template("error.html", message=error)


if __name__ == "__main__":
    app.run()

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, BooleanField
from wtforms.validators import DataRequired, URL


class SearchCafe(FlaskForm):
    location = StringField(label="Location", render_kw={"placeholder": "Sofia"})
    button = SubmitField(label="Search")


class UpdatePrice(FlaskForm):
    price = StringField(label="Price", validators=[DataRequired()], render_kw={"placeholder": "£2.60"})
    button = SubmitField(label="Update")

class ReportClosed(FlaskForm):
    button = SubmitField(label="Report Closed", render_kw={"class": "btn btn-danger"})


class AddCafe(FlaskForm):
    name = StringField(label="Name", validators=[DataRequired()], render_kw={"placeholder": "StarSucks"})
    map_url = StringField(label="Google Maps URL", validators=[DataRequired(), URL()], render_kw={
        "placeholder": "https://www.google.com/maps/place/Old+Spike+Roastery/@51.4651552,-0.0666088,17z/data=!4m12!1m6!3m5!1s0x487603a3a7dd838d:0x4105b39b30a737cf!2sOld+Spike+Roastery!8m2!3d51.4651552!4d-0.0666088!3m4!1s0x487603a3a7dd838d:0x4105b39b30a737cf!8m2!3d51.4651552!4d-0.0666088"})
    img_url = StringField(label="Image URL", validators=[DataRequired(), URL()], render_kw={
        "placeholder": "https://lh3.googleusercontent.com/p/AF1QipOFimpFQmUORVGg0ER3lrfEiEnKpnYJck5guFqC=s0"})
    location = StringField(label="Location", validators=[DataRequired()], render_kw={"placeholder": "Sofia"})
    seats = StringField(label="Seats", validators=[DataRequired()], render_kw={"placeholder": "10-20"})
    has_toilet = BooleanField(label="Toilets")
    has_wifi = BooleanField(label="WiFi")
    has_sockets = BooleanField(label="Sockets")
    can_take_calls = BooleanField(label="Call Taking")
    coffee_price = StringField(label="Coffee Price", validators=[DataRequired()], render_kw={"placeholder": "£2.60"})
    button = SubmitField(label="Submit")

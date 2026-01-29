from flask import Flask, render_template, request
from db import init_db
from host import add_host
from search import search_location
from booking import book_slot
from earnings import total_earnings

app = Flask(__name__)


init_db()

try:
    add_host("Market Square", 50, 2)
    add_host("Market Square", 40, 1)
    add_host("City Center", 30, 3)
except:
    pass


@app.route('/', methods=['GET', 'POST'])
def home():
    status = None
    results = []

    if request.method == 'POST':
        location = request.form['location']
        status, results = search_location(location)

    income = total_earnings()
    return render_template("index.html",
                           status=status,
                           results=results,
                           income=income)


@app.route('/add_host', methods=['POST'])
def add_host_route():
    location = request.form['location']
    rate = int(request.form['rate'])
    slots = int(request.form['slots'])

    add_host(location, rate, slots)
    return "Host Added Successfully <br><a href='/'>Go Back</a>"


@app.route('/book/<int:host_id>')
def book(host_id):
    book_slot(host_id, 1)
    return "Booking Successful <br><a href='/'>Go Back</a>"


if __name__ == '__main__':
    app.run(debug=True)

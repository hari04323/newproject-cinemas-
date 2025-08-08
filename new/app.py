from flask import Flask, render_template, request, redirect, url_for, session
from flask_mysqldb import MySQL
import MySQLdb.cursors

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# ----------------------
# MySQL Configuration
# ----------------------
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Soorya@0213'  # change if needed
app.config['MYSQL_DB'] = 'vetri_cinemas'
mysql = MySQL(app)

# ----------------------
@app.route('/', methods=["GET"])
def index():
    return render_template("index1.html", username=session.get('username', 'Guest'))

# ----------------------
# Home Page
# ----------------------
@app.route('/home')
def home():
    if 'username' in session:
        return render_template("index1.html", username=session['username'])
    return redirect(url_for('login'))

# ----------------------
# Movie Page
# ----------------------
@app.route('/movie_page')
def movie_page():
    movies = {
        "jurassic_world": {
            "movie_image": "jurassic.jpg",
            "movie_title": "Jurassic World",
            "movie_details": "🎬 Thriller | 🕒 3h | 🌐 English <br>🎥 4K Laser Projection | 🎧 Dolby Atmos",
            "showtimes": ["10:00 AM", "1:30 PM", "5:00 PM", "8:30 PM"]
        },
        "kubera": {
            "movie_image": "kubera.jpg",
            "movie_title": "kubera",
            "movie_details": "🎬 Action | 🕒 2h 45m | 🌐 Tamil <br>🎥 4K Laser Projection | 🎧 Dolby Atmos",
            "showtimes": ["10:00 AM", "1:30 PM", "5:00 PM", "8:30 PM"]
        },
        "3bhk": {
            "movie_image": "3bhk.jpg",
            "movie_title": "3BHK",
            "movie_details": "🎬 Thriller | 🕒 2h 50m | 🌐 Tamil <br>🎥 4K Laser Projection | 🎧 Dolby Atmos",
            "showtimes": ["10:00 AM", "1:30 PM", "5:00 PM", "8:30 PM"]
        }
    }
    movie_key = request.args.get('movie', '3bhk')
    movie = movies.get(movie_key, movies['3bhk'])
    return render_template(
        'movie page.html',
        movie_image=movie['movie_image'],
        movie_title=movie['movie_title'],
        movie_details=movie['movie_details'],
        showtimes=movie['showtimes'],
        movie_name=movie_key
    )

# ----------------------
# Booking Seat Page
# ----------------------
@app.route('/booking')
def booking_seat():
    movie = request.args.get("movie", "3BHK")
    time = request.args.get("time", "10:00 AM")
    return render_template("booking seat.html", movie=movie, time=time)

# ----------------------
# Payment Page
# ----------------------
@app.route('/payment', methods=["POST"])
def payment():
    try:
        movie = request.form['movie']
        time = request.form['time']
        date = request.form['date']
        seats = request.form['seats']
        amount = request.form['amount']
    except KeyError:
        return "Missing form data", 400
    return render_template("payment.html", movie=movie, time=time, date=date, seats=seats, amount=amount)

# ----------------------
# Confirmation Page + Store Booking
# ----------------------
@app.route('/confirmation', methods=["POST"])
def confirmation():
    try:
        movie = request.form['movie']
        time = request.form['time']
        date = request.form['date']
        seats = request.form['seats']
        amount = request.form['amount']
    except KeyError:
        return "Missing form data", 400
    username = session.get('username', 'guest')

    # Insert into bookings table
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute(
        "INSERT INTO bookings (username, movie, show_time, show_date, seats, amount) VALUES (%s, %s, %s, %s, %s, %s)",
        (username, movie, time, date, seats, amount)
    )
    mysql.connection.commit()
    cursor.close()

    return render_template("confirmation.html", movie=movie, time=time, date=date, seats=seats, amount=amount)

# ----------------------
# Logout Route
# ----------------------
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# ----------------------
# Run the App
# ----------------------
if __name__ == "__main__":
    print("Open your browser and go to: http://127.0.0.1:5000/")
    app.run(debug=True)
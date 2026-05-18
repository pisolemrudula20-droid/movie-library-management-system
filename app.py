from flask import Flask, render_template, request, redirect
from models import db, Movie

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def home():

    search = request.args.get('search')
    genre = request.args.get('genre')
    page = request.args.get('page', 1, type=int)

    movies = Movie.query

    if search:
        movies = movies.filter(
            Movie.title.contains(search)
        )

    if genre:
        movies = movies.filter_by(
            genre=genre
        )

    movies = movies.paginate(
        page=page,
        per_page=3
    )

    return render_template(
        'index.html',
        movies=movies
    )

@app.route('/add', methods=['GET', 'POST'])
def add_movie():

    if request.method == 'POST':

        title = request.form['title']
        genre = request.form['genre']
        rating = request.form['rating']
        year = request.form['year']
        description = request.form['description']

        new_movie = Movie(
            title=title,
            genre=genre,
            rating=rating,
            year=year,
            description=description
        )

        db.session.add(new_movie)
        db.session.commit()

        return redirect('/')
    return render_template('add.html')

    
@app.route('/delete/<int:id>')
def delete_movie(id):

    movie = Movie.query.get_or_404(id)

    db.session.delete(movie)
    db.session.commit()

    return redirect('/')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_movie(id):

    movie = Movie.query.get_or_404(id)

    if request.method == 'POST':

        movie.title = request.form['title']
        movie.genre = request.form['genre']
        movie.rating = request.form['rating']
        movie.year = request.form['year']
        movie.description = request.form['description']

        db.session.commit()

        return redirect('/')

    return render_template('edit.html', movie=movie)


if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
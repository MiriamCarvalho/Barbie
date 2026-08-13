import csv
# from crypt import methods

from flask import Flask, jsonify

app = Flask(__name__)

# @app.route('/')
# def hello_world():
#     return 'Hello World!'

# @app.route('/json', methods=['GET'])
# def send_json():
#     data = {'message': 'Hello World!', 'status': 'success'}
#     return jsonify(data)
movie_list = []
with open('barbie.csv', 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        movie_list.append(row)
@app.route('/movie', methods=['GET'])
def barbie_movies():
    return jsonify(movie_list)


# Endpoint to get one movie
@app.route("/movie/<int:movie_id>")
def get_movie(movie_id):

    if movie_id < 1 or movie_id > len(movie_list):
        return jsonify({"error": "Movie not found"}), 404

    movie = movie_list[movie_id - 1]

    return jsonify(movie)

if __name__ == '__main__':
    app.run(debug=True)

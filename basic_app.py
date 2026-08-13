import csv
from crypt import methods

from flask import Flask, jsonify

app = Flask(__name__)

# @app.route('/')
# def hello_world():
#     return 'Hello World!'

# @app.route('/json', methods=['GET'])
# def send_json():
#     data = {'message': 'Hello World!', 'status': 'success'}
#     return jsonify(data)
movie = []
with open('barbie.csv', 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        movie.append(row)
@app.route('/movie', methods=['GET'])
def barbie_movies():
    return jsonify(movie)

if __name__ == '__main__':
    app.run(debug=True)
import os
from flask import Flask, render_template, request, jsonify
from geopy.distance import geodesic
import data # Import data.py from the same directory

app = Flask(__name__, template_folder='templates', static_folder='static')
print(f'Template folder: {app.template_folder}')
print(f'Static folder: {app.static_folder}')

# Initialize the database
data.initialize_database()

@app.route('/')
def index():
    location = data.get_random_location()
    return render_template('index.html', image_path=location['image_path'], latitude=location['latitude'], longitude=location['longitude'], location_id=location['id'])


@app.route('/guess', methods=['POST'])
def guess():
    # Get latitude and longitude from the form submission
    guessed_lat = float(request.form.get('latitude'))
    guessed_lon = float(request.form.get('longitude'))
    location_id = request.form.get('location_id', type=int)

    if location_id is None:
        return jsonify({'result': 'Error: Location ID not provided.'}), 400

    correct_location_data = data.get_location_by_id(location_id)

    if correct_location_data is None:
        return jsonify({'result': 'Error: Location not found.'}), 404

    correct_lat = correct_location_data['latitude']
    correct_lon = correct_location_data['longitude']

    # Player\'s guessed location
    guessed_location = (guessed_lat, guessed_lon)

    # Correct location from database
    correct_location = (correct_lat, correct_lon)

    # Calculate the distance between the guessed location and the correct location
    distance = geodesic(guessed_location, correct_location).kilometers

    # Check if the guess is within 50 km
    if distance <= 50:
        result = f"Congratulations! You guessed correctly within {distance:.2f} km!"
    else:
        result = f"Wrong guess. You were {distance:.2f} km away."

    return jsonify({'result': result})


if __name__ == '__main__':
    app.run(debug=True)

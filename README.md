# Map-It! Game

A fun, interactive web-based game built with Flask where players guess the location of famous landmarks on a map.

## Features

*   **Dynamic Locations:** Images and their corresponding geographic coordinates are stored in an SQLite database, allowing for easy expansion of game content.
*   **Interactive Map:** Utilizes Leaflet.js to provide an interactive map interface for players to make their guesses.
*   **Distance Calculation:** Calculates the geodesic distance between the player's guess and the correct location.
*   **Auto-Reload:** The game automatically reloads with a new image after a correct guess, encouraging continuous play.

## Setup Instructions

To get this project up and running on your local machine, follow these steps:

### 1. Clone the Repository (if applicable)

If you're setting this up from a GitHub repository, first clone it:

```bash
git clone <repository-url>
cd MapIt_game
```

### 2. Create a Virtual Environment

It's highly recommended to use a Python virtual environment to manage dependencies:

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

*   **Windows (PowerShell):**
    ```bash
    .venv\Scripts\Activate.ps1
    ```
    *If you encounter a script execution error, you might need to adjust your PowerShell execution policy: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`.*
*   **Windows (Command Prompt):**
    ```bash
    .venv\Scripts\activate.bat
    ```
*   **macOS/Linux:**
    ```bash
    source .venv/bin/activate
    ```

### 4. Install Dependencies

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

## Adding Locations

The game uses an SQLite database (`locations.db`) to store image paths and coordinates. You can populate this database using the `locations.csv` file and the `import_locations.py` script.

### 1. Place Images

Ensure you have your actual image files (e.g., `.jpg`, `.png`) in the `static/images` directory. For example:

```
MapIt_game/
├── static/
│   └── images/
│       ├── colosseum.jpg
│       ├── eiffel_tower.jpg
│       └── gandhi_bhawan.jpg
├── locations.csv
└── ...
```

### 2. Update `locations.csv`

Open the `locations.csv` file in the project root and add your location data. The format should be:

```csv
image_path,latitude,longitude
static/images/colosseum.jpg,41.890278,12.492222
static/images/eiffel_tower.jpg,48.858611,2.294990
static/images/gandhi_bhawan.jpg,30.761667,76.771389
# Add more locations here (e.g., 100+ entries)
```
*   **Important:**
    *   `image_path` must be relative to the project root (e.g., `static/images/my_landmark.jpg`).
    *   `latitude` and `longitude` must be in **decimal degrees** format.
        *   South latitudes are negative.
        *   West longitudes are negative.

### 3. Populate the Database

To add the locations from `locations.csv` to your `locations.db` database:

*   **Optional: Clear existing data.** If you want to remove all previous locations from the database before importing new ones, manually delete the `locations.db` file from the project root.
*   **Run the import script:**
    ```bash
    python .venv/import_locations.py
    ```
    This script will create `locations.db` (if it doesn't exist) and populate it with the data from your CSV. You should see a message in the terminal confirming the number of locations added.

## Running the Game

After setting up your locations, you can run the Flask application:

```bash
python app.py
```

The application will start, and you can access it by opening your web browser to `http://127.0.0.1:5000/`.

Enjoy playing Map-It!

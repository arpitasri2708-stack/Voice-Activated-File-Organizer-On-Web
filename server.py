import os
import shutil
from flask import Flask, jsonify, render_template, request, send_from_directory
from flask_cors import CORS

# --- Configuration ---
DIR_A = "directory_a"
DIR_B = "directory_b"
# ---------------------

app = Flask(__name__, template_folder='.')
CORS(app)  # Enable Cross-Origin Resource Sharing for all routes

def setup_directories():
    """Creates the directories and some sample files for testing."""
    os.makedirs(DIR_A, exist_ok=True)
    os.makedirs(DIR_B, exist_ok=True)

    # Create dummy files for testing if they don't exist
    sample_files = ["sample1.txt", "document.pdf", "image.png", "report.docx"]
    for f in sample_files:
        filepath = os.path.join(DIR_A, f)
        if not os.path.exists(filepath):
            try:
                with open(filepath, "w") as file:
                    file.write(f"This is a test file named {f}")
                print(f"Created sample file: {filepath}")
            except IOError as e:
                print(f"Warning: Could not create sample file {f}. Error: {e}")

def get_files():
    """Helper function to get file lists from both directories."""
    try:
        files_a = sorted([f for f in os.listdir(DIR_A) if os.path.isfile(os.path.join(DIR_A, f))])
    except Exception as e:
        print(f"Error reading {DIR_A}: {e}")
        files_a = []

    try:
        files_b = sorted([f for f in os.listdir(DIR_B) if os.path.isfile(os.path.join(DIR_B, f))])
    except Exception as e:
        print(f"Error reading {DIR_B}: {e}")
        files_b = []
        
    return files_a, files_b

# --- API Endpoints ---

@app.route('/')
def index():
    """Serves the main HTML page."""
    return render_template('index.html')

@app.route('/api/files')
def api_get_files():
    """API endpoint to get the current list of files."""
    files_a, files_b = get_files()
    return jsonify({
        'dir_a': {'name': DIR_A, 'files': files_a},
        'dir_b': {'name': DIR_B, 'files': files_b}
    })

@app.route('/api/move', methods=['POST'])
def api_move_file():
    """API endpoint to move a file."""
    data = request.json
    filename = data.get('file')
    direction = data.get('direction')

    if not filename or not direction:
        return jsonify({'success': False, 'message': 'Missing filename or direction.'}), 400

    files_a, files_b = get_files()
    source_path, dest_path = None, None

    if direction == 'right' and filename in files_a:
        source_path = os.path.join(DIR_A, filename)
        dest_path = os.path.join(DIR_B, filename)
    elif direction == 'left' and filename in files_b:
        source_path = os.path.join(DIR_B, filename)
        dest_path = os.path.join(DIR_A, filename)
    else:
        message = f"Cannot move '{filename}': File not in correct source directory."
        return jsonify({'success': False, 'message': message}), 404

    # Perform the move
    try:
        shutil.move(source_path, dest_path)
        message = f"Moved '{filename}' to {direction}."
        print(f"Server: {message}")
        return jsonify({'success': True, 'message': message})
    except Exception as e:
        message = f"Error moving file: {e}"
        print(f"Server: {message}")
        return jsonify({'success': False, 'message': message}), 500

# --- Main execution ---
if __name__ == '__main__':
    setup_directories()
    print(f"Starting Flask server. Open http://127.0.0.1:5000 in your browser.")
    app.run(debug=True, port=5000)


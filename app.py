from flask import Flask, jsonify, request, send_file
from PIL import Image
from io import BytesIO

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>WD3 Assignment 3 Flask API</h1>

    <p>Flask app with 3 routes:</p>

    <ul>
        <li><strong>GET /</strong> - Shows user instructions</li>
        <li><strong>POST /convert</strong> - Converts an image using Pillow</li>
        <li><strong>POST /emojize</strong> - Converts emoji text to using the emoji package</li>
    </ul>
    """

@app.route("/convert", methods=["POST"])
def convert_image():
    # Check if an image file was uploaded
    if "image" not in request.files:
        return jsonify({
            "error": "No image file was uploaded"
        }), 400

    # Get the desired output format the user wants
    output_type = request.form.get("output_type", "").lower()

    # List of supported output formats
    allowed_types = ["png", "jpg", "jpeg", "webp"]

    # Validate that the requested output format is supported
    if output_type not in allowed_types:
        return jsonify({
            "error": "Invalid output type",
            "allowed_types": allowed_types
        }), 400

    # Get the uploaded image file
    image_file = request.files["image"]

    # Create a Pillow Image object from the uploaded file
    image = Image.open(image_file)

    # Convert JPEG images to RGB because JPEG does not support transparency
    if output_type in ["jpg", "jpeg"]:
      image = image.convert("RGB")

    # Save the converted image in memory instead of creating a physical file
    output = BytesIO()

    # Pillow expects "JPEG" instead of "jpg"
    save_format = "JPEG" if output_type in ["jpg", "jpeg"] else output_type.upper()

    # Save the image using the requested format
    image.save(output, format=save_format)

    # Move the file pointer back to the beginnig of the in-memory file
    output.seek(0)

    # Send the converted image back to the user
    return send_file(
        output,
        mimetype=f"image/{output_type}",
        as_attachment=True,
        download_name=f"converted_image.{output_type}"
    )

if __name__ == "__main__":
    app.run(debug=True)
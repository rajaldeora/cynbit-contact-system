from flask import Flask, request, jsonify, send_from_directory
from .database import save_inquiry, get_all_inquiries, delete_inquiry
app = Flask(
    __name__,
    static_folder="../public",
    static_url_path=""
)


@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/admin")
def admin():
    return send_from_directory(app.static_folder, "admin.html")


# Submit a new inquiry
@app.route("/api/inquiries", methods=["POST"])
def add_inquiry():
    try:
        data = request.get_json()

        name = data.get("name")
        email = data.get("email")
        phone = data.get("phone")
        description = data.get("project_description")

        if not name or not email:
            return jsonify({
                "message": "Name and email are required"
            }), 400

        save_inquiry(name, email, phone, description)

        return jsonify({
            "message": "Inquiry submitted successfully!"
        }), 201

    except Exception as e:
        print("Error:", e)
        return jsonify({
            "message": "Something went wrong"
        }), 500


# Display all inquiries
@app.route("/api/inquiries", methods=["GET"])
def get_inquiries():
    try:
        inquiries = get_all_inquiries()
        return jsonify(inquiries)

    except Exception as e:
        print("Error:", e)
        return jsonify({
            "message": "Could not load inquiries"
        }), 500


# Delete an inquiry
@app.route("/api/inquiries/<int:inquiry_id>", methods=["DELETE"])
def remove_inquiry(inquiry_id):
    try:
        deleted = delete_inquiry(inquiry_id)

        if deleted == 0:
            return jsonify({
                "message": "Inquiry not found"
            }), 404

        return jsonify({
            "message": "Inquiry deleted successfully!"
        }), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({
            "message": "Could not delete inquiry"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

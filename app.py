from flask import Flask, request, jsonify, render_template, redirect
from database import db
from models import URL
from datetime import datetime, timezone
import shortuuid

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db.init_app(app)

with app.app_context():
    db.create_all()


# CREATE SHORT URL
@app.route("/shorten", methods=["POST"])
def create_short_url():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL is required"}), 400

    url = data["url"]

    if not url.startswith("http://") and not url.startswith("https://"):
        return jsonify({"error": "Invalid URL, must start with http:// or https://"}), 400

    short_code = shortuuid.ShortUUID().random(length=6)

    new_url = URL(url=url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()

    return jsonify(new_url.to_dict()), 201


# RETRIEVE ORIGINAL URL
@app.route("/shorten/<short_code>", methods=["GET"])
def get_short_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()

    if not url_entry:
        return jsonify({"error": "Short URL not found"}), 404

    url_entry.access_count += 1
    db.session.commit()

    return jsonify(url_entry.to_dict()), 200


# UPDATE SHORT URL
@app.route("/shorten/<short_code>", methods=["PUT"])
def update_short_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()

    if not url_entry:
        return jsonify({"error": "Short URL not found"}), 404

    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL is required"}), 400

    new_url = data["url"]

    if not new_url.startswith("http://") and not new_url.startswith("https://"):
        return jsonify({"error": "Invalid URL, must start with http:// or https://"}), 400

    url_entry.url = new_url
    url_entry.updated_at = datetime.now(timezone.utc)
    db.session.commit()

    return jsonify(url_entry.to_dict()), 200


# DELETE SHORT URL
@app.route("/shorten/<short_code>", methods=["DELETE"])
def delete_short_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()

    if not url_entry:
        return jsonify({"error": "Short URL not found"}), 404

    db.session.delete(url_entry)
    db.session.commit()

    return "", 204


# GET URL STATISTICS
@app.route("/shorten/<short_code>/stats", methods=["GET"])
def get_url_stats(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()

    if not url_entry:
        return jsonify({"error": "Short URL not found"}), 404

    return jsonify(url_entry.to_dict(include_stats=True)), 200

# FRONTEND
@app.route("/")
def index():
    return render_template("index.html")


# REDIRECT 
@app.route("/r/<short_code>")
def redirect_to_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()

    if not url_entry:
        return jsonify({"error": "Short URL not found"}), 404

    url_entry.access_count += 1
    url_entry.updated_at = datetime.now(timezone.utc)
    db.session.commit()

    return redirect(url_entry.url)


# RUN
if __name__ == "__main__":
    app.run(debug=True)
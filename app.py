
from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import os

app = Flask(__name__)

DATASET_PATH = os.path.join("dataset", "plants.csv")


def get_plants():
    if os.path.exists(DATASET_PATH):
        df = pd.read_csv(DATASET_PATH).fillna("")
        return df.to_dict(orient="records")
    return []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/plants")
def plants():
    plant_data = get_plants()
    return render_template("plants.html", plants=plant_data)


@app.route("/plant/<int:plant_id>")
def plant_detail(plant_id):
    plant_data = get_plants()

    for plant in plant_data:
        if int(plant.get("plant_id", 0)) == plant_id:
            return render_template("plant_detail.html", plant=plant)

    return "Plant not found", 404


@app.route("/scan", methods=["GET", "POST"])
def scan():
    if request.method == "POST":
        image = request.files.get("plant_image")

        if image and image.filename:
            return render_template(
                "scan.html",
                prediction="AI model not connected yet",
                confidence=0
            )

    return render_template("scan.html")


@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    return render_template("register.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/admin")
def admin():
    return render_template("admin.html")


# ADD NEW PLANT
@app.route("/admin/add-plant", methods=["GET", "POST"])
def add_plant():
    if request.method == "POST":

        # Read existing CSV
        if os.path.exists(DATASET_PATH):
            df = pd.read_csv(DATASET_PATH).fillna("")
        else:
            return "Plants CSV file not found", 404

        # Generate new plant ID
        if len(df) > 0:
            new_id = pd.to_numeric(
                df["plant_id"], errors="coerce"
            ).max() + 1
        else:
            new_id = 1

        # Collect form information
        new_plant = {
            "plant_id": int(new_id),
            "name_en": request.form.get("name_en", "").strip(),
            "name_mr": request.form.get("name_mr", "").strip(),
            "scientific_name": request.form.get("scientific_name", "").strip(),
            "family": request.form.get("family", "").strip(),
            "description_en": request.form.get("description_en", "").strip(),
            "description_mr": request.form.get("description_mr", "").strip(),
            "traditional_uses_en": request.form.get("traditional_uses_en", "").strip(),
            "traditional_uses_mr": request.form.get("traditional_uses_mr", "").strip(),
            "parts_used_en": request.form.get("parts_used_en", "").strip(),
            "parts_used_mr": request.form.get("parts_used_mr", "").strip(),
            "preparation_en": request.form.get("preparation_en", "").strip(),
            "preparation_mr": request.form.get("preparation_mr", "").strip(),
            "maharashtra_distribution_en": request.form.get("maharashtra_distribution_en", "").strip(),
            "maharashtra_distribution_mr": request.form.get("maharashtra_distribution_mr", "").strip(),
            "habitat_en": request.form.get("habitat_en", "").strip(),
            "habitat_mr": request.form.get("habitat_mr", "").strip(),
            "precautions_en": request.form.get("precautions_en", "").strip(),
            "precautions_mr": request.form.get("precautions_mr", "").strip(),
            "image_path": "",
            "reference_notes": ""
        }

        # Check required fields
        if not new_plant["name_en"] or not new_plant["scientific_name"]:
            return render_template(
                "add_plant.html",
                error="English name and scientific name are required."
            )

        # Add new plant without deleting existing records
        new_row = {column: new_plant.get(column, "") for column in df.columns}
        df.loc[len(df)] = new_row

        df.to_csv(DATASET_PATH, index=False, encoding="utf-8-sig")

        return redirect(url_for("plants"))

    return render_template("add_plant.html")


if __name__ == "__main__":
    app.run(debug=True)

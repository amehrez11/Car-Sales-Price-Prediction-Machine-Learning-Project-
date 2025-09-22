# from flask import Flask, render_template, request, jsonify
# import pandas as pd
# import pickle

# app = Flask(__name__)

# # Load model & scaler
# model = pickle.load(open("model.pkl", "rb"))
# scaler = pickle.load(open("scaler.pkl", "rb"))

# # Load dataset
# df = pd.read_csv("reg_cars_selling.csv")
# df["Brand"] = df["name"].str.split().str[0]
# df["Model"] = df["name"].str.split().str[1:].apply(lambda x: " ".join(x))

# # Build mapping Brand -> Models
# brand_models = df.groupby("Brand")["Model"].unique().apply(list).to_dict()

# @app.route("/")
# def index():
#     # Sales by Brand
#     sales_by_brand = df["Brand"].value_counts().head(10)

#     # Sales by Year
#     sales_by_year = df["year"].value_counts().sort_index()

#     return render_template(
#         "index.html",
#         brands=list(brand_models.keys()),
#         brand_models=brand_models,
#         brand_labels=[str(x) for x in sales_by_brand.index.tolist()],
#         brand_values=[int(x) for x in sales_by_brand.values.tolist()],
#         year_labels=[str(x) for x in sales_by_year.index.tolist()],
#         year_values=[int(x) for x in sales_by_year.values.tolist()]
#     )


# @app.route("/models/<brand>")
# def get_models(brand):
#     return jsonify(brand_models.get(brand, []))

# @app.route("/predict", methods=["POST"])
# def predict():
#     data = request.json
#     year = int(data["year"])
#     km = float(data["km_driven"])
#     engine = float(data["engine"])
#     mileage = float(data["mileage"])

#     X = scaler.transform([[year, km, engine, mileage]])
#     prediction = model.predict(X)[0]

#     return jsonify({"prediction": float(prediction)})

# if __name__ == "__main__":
#     app.run(debug=True, use_reloader=False)

#################################################################################

# from flask import Flask, render_template, request, jsonify
# import pandas as pd
# import pickle

# app = Flask(__name__)

# # Load dataset
# df = pd.read_csv("reg_cars_selling.csv")

# # Extract Brand & Model
# df["Brand"] = df["name"].str.split().str[0]
# df["Model"] = df["name"].str.split().str[1:].apply(lambda x: " ".join(x))

# # Get brand -> models mapping
# brand_models = {}
# for brand in df["Brand"].dropna().unique():
#     brand_models[brand] = sorted(df[df["Brand"] == brand]["Model"].dropna().unique().tolist())

# # Load trained model
# with open("model.pkl", "rb") as f:
#     model = pickle.load(f)

# @app.route("/")
# def index():
    # # Sales by Brand
    # sales_by_brand = df["Brand"].value_counts().head(10)

    # # Sales by Year
    # sales_by_year = df["year"].value_counts().sort_index()

#     return render_template(
#         "index.html",
#         brands=list(brand_models.keys()),
#         brand_models=brand_models,
#         fuel_types=df["fuel"].dropna().unique().tolist(),
#         transmissions=df["transmission"].dropna().unique().tolist(),
#         brand_labels=[str(x) for x in sales_by_brand.index.tolist()],
#         brand_values=[int(x) for x in sales_by_brand.values.tolist()],
#         year_labels=[str(x) for x in sales_by_year.index.tolist()],
#         year_values=[int(x) for x in sales_by_year.values.tolist()]
#     )

# @app.route("/models/<brand>")
# def get_models(brand):
#     return jsonify(brand_models.get(brand, []))

# @app.route("/predict", methods=["POST"])
# def predict():
#     data = request.get_json()

#     input_data = pd.DataFrame([{
#         "year": int(data.get("year", 0)),
#         "engine_num": float(data.get("engine", 0)),
#         "fuel": data.get("fuel", ""),
#         "transmission": data.get("transmission", "")
#     }])

#     prediction = model.predict(input_data)[0]
#     return jsonify({"prediction": float(prediction)})

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle

app = Flask(__name__)

# Load dataset
df = pd.read_csv("reg_cars_selling.csv")

# Extract Brand & Model
df["Brand"] = df["name"].str.split().str[0]
df["Model"] = df["name"].str.split().str[1:].apply(lambda x: " ".join(x))

# Brand -> Models mapping
brand_models = {}
for brand in df["Brand"].dropna().unique():
    brand_models[brand] = sorted(
        df[df["Brand"] == brand]["Model"].dropna().unique().tolist()
    )

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def index():
        # Sales by Brand
    sales_by_brand = df["Brand"].value_counts().head(10)

    # Sales by Year
    sales_by_year = df["year"].value_counts().sort_index()

    return render_template(
        "index.html",
        brands=list(brand_models.keys()),
        brand_models=brand_models,
        fuel_types=df["fuel"].dropna().unique().tolist(),
        transmissions=df["transmission"].dropna().unique().tolist(),
        brand_labels=[str(x) for x in sales_by_brand.index.tolist()],
        brand_values=[int(x) for x in sales_by_brand.values.tolist()],
        year_labels=[str(x) for x in sales_by_year.index.tolist()],
        year_values=[int(x) for x in sales_by_year.values.tolist()]
    )

@app.route("/models/<brand>")
def get_models(brand):
    return jsonify(brand_models.get(brand, []))

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    input_data = pd.DataFrame([{
        "Brand": data.get("brand", ""),
        "Model": data.get("model", ""),
        "fuel": data.get("fuel", ""),
        "transmission": data.get("transmission", "")
    }])

    prediction = model.predict(input_data)[0]
    return jsonify({"prediction": float(prediction)})

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, jsonify, request
from data import products

app = Flask(__name__)

# TODO: Implement homepage route that returns a welcome message

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Products page", "resource enpoint": "/products"}), 200
     # TODO: Return a welcome message

# TODO: Implement GET /products route that returns all products or filters by category

@app.route("/products")
def get_products():
    category = request.args.get("category")
    name = request.args.get("name")
    if category:
        filtered_by_category = [p for p in products if p["category"] == category]
        return jsonify(filtered_by_category), 200
    if name:
        filtered_by_name = [p for p in products if p["name"] == name]
        return jsonify(filtered_by_name), 200
    return jsonify(products), 200
      # TODO: Return all products or filter by ?category=

# TODO: Implement GET /products/<id> route that returns a specific product by ID or 404

@app.route("/products/<int:id>")
def get_product_by_id(id):
    for p in products:
        if p["id"] == id:
            return jsonify(p), 200
    return jsonify({"message": "No product found"}), 404
      # TODO: Return product by ID or 404

if __name__ == "__main__":
    app.run(debug=True)

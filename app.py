from flask import Flask, render_template, request
from pymongo import MongoClient

# Create Flask app
app = Flask(__name__)

# 🔥 MongoDB Atlas connection (REPLACE WITH YOUR LINK)
client = MongoClient("mongodb+srv://uppalapatiyuktha2005_db_user:yeNS4dmN2h7MBQx1@cluster0.sf8iedq.mongodb.net/?appName=Cluster0")
db = client["meal_mate"]

recipes_collection = db["recipes"]
meal_plan_collection = db["meal_plan"]

# Insert recipes (only first time)
if recipes_collection.count_documents({}) == 0:
    recipes_collection.insert_many([
        {"name": "Omelette", "ingredients": ["egg", "salt", "pepper"]},
        {"name": "Tomato Pasta", "ingredients": ["pasta", "tomato", "salt"]},
        {"name": "Veg Salad", "ingredients": ["cucumber", "tomato", "salt"]},
        {"name": "Fried Rice", "ingredients": ["rice", "egg", "salt"]},
        {"name": "Sandwich", "ingredients": ["bread", "tomato", "butter"]},
        {"name": "Maggi", "ingredients": ["noodles", "water", "salt"]},
        {"name": "Paneer Curry", "ingredients": ["paneer", "tomato", "spices"]}
    ])

# 🏠 Home page
@app.route('/')
def home():
    return render_template('index.html')

# 🍽️ Recipe recommendation
@app.route('/recommend', methods=['POST'])
def recommend():
    user_input = request.form['ingredients']
    user_ingredients = [i.strip().lower() for i in user_input.split(',')]

    recipes = list(recipes_collection.find())
    results = []

    for recipe in recipes:
        match = len(set(recipe["ingredients"]) & set(user_ingredients))
        if match > 0:
            results.append((recipe["name"], match))

    results.sort(key=lambda x: x[1], reverse=True)
    results = results[:5]

    return render_template('result.html', results=results)

# 📅 Planner page
@app.route('/planner')
def planner():
    return render_template('planner.html')

# 💾 Save meal plan
@app.route('/save_plan', methods=['POST'])
def save_plan():
    plan = {
        "monday": request.form['monday'],
        "tuesday": request.form['tuesday'],
        "wednesday": request.form['wednesday'],
        "thursday": request.form['thursday'],
        "friday": request.form['friday'],
        "saturday": request.form['saturday'],
        "sunday": request.form['sunday']
    }

    meal_plan_collection.insert_one(plan)

    return render_template('view_plan.html', plan=plan)

# 🚀 Run app (IMPORTANT FOR DEPLOY)
if __name__ == "__main__":
    app.run()
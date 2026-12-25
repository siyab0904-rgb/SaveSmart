from flask import Flask, request, redirect, render_template_string
import csv, os

app = Flask(__name__)
@app.route('/google7280441178433040.html')
def google_verification():
    from flask import send_from_directory
    return send_from_directory(app.root_path, 'google7280441178433040.html')
FILE = "expenses.csv"
expenses = []
pocket_money = 1000.0
budget = 800.0

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    return []

def save_expenses():
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["description", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)

expenses = load_expenses()

PAGE = """
<!doctype html><html><head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SaveSmart</title>
<style>
body{font-family:Arial;background:#eef5ef;color:#244b38;margin:0;padding:18px}
main{max-width:480px;margin:auto}h1{text-align:center;color:#24734b}
.card{background:white;padding:17px;border-radius:15px;margin:14px 0;box-shadow:0 3px 10px #d5e1d7}
input,select,button{box-sizing:border-box;width:100%;padding:13px;margin:7px 0;border:1px solid #b7cdbd;border-radius:9px;font-size:16px}
button{background:#32865b;color:white;border:0;font-weight:bold}.money{font-size:25px;font-weight:bold;color:#24734b}
.item{border-bottom:1px solid #e5eee7;padding:8px 0}
</style></head><body><main>
<h1>🌿 SaveSmart</h1><p style="text-align:center">Spend wisely. Save happily.</p>
<section class="card"><h3>My Dashboard</h3>
<p>Pocket money</p><div class="money">₹{{ pocket }}</div>
<p>Total spent: ₹{{ total }}</p><p>Remaining: ₹{{ remaining }}</p>
<p>Spending budget: ₹{{ budget }}</p></section>
<section class="card"><h3>➕ Add an expense</h3>
<form action="/add" method="post">
<input name="description" placeholder="What did you spend on?" required>
<select name="category"><option>Food</option><option>Travel</option><option>Stationery</option><option>Shopping</option><option>Entertainment</option><option>Other</option></select>
<input name="amount" type="number" min="1" step="0.01" placeholder="Amount in rupees" required>
<button type="submit">Save expense</button></form></section>
<section class="card"><h3>💡 Smart suggestion</h3><p>{{ suggestion }}</p></section>
<section class="card"><h3>📋 Expense history</h3>
{% for e in expenses %}<div class="item">{{ e.category }} — {{ e.description }}: ₹{{ e.amount }}</div>
{% else %}<p>No expenses added yet.</p>{% endfor %}</section>
<section class="card"><h3>⚙️ Money settings</h3>
<form action="/settings" method="post">
<input name="pocket" type="number" min="0" placeholder="Pocket money" required>
<input name="budget" type="number" min="0" placeholder="Spending budget" required>
<button type="submit">Update settings</button></form></section>
</main></body></html>
</main></body></html>
<section class="card">
<h2>Meet Our Founding Team 🌟</h2>
<p><strong>Main Founder: Siya Bisht</strong></p>
<h3>Team Members</h3>
<ol>
<li>Siya Bisht</li>
<li>Unnati</li>
<li>Naman</li>
<li>Hetansh</li>
<li>Harpreet</li>
</ol>
<p>An idea created by students, designed to make money management smarter.</p>
</section>
</main></body></html>
"""


@app.route("/")
def home():
    total = sum(float(e["amount"]) for e in expenses)
    remaining = pocket_money - total
    if total == 0:
        suggestion = "Add an expense to receive your first spending insight."
    elif total >= budget:
        suggestion = "You have reached or crossed your budget. Review your spending."
    elif budget > 0 and total >= budget * 0.8:
        suggestion = "Careful! You have used at least 80% of your budget."
    else:
        suggestion = "Great! Your recorded spending is within your budget."
    return render_template_string(PAGE, pocket=pocket_money, budget=budget,
        total=round(total, 2), remaining=round(remaining, 2),
        suggestion=suggestion, expenses=expenses)

@app.route("/add", methods=["POST"])
def add():
    try:
        amount = float(request.form["amount"])
        if amount <= 0:
            return redirect("/")
    except (ValueError, KeyError):
        return redirect("/")
    expenses.append({"description": request.form.get("description", "").strip(),
        "category": request.form.get("category", "Other"), "amount": str(round(amount, 2))})
    save_expenses()
    return redirect("/")

@app.route("/settings", methods=["POST"])
def settings():
    global pocket_money, budget
    try:
        pocket_money = max(0, float(request.form["pocket"]))
        budget = max(0, float(request.form["budget"]))
    except (ValueError, KeyError):
        pass
    return redirect("/")

if __name__ == "__main__":
    print("SaveSmart running at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False)

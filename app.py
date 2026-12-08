from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Sample dataset for MBA Data Visualization project
event_data = [
    {"event": "Technical Fest", "category": "Technical", "participants": 140},
    {"event": "Vibgyor Cultural Fest", "category": "Cultural", "participants": 185},
    {"event": "GCET Sports Meet", "category": "Sports", "participants": 120},
    {"event": "Business Management Fest", "category": "Management", "participants": 95},
    {"event": "Marketing & Analytics Conclave", "category": "Management", "participants": 85},
]


def get_category_totals(data):
    totals = {}
    for item in data:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0) + item["participants"]
    return totals


@app.route("/")
def home():
    selected_category = request.args.get("category", "All")

    if selected_category != "All":
        filtered_events = [e for e in event_data if e["category"] == selected_category]
    else:
        filtered_events = event_data

    all_cat_totals = get_category_totals(event_data)
    grand_total = sum(all_cat_totals.values())

    total_participants = sum(e["participants"] for e in filtered_events)
    total_events = len(filtered_events)
    avg_participants = round(total_participants / total_events, 1) if total_events else 0

    if all_cat_totals:
        top_category = max(all_cat_totals, key=all_cat_totals.get)
        top_share = round((all_cat_totals[top_category] / grand_total) * 100, 1) if grand_total else 0
    else:
        top_category = "N/A"
        top_share = 0

    return render_template(
        "index.html",
        events=filtered_events,
        selected_category=selected_category,
        total_events=total_events,
        total_participants=total_participants,
        avg_participants=avg_participants,
        top_category=top_category,
        top_share=top_share,
        cat_labels=list(all_cat_totals.keys()),
        cat_values=list(all_cat_totals.values()),
    )


@app.route("/add", methods=["POST"])
def add_event():
    event_name = request.form.get("event_name", "").strip()
    category = request.form.get("category", "Management").strip()
    participants = request.form.get("participants", "0").strip()

    if event_name and participants.isdigit() and int(participants) > 0:
        event_data.append({
            "event": event_name,
            "category": category,
            "participants": int(participants),
        })

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
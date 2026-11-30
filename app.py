
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

MAX_SLOTS = 5

# DSA: Array
parking = [None] * MAX_SLOTS

# DSA: Queue
waiting_queue = []


# DSA: Linked List
class Node:
    def __init__(self, number, slot):
        self.number = number
        self.slot = slot
        self.next = None


class VehicleList:
    def __init__(self):
        self.head = None

    def add(self, number, slot):
        node = Node(number, slot)

        if self.head is None:
            self.head = node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = node

    def remove(self, number):
        temp = self.head
        previous = None

        while temp:
            if temp.number == number:
                if previous:
                    previous.next = temp.next
                else:
                    self.head = temp.next
                return

            previous = temp
            temp = temp.next

    def get_all(self):
        result = []
        temp = self.head

        while temp:
            result.append({
                "number": temp.number,
                "slot": temp.slot
            })
            temp = temp.next

        return result


records = VehicleList()
message = ""

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Smart Parking Lot Management System</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #eef2f7;
    color: #172033;
}

header {
    background: #173b67;
    color: white;
    padding: 25px 15px;
    text-align: center;
}

header h1 { margin: 0 0 8px; }

main {
    max-width: 1000px;
    margin: 25px auto;
    padding: 0 15px;
}

.stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 15px;
}

.card, .panel {
    background: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 3px 12px #00000010;
    margin-bottom: 18px;
}

.card { text-align: center; }

.card h3 {
    color: #64748b;
    margin-top: 0;
}

.card p {
    font-size: 30px;
    font-weight: bold;
    margin-bottom: 0;
}

h2 {
    margin-top: 0;
    color: #173b67;
}

form {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 12px;
}

input {
    flex: 1;
    min-width: 180px;
    padding: 12px;
    border: 1px solid #ccd5e1;
    border-radius: 7px;
}

button, .link-button {
    background: #1769aa;
    color: white;
    border: 0;
    padding: 12px 16px;
    border-radius: 7px;
    cursor: pointer;
    text-decoration: none;
}

button:hover, .link-button:hover {
    background: #104d80;
}

.remove { background: #c0392b; }

.slots {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(125px, 1fr));
    gap: 12px;
}

.slot {
    text-align: center;
    padding: 18px 8px;
    border-radius: 9px;
    font-weight: bold;
    overflow-wrap: anywhere;
}

.free {
    background: #dcfce7;
    color: #166534;
}

.busy {
    background: #fee2e2;
    color: #991b1b;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 11px;
    border-bottom: 1px solid #e5e7eb;
    text-align: left;
}

th { background: #f1f5f9; }

.message {
    background: #dbeafe;
    color: #1e40af;
    padding: 14px;
    border-radius: 8px;
    margin-bottom: 16px;
}

.small { color: #64748b; }

@media(max-width: 500px) {
    form { flex-direction: column; }
    input { width: 100%; }
}
</style>
</head>

<body>

<header>
<h1>🅿 Smart Parking Lot Management System</h1>
<p>DSA-Based Parking Lot Management Website</p>
</header>

<main>

{% if message %}
<div class="message">{{ message }}</div>
{% endif %}

<section class="stats">

<div class="card">
<h3>Total Slots</h3>
<p>{{ parking|length }}</p>
</div>

<div class="card">
<h3>Available</h3>
<p>{{ parking.count(None) }}</p>
</div>

<div class="card">
<h3>Occupied</h3>
<p>{{ parking|length - parking.count(None) }}</p>
</div>

<div class="card">
<h3>Waiting</h3>
<p>{{ waiting|length }}</p>
</div>

</section>

<section class="panel">
<h2>Parking Slots</h2>

<div class="slots">
{% for vehicle in parking %}
<div class="slot {{ 'free' if vehicle is none else 'busy' }}">
<div>Slot {{ loop.index }}</div>

{% if vehicle is none %}
<p>Available</p>
{% else %}
<p>{{ vehicle }}</p>
{% endif %}

</div>
{% endfor %}
</div>
</section>

<section class="panel">

<h2>Park a Vehicle</h2>

<form method="POST" action="/park">
<input name="number"
placeholder="Vehicle number e.g. MH01AB1234" required>
<button type="submit">Park Vehicle</button>
</form>

<h2>Remove a Vehicle</h2>

<form method="POST" action="/remove">
<input name="number"
placeholder="Enter vehicle number" required>
<button class="remove" type="submit">Remove Vehicle</button>
</form>

<h2>Search Vehicle</h2>

<form method="GET" action="/">
<input name="search" placeholder="Search vehicle number">
<button type="submit">Search</button>
<a class="link-button" href="/">Reset</a>
</form>

</section>

<section class="panel">

<h2>Vehicle Records</h2>

<p>
<a class="link-button" href="/?sort=1">
Sort by Vehicle Number
</a>
</p>

{% if records %}
<table>
<tr>
<th>Vehicle Number</th>
<th>Parking Slot</th>
</tr>

{% for item in records %}
<tr>
<td>{{ item.number }}</td>
<td>{{ item.slot }}</td>
</tr>
{% endfor %}

</table>
{% else %}
<p class="small">No matching vehicles found.</p>
{% endif %}

</section>

<section class="panel">

<h2>Waiting Queue (FIFO)</h2>

{% if waiting %}
<ol>
{% for vehicle in waiting %}
<li>{{ vehicle }}</li>
{% endfor %}
</ol>
{% else %}
<p class="small">No vehicles waiting.</p>
{% endif %}

</section>

</main>
</body>
</html>
"""


@app.route("/")
def home():
    global message

    search = request.args.get("search", "").strip().upper()
    sorted_view = request.args.get("sort")

    all_records = records.get_all()

    if search:
        all_records = [
            item for item in all_records
            if search in item["number"]
        ]

    if sorted_view:
        all_records.sort(key=lambda item: item["number"])

    current_message = message
    message = ""

    return render_template_string(
        HTML,
        parking=parking,
        waiting=waiting_queue,
        records=all_records,
        message=current_message
    )


@app.route("/park", methods=["POST"])
def park():
    global message

    number = request.form.get("number", "").strip().upper()

    if not number:
        message = "Please enter a vehicle number."
        return redirect("/")

    existing = [item["number"] for item in records.get_all()]

    if number in existing or number in waiting_queue:
        message = "This vehicle is already registered."
        return redirect("/")

    for i in range(MAX_SLOTS):
        if parking[i] is None:
            parking[i] = number
            records.add(number, i + 1)
            message = f"Vehicle parked successfully in slot {i + 1}."
            return redirect("/")

    waiting_queue.append(number)
    message = "Parking full! Vehicle added to the waiting queue."
    return redirect("/")


@app.route("/remove", methods=["POST"])
def remove():
    global message

    number = request.form.get("number", "").strip().upper()

    for i in range(MAX_SLOTS):
        if parking[i] == number:
            parking[i] = None
            records.remove(number)

            message = f"Vehicle removed from slot {i + 1}."

            if waiting_queue:
                next_vehicle = waiting_queue.pop(0)
                parking[i] = next_vehicle
                records.add(next_vehicle, i + 1)

                message += (
                    f" {next_vehicle} was moved from the queue "
                    f"into slot {i + 1}."
                )

            return redirect("/")

    if number in waiting_queue:
        waiting_queue.remove(number)
        message = "Vehicle removed from the waiting queue."
    else:
        message = "Vehicle not found."

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

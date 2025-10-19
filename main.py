from pyscript import document, display

def create_order(event):
    items = [
        ("item1", 79.99),
        ("item2", 50),
        ("item3", 150),
        ("item4", 30),
        ("item5", 20)
    ]

    total = 0
    for item_id, price in items:
        checkbox = document.getElementById(item_id)
        if checkbox.checked:
            total += price

    name = document.getElementById("customer").value
    address = document.getElementById("address").value
    number = document.getElementById("contact_number").value

    display(f"👤 Order for: {name}", target="order_output1")
    display(f"📍 Address: {address}", target="order_output2")
    display(f"☎️ Contact: {number}", target="order_output3")
    display(f"💸 Total Amount: ₱{total:.2f}", target="show")


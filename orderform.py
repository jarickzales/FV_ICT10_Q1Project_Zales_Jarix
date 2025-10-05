from pyscript import document, display



def order_conf(e):
    pandesal = int(document.getElementById("pandesal").value)

    pianono = int(document.getElementById("pianono").value)

    panderegla = int(document.getElementById("panderegla").value)

    spanlatte = int(document.getElementById("spanlatte").value)

    #this portion of the syntax was made using the help of Copilot
    #this syntax is used to obtain the values of the checkboxes that are checked ONLY
    checked = document.querySelectorAll('input[type="checkbox"]:checked')
    total = 0
    for cb in checked:
        try:
            total += int(cb.value)
        except Exception:
            try:
                total += int(float(cb.value))
            except Exception:
                pass

    name = str(document.getElementById("name").value) or ""
    address = str(document.getElementById("address").value) or ""
    contact = str(document.getElementById("contact").value) or ""
    price = total

    msg = f""" Name: {name}
    Address: {address}
    Contact Number: {contact}
    Final Price: Php {price}
    """

    display(msg, target="orderconf") #displays in order confirmation in html file


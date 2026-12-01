
def find_order(orders, code):
    i = 0
    checked = 0

    while i < len(orders):
        checked += 1
        if orders[i]["status"] != "Đã hủy":
            if orders[i]["code"] == code:
                return i, checked
        i += 1

    return None, checked

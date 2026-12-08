"""Nghiệp vụ danh sách đặt cọc CellphoneS."""
PAGE_SIZE = 3

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class PreorderList:
    """Danh sách liên kết đơn có head, tail."""
    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        total, current = 0, self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current, position = self.head, 0
        while current is not None:
            if position == index:
                return current.value
            current = current.next
            position += 1
        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return
        previous, position = self.head, 0
        while previous is not None and position < index - 1:
            previous = previous.next
            position += 1
        if previous is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        new_node.next = previous.next
        previous.next = new_node
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            removed = self.head
            self.head = removed.next
            if self.head is None:
                self.tail = None
            return removed.value
        previous, position = self.head, 0
        while previous.next is not None and position < index - 1:
            previous = previous.next
            position += 1
        if previous.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        removed = previous.next
        previous.next = removed.next
        if previous.next is None:
            self.tail = previous
        return removed.value

def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers

def check_code(customers, text):
    code = str(text).strip().upper()
    if len(code) != 5 or code[:2] != "KH" or not all("0" <= c <= "9" for c in code[2:]):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách %s đã có trong danh sách" % code)
        current = current.next
    return code

def parse_position(text, largest):
    raw = str(text).strip()
    try:
        position = int(raw)
    except (TypeError, ValueError):
        raise ValueError("Vị trí phải là số nguyên")
    if raw.lstrip("+-").isdigit() is False:
        raise ValueError("Vị trí phải là số nguyên")
    if position < 1 or position > largest:
        raise ValueError("Vị trí phải từ 1 đến %d" % largest)
    return position

def deposit(customers, text):
    code = check_code(customers, text)
    position = customers.count() + 1
    customers.add_last(code)
    return code, position

def prioritize(customers, text, position_text):
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)
    return code, position

def cancel_at(customers, position_text):
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, total)
    return customers.remove_at(position - 1), position

def page(customers, start_text):
    start = parse_position(start_text, customers.count())
    result, current, index = [], customers.head, 1
    while current is not None and index < start:
        current = current.next
        index += 1
    shown = 0
    while current is not None and shown < PAGE_SIZE:
        result.append((index, current.value))
        current = current.next
        index += 1
        shown += 1
    return result

"""Nghiep vu danh sach dat coc truoc dien thoai moi cua CellphoneS."""

PAGE_SIZE = 3


class Node:
    """Node lưu mã khách và liên kết đến node tiếp theo."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có con trỏ đầu và cuối."""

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
        """Đếm số node bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm node mới vào cuối danh sách."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy giá trị tại chỉ số bắt đầu từ 0."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        position = 0
        while current is not None and position < index:
            current = current.next
            position += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn giá trị tại chỉ số từ 0 đến count()."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return
        previous = self.head
        position = 0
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
        """Xóa node tại chỉ số bắt đầu từ 0 và trả về giá trị."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            removed = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed.value
        previous = self.head
        position = 0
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
    """Có sẵn. Tạo danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    # Chuẩn hóa mã trước khi kiểm tra định dạng và mã trùng.
    code = text.strip().upper()
    if len(code) != 5 or code[:2] != "KH" or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    # Duyệt danh sách để bảo đảm mã khách chưa tồn tại.
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách %s đã có trong danh sách" % code)
        current = current.next
    return code


def parse_position(text, largest):
    # Chuyển vị trí nhập vào thành số nguyên.
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")
    if position < 1 or position > largest:
        raise ValueError("Vị trí phải từ 1 đến %d" % largest)
    return position


def deposit(customers, text):
    code = check_code(customers, text)
    # Vị trí mới luôn là số lượng hiện tại cộng một.
    position = customers.count() + 1
    customers.add_last(code)
    return code, position


def prioritize(customers, text, position_text):
    # Theo yêu cầu, kiểm tra mã trùng trước khi kiểm tra vị trí.
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    total = customers.count()
    start = parse_position(start_text, total)
    result = []
    # Tìm node ở vị trí bắt đầu, sau đó lấy tối đa ba node.
    current = customers.head
    position = 1
    while current is not None and position < start:
        current = current.next
        position += 1
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
    return result

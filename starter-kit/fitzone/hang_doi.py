"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng hội viên chờ dùng máy của phòng tập FitZone.

Hội viên đến trước được dùng máy trước. Mỗi phần tử trong hàng là mã hội viên (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (hội viên sắp được dùng máy)
        self.tail = None    # node cuối hàng (hội viên vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("Hàng đợi rỗng")
        val = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return val

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Hội viên có mã hội viên value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2
        previous = None          # node đứng trước current
        current = self.head      # node đang xét, bắt đầu từ đầu hàng
        while current is not None:
            if current.value == value:
                if previous is None:
                    # Node cần bỏ là node đầu: head chuyển sang node kế tiếp
                    self.head = current.next
                else:
                    # Node giữa hoặc cuối: nối node trước với node sau
                    previous.next = current.next
                if current is self.tail:
                    # Bỏ node cuối thì tail lùi về node trước (None nếu hàng rỗng)
                    self.tail = previous
                self._size -= 1
                return True      # chỉ bỏ node khớp đầu tiên
            previous = current
            current = current.next
        return False             # duyệt hết mà không thấy, hàng giữ nguyên
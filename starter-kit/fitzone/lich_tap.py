"""Mục 4.3 và 4.4: danh sách lịch tập trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichTap:
    def __init__(self):
        self.ds_tap = []              # mã hội viên theo thứ tự đặt trong lịch tập
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_tap(self, ma_hoi_vien):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã hội viên vào cuối danh sách, ghi ("dat", ma_hoi_vien).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_tap.append(ma_hoi_vien)
        self._lich_su.push(("dat", ma_hoi_vien))
        # HOAN_THIEN (Mục 4.4)
        while not self._lam_lai.is_empty():
            self._lam_lai.pop()

    def huy_tap(self, ma_hoi_vien):
        """Huỷ lần xuất hiện đầu tiên của ma_hoi_vien, ghi ("huy", ma_hoi_vien, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        # HOAN_THIEN
        for idx, item in enumerate(self.ds_tap):
            if item == ma_hoi_vien:
                self.ds_tap.pop(idx)
                self._lich_su.push(("huy", ma_hoi_vien, idx))
                while not self._lam_lai.is_empty():
                    self._lam_lai.pop()
                return True
        return False

    def hoan_tac(self):
        """Mục 4.3. Hoàn tác thao tác gần nhất trên ds_tap"""
        if self._lich_su.is_empty():
            return None
        
        action = self._lich_su.pop()
        kind = action[0]
        ma_hoi_vien = action[1]

        if kind == "dat":
            # Hoàn tác việc đặt -> xóa khỏi ds_tap
            if ma_hoi_vien in self.ds_tap:
                self.ds_tap.remove(ma_hoi_vien)
            self._lam_lai.push(action)
            return ma_hoi_vien

        elif kind == "huy":
            # Hoàn tác việc hủy -> chèn lại vào đúng vị trí cũ
            vi_tri = action[2]
            vi_tri = max(0, min(vi_tri, len(self.ds_tap)))
            self.ds_tap.insert(vi_tri, ma_hoi_vien)
            self._lam_lai.push(action)
            return ma_hoi_vien

        return None

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_tap"""
        if self._lam_lai.is_empty():
            return None

        action = self._lam_lai.pop()
        kind = action[0]
        ma_hoi_vien = action[1]

        if kind == "dat":
            self.ds_tap.append(ma_hoi_vien)
            self._lich_su.push(action)
            return ma_hoi_vien

        elif kind == "huy":
            vi_tri = action[2]
            # Sửa lại dòng 102 bị thiếu điều kiện so sánh
            if 0 <= vi_tri < len(self.ds_tap) and self.ds_tap[vi_tri] == ma_hoi_vien:
                self.ds_tap.pop(vi_tri)
            elif ma_hoi_vien in self.ds_tap:
                self.ds_tap.remove(ma_hoi_vien)
            self._lich_su.push(action)
            return ma_hoi_vien

        return None
    

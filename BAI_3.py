import re

class MemberCard:
    point_value_vnd = 1000 

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self): return self.__points

    @property
    def tier(self): return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.match(r"^RC\d{2}$", card_id))

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned
        if self.__points >= 100:
            self.__tier = "VIP"
        return earned

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0
        
        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        return True, discount

cards_database = []

while True:
    
    print("""
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách 
2. Đăng ký
3. Tích điểm
4. Đổi ưu đãi
5. Cập nhật tỷ giá
6. Thoát
================================================
Chon ( 1 - 6 ) : """)
    choice = input("Chọn chức năng (1-6): ")

    match choice:
        case '1':
            for card in cards_database:
                print(f"Mã: {card.card_id} | Tên: {card.name:15} | Điểm: {card.points} | Hạng: {card.tier}")
        case '2':
            card_id = input("Nhập mã thẻ: ")
            if any(c.card_id == card_id for c in cards_database):
                print("Mã thẻ đã tồn tại!")
            elif not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ!")
            else:
                name = input("Nhập tên: ")
                cards_database.append(MemberCard(card_id, name))
                print("Đăng ký thành công!")

        case '3':
            card_id = input("Nhập mã thẻ: ")
            card = next((c for c in cards_database if c.card_id == card_id), None)
            if card:
                amt = int(input("Nhập tổng tiền hóa đơn: "))
                earned = card.earn_points(amt)
                print(f"Đã tích {earned} điểm. Tổng: {card.points}. Hạng: {card.tier}")
            else: print("Không tìm thấy thẻ!")

        case '4':
            card_id = input("Nhập mã thẻ: ")
            card = next((c for c in cards_database if c.card_id == card_id), None)
            if card:
                p = int(input("Nhập số điểm muốn sử dụng: "))
                success, discount = card.redeem_points(p)
                if success:
                    print(f"Đã trừ {p} điểm. Được giảm giá {discount:,} VNĐ.")
                else: print("Không thể đổi điểm!")
            else: print("Không tìm thấy thẻ!")

        case '5':
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd} VNĐ")
            new_val = int(input("Nhập tỷ giá mới: "))
            MemberCard.update_point_value(new_val)
            print("Cập nhật thành công!")

        case '6':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-6.")
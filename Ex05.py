'''
Khoi tao order_list (list chua dict: {"ma": "...", "trang_thai": "..."})

Vong lap chinh:
    Hien thi menu (1: Hien thi, 2: Gan tai xue, 3: Cap nhat giao, 4: Huy, 5: Thoat)
    Nhap lua choice

    if choice 1:
        In tat ca don hang trong order_list

    if choice 2 (Gan tai xue):
        Nhap ma don hang
        Tim don hang trong danh sach
        if khong tim thay: In loi
        if tai xue da gan (trang_thai != PENDING): In loi "Chi co the gan cho don dang cho"
        if hop le: Cap nhat trang_thai = "ASSIGNED"

    if choice 3 (Cap nhat giao):
        Nhap ma don hang
        Tim don hang
        if trang_thai == PENDING: In loi "Chua gan tai xue"
        if trang_thai == ASSIGNED: Cap nhat = "DELIVERING"
        if trang_thai == DELIVERING: Cap nhat = "COMPLETED"
        if trang_thai == COMPLETED hoac CANCELLED: In loi "Khong the cap nhat"

    if choice 4 (Huy don):
        Nhap ma don hang
        Tim don hang
        if trang_thai == PENDING hoac ASSIGNED: Cap nhat = "CANCELLED"
        if trang_thai == DELIVERING: In loi "Dang giao, khong the huy"
        if trang_thai == COMPLETED hoac CANCELLED: In loi "Da hoan tat/da huy"

    if choice 5:
        Exit
'''

order_list = [
    {"ma": "GE001", "trang_thai": "PENDING"},
    {"ma": "GE002", "trang_thai": "ASSIGNED"},
    {"ma": "GE003", "trang_thai": "DELIVERING"},
    {"ma": "GE004", "trang_thai": "COMPLETED"},
    {"ma": "GE005", "trang_thai": "CANCELLED"}
]

def show_menu():
    print("\n===== HE THONG DIEU PHOI DON HANG GRAB EXPRESS =====")
    print("1. Hien thi danh sach don hang")
    print("2. Gan tai xue cho don hang")
    print("3. Cap nhat trang thai giao hang")
    print("4. Huy don hang")
    print("5. Thoat chuong trinh")
    print("=" * 50)

def display_orders():
    print("\nDanh sach don hang hien tai:")
    if not order_list:
        print("  * Danh sach don hang hien dang trong.")
    else:
        for idx, order in enumerate(order_list, 1):
            print(f"  {idx}. {order['ma']} - {order['trang_thai']}")

def find_order(order_code):

    for idx, order in enumerate(order_list):
        if order['ma'] == order_code:
            return idx
    return -1

def assign_driver():
    print("\n--- GAN TAI XUE ---")
    raw_input = input("Nhap ma don hang can gan tai xue: ")
    order_code = raw_input.strip().upper()

    if not order_code:
        print("  -> Loi: Ma don hang khong duoc de trong!")
        return

    idx = find_order(order_code)
    if idx == -1:
        print("  -> Khong tim thay ma don hang.")
        return

    current_status = order_list[idx] ['trang_thai']
    
    if current_status == "PENDING":
        order_list[idx] ['trang_thai'] = "ASSIGNED"
        print(f"  -> Da gan tai xue cho don hang: {order_code} (Trang thai moi: ASSIGNED)")
    else:
        print(f"  -> Chi co the gan tai xue cho don hang dang cho (PENDING). Don hang hien tai: {current_status}")

def update_delivery_status():
    print("\n--- CAP NHAT TRANG THAI GIAO HANG ---")
    raw_input = input("Nhap ma don hang can cap nhat: ")
    order_code = raw_input.strip().upper()

    if not order_code:
        print("  -> Loi: Ma don hang khong duoc de trong!")
        return

    idx = find_order(order_code)
    if idx == -1:
        print("  -> Khong tim thay ma don hang.")
        return

    current_status = order_list[idx] ['trang_thai']

    if current_status == "PENDING":
        print("  -> Don hang chua duoc gan tai xue, khong the chuyen sang trang thai giao hang.")
    elif current_status == "ASSIGNED":
        order_list[idx] ['trang_thai'] = "DELIVERING"
        print(f"  -> Da cap nhat thanh cong: {order_code} (Trang thai moi: DELIVERING)")
    elif current_status == "DELIVERING":
        order_list[idx] ['trang_thai'] = "COMPLETED"
        print(f"  -> Da cap nhat thanh cong: {order_code} (Da hoan thanh giao hang)")
    elif current_status == "COMPLETED":
        print("  -> Don hang da hoan tat, khong the cap nhat tiep.")
    elif current_status == "CANCELLED":
        print("  -> Don hang da bi huy, khong the cap nhat.")

def cancel_order():
    print("\n--- HUY DON HANG ---")
    raw_input = input("Nhap ma don hang can huy: ")
    order_code = raw_input.strip().upper()

    if not order_code:
        print("  -> Loi: Ma don hang khong duoc de trong!")
        return

    idx = find_order(order_code)
    if idx == -1:
        print("  -> Khong tim thay ma don hang.")
        return

    current_status = order_list[idx] ['trang_thai']

    if current_status == "PENDING" or current_status == "ASSIGNED":
        order_list[idx] ['trang_thai'] = "CANCELLED"
        print(f"  -> Da huy don hang thanh cong: {order_code}")
    elif current_status == "DELIVERING":
        print("  -> Don hang dang duoc giao, khong the huy.")
    elif current_status == "COMPLETED":
        print("  -> Don hang da hoan tat, khong the huy.")
    elif current_status == "CANCELLED":
        print("  -> Don hang da duoc huy truoc do.")

def main():
    while True:
        show_menu()
        choice = input("choice chuc nang (1-5): ")

        if choice == '1':
            display_orders()
        elif choice == '2':
            assign_driver()
        elif choice == '3':
            update_delivery_status()
        elif choice == '4':
            cancel_order()
        elif choice == '5':
            print("\nThoat chuong trinh. Cam on da su dung!")
            break
        else:
            print("Lua choice khong hop le, vui long nhap lai!")

if __name__ == "__main__":
    main()
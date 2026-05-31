cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n--- SHOPEE CART ---")
    print("1. Xem chi tiet gio hang & Tinh tong tien")
    print("2. Them san pham moi / Cong don so luong")
    print("3. Cap nhat so luong cua mot san pham")
    print("4. Xoa san pham khoi gio hang")
    print("5. Thoat chuong trinh")
    
    choice = input("Moi ban chon chuc nang (1-5): ").strip()
    
    match choice:
        case '1':
            print("\nSTT | Ma SP | Ten San Pham | SL | Don Gia | Thanh Tien")
            
            if len(cart_items) == 0:
                print("Gio hang dang trong!")
            else:
                total_qty = 0
                total_price = 0
                
                for i in range(len(cart_items)):
                    item = cart_items[i]
                    p_id = item[0]
                    p_name = item[1]
                    p_qty = item[2]
                    p_price = item[3]
                    p_subtotal = p_qty * p_price
                    
                    total_qty = total_qty + p_qty
                    total_price = total_price + p_subtotal
                    
                    print(i + 1, "|", p_id, "|", p_name, "|", p_qty, "|", p_price, "|", p_subtotal)
                
                print("=> Tong so luong:", total_qty)
                print("=> Tong tien:", total_price)
                
        case '2':
            target_id = input("Nhap Ma SP: ").strip().upper()
            
            found = 0 
            
            for i in range(len(cart_items)):
                if cart_items[i][0] == target_id:
                    found = 1
                    print("San pham da co. Moi nhap so luong them:")
                    qty_str = input()
                    
                    if qty_str.isdigit() and int(qty_str) > 0:
                        cart_items[i][2] = cart_items[i][2] + int(qty_str)
                        print("Cong don thanh cong!")
                    else:
                        print("So luong sai!")
                    break
            
            if found == 0:
                new_name = input("Nhap Ten: ").strip()
                qty_str = input("Nhap So luong: ").strip()
                price_str = input("Nhap Gia: ").strip()
                
                if (qty_str.isdigit() and int(qty_str) > 0) and (price_str.isdigit() and int(price_str) >= 0):
                    new_item = [target_id, new_name, int(qty_str), int(price_str)]
                    cart_items.append(new_item)
                    print("Them moi thanh cong!")
                else:
                    print("So luong hoac gia sai!")
                    
        case '3':
            target_id = input("Nhap Ma SP can sua: ").strip().upper()
            found = 0
            
            for i in range(len(cart_items)):
                if cart_items[i][0] == target_id:
                    found = 1
                    qty_str = input("Nhap so luong moi: ").strip()
                    if qty_str.isdigit() and int(qty_str) > 0:
                        cart_items[i][2] = int(qty_str)
                        print("Sua thanh cong!")
                    else:
                        print("So luong sai!")
                    break
                    
            if found == 0:
                print("Khong tim thay ma san pham!")
                
        case '4':
            target_id = input("Nhap Ma SP can xoa: ").strip().upper()
            found = 0
            
            for i in range(len(cart_items)):
                if cart_items[i][0] == target_id:
                    found = 1
                    cart_items.pop(i)
                    print("Xoa thanh cong!")
                    break
                    
            if found == 0:
                print("Khong tim thay ma san pham!")
                
        case '5':
            print("Thoat chuong trinh!")
            break
            
        case _:
            print("Lua chon sai, nhap 1-5!")
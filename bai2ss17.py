import functools

# Khởi tạo danh sách toàn cục
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    """Chức năng 1: Hiển thị tem nhãn kết hợp str.format_map() và F-String padding"""
    print("--- DANH SÁCH TEM NHÃN ---")
    
    # Template sử dụng định dạng biến nội suy, kết hợp padding (<10, <22, >10)
    template = "Mã: {code:<10} | Tên: {name:<22} | Giá: {price:>10} VND | Rating: {rating}*"
    
    for product in product_list:
        try:
            parts = product.split('-')
            
            # Bẫy 1: Dữ liệu lỗi định dạng (Thiếu trường dữ liệu)
            if len(parts) < 4:
                raise IndexError
                
            code, name, price_str, rating = parts
            
            # Bẫy 2: Lỗi ép kiểu (Kiểm tra xem chuỗi có chứa toàn số không)
            if not price_str.isdigit():
                raise ValueError
                
            # Tạo từ điển cho format_map và dùng F-String format phân cách hàng nghìn (,)
            product_dict = {
                "code": code,
                "name": name,
                "price": f"{int(price_str):,}", 
                "rating": rating
            }
            
            print(template.format_map(product_dict))
            
        except IndexError:
            code_err = product.split('-')[0] if '-' in product else "Unknown"
            print(f"Bỏ qua sản phẩm [{code_err}] do sai cấu trúc dữ liệu.")
        except ValueError:
            code_err = product.split('-')[0]
            print(f"Bỏ qua sản phẩm [{code_err}] do sai định dạng giá tiền.")


def extract_sort_key(product_str):
    """Hàm phụ trợ trích xuất Tuple cho chức năng sắp xếp"""
    try:
        parts = product_str.split('-')
        price = int(parts[2])
        rating = float(parts[3])
        return (-rating, price)
    except (IndexError, ValueError):
        # Đẩy các sản phẩm lỗi xuống cuối cùng nếu có lỗi ép kiểu/cấu trúc
        return (0.0, float('inf'))


def smart_sort():
    """Chức năng 2: Sắp xếp thông minh bằng list.sort() và hàm key"""
    print("--- SẮP XẾP SẢN PHẨM ---")
    
    # Sử dụng hàm extract_sort_key làm key
    product_list.sort(key=extract_sort_key)
    
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, product in enumerate(product_list, 1):
        print(f"{i}. {product}")


def calculate_total():
    """Chức năng 3: Tính tổng kho hàng bằng functools.reduce()"""
    print("--- TỔNG GIÁ TRỊ KHO ---")
    
    # Hàm con dùng để lọc và ép kiểu an toàn cho map()
    def get_price(product_str):
        try:
            return int(product_str.split('-')[2])
        except (IndexError, ValueError):
            return 0  # Trả về 0 để không ảnh hưởng phép cộng tổng nếu gặp dòng lỗi

    # List Comprehension kết hợp map để trích xuất danh sách giá tiền
    prices = list(map(get_price, product_list))
    
    # Tính tổng cộng dồn bằng reduce
    total_value = functools.reduce(lambda acc, curr: acc + curr, prices, 0)
    
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value


def start_system():
    """Giao diện điều khiển chính"""
    while True:
        print("\n=============== E-COMMERCE ANALYTICS ===============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("====================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            display_labels()
        elif choice == '2':
            smart_sort()
        elif choice == '3':
            calculate_total()
        elif choice == '4':
            print("Hệ thống đóng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")

# Kích hoạt chương trình
if __name__ == "__main__":
    start_system()
import tabulate

class Drink:
    def __init__(self,code,name,price,is_available):
        if not code:
            raise ValueError("code không được rỗng")
        if not name:
            raise ValueError("name không được rỗng")
        if float(price) is None:
            raise ValueError("price không được rỗng")
        if is_available is None:
            raise ValueError("is_available không được rỗng")

        self.code = code
        self.name = name
        self.__price = float(price)
        self.is_available = is_available
    
    @property
    def price(self):
        return self.__price
    
    @price.setter
    def set_price(self,new_price):
        try:
            new_price = float(new_price)
            if new_price <= 0:
                raise ValueError("Giá phải lớn hơn không")
        except:
            return False
        
        self.__price = new_price

    def drink_data(self):
        return [self.code,self.name,self.price,"Đang bán" if self.is_available else "Không bán"]
    
    def drink_dir(self,data_name):
        data_dir = {"code": self.code,"name": self.name,"price": self.price,"status": "Đang bán" if self.is_available else "Không bán"}
        use_data_name = False

        try:
            if data_dir[data_name]:
                use_data_name = True
        except:
            use_data_name = False

        if use_data_name:
            return data_dir[data_name]
        else:
            return data_dir
    
    def toggle_available(self):
        self.is_available = not self.is_available

    
    @staticmethod
    def view_drink(drinks_data):
        list_data = []
        for data in drinks_data:
            list_data.append(data.drink_data())
        print(tabulate.tabulate(list_data,headers=["Mã món","Tên món","Giá bán","Trạng thái"]))
    
    @staticmethod
    def get_data_index(drinks_data,data_id):
        for i,data in enumerate(drinks_data):
            if data.drink_dir("code") == data_id:
                return i
        return -1
    
    @staticmethod
    def add_data(drinks_data,new_data):
        if Drink.get_data_index(drinks_data,new_data.drink_dir("code")) >= 0:
            print("Mã món đã tồn tại trong hệ thống!")
            return False
        
        drinks_data.append(new_data)
        return True
    

menu = [
    Drink("CF01", "Cà phê sữa", 35000,True),
    Drink("TS01", "Trà sữa matcha", 45000,True),
    Drink("TD01", "Trà đào cam sả", 40000,True)
]


while True:
    select = input("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
Chọn chức năng (1-4): """)
    
    match select:
        case "1":
            Drink.view_drink(menu)
        case "2":
            code_in = None
            name_in = None
            price_in = None

            while True:
                code_in = input("Nhập mã món: ").strip().upper()
                if not code_in:
                    print("Code không được để trống")
                break

            while True:
                name_in = input("Nhập tên món: ").strip().upper()
                if not name_in:
                    print("Tên không được để trống")
                break

            while True:
                try:
                    price_in = float(input("Nhập giá bán: "))
                    if price_in <= 0:
                        raise ValueError("Giá phải lớn hơn không")
                    break
                except:
                    print("Giá bán không hợp lệ!")
            
            if Drink.add_data(menu,Drink(code_in,name_in,price_in,True)):
                print(f"Thành công: Đã thêm món {name_in} vào thực đơn!")
        case "3":
            code_in = None

            while True:
                code_in = input("Nhập mã món: ").strip().upper()
                if not code_in:
                    print("Code không được để trống")
                break

            data_index = Drink.get_data_index(menu,code_in)
            if data_index >= 0:
                menu[data_index].toggle_available()
                print(f"Đã cập nhật trạng thái món {code_in}.")
                print(f"Trạng thái hiện tại: {menu[data_index].drink_dir("status")}.")
        case "4":
            print("Đã thoát chương trình")
            break
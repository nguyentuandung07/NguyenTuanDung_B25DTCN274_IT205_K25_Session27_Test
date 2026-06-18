from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich import print as rprint 

console = Console()

class Validator:
    @staticmethod
    def get_non_empty_string(prompt: str):
        while True:
            value = console.input(f"[bold yellow]{prompt}[/bold yellow]: ").strip()
            if value:
                return value
            console.print("[bold red]Lỗi:[/bold red] Giá trị không được để trống. Vui lòng nhập lại!")

    @staticmethod
    def get_valid_float(prompt: str, min_val: float = 0.0):
        while True:
            try:
                value = float(console.input(f"[bold yellow]{prompt}[/bold yellow]: ").strip())
                if value >= min_val:
                    return value
                console.print(f"[bold red]Lỗi:[/bold red] Giá trị phải lớn hơn hoặc bằng {min_val}.")
            except ValueError:
                console.print("[bold red]Lỗi:[/bold red] Vui lòng nhập một số hợp lệ!")

    @staticmethod
    def get_valid_int(prompt: str, min_val: int = 0, max_val: int = 10000):
        while True:
            try:
                value = int(console.input(f"[bold yellow]{prompt}[/bold yellow]: ").strip())
                if min_val <= value <= max_val:
                    return value
                console.print(f"[bold red]Lỗi:[/bold red] Số lượng phải là số nguyên từ {min_val} đến {max_val}.")
            except ValueError:
                console.print("[bold red]Lỗi:[/bold red] Vui lòng nhập một số nguyên hợp lệ!")

class Product:
    def __init__(self, id: str, name: str, price: int, quantity_sold: int, discount: int):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = "Unknown"

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = revenue if revenue > 0 else 0

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

class ProductManager:
    def __init__(self):
        self.products = []
        self._init_default_products()

    def _init_default_products(self):
        self.products.extend([
            Product("SP001", "Laptop Dell", 15000000, 3, 2000000),
            Product("SP002", "Chuột Logitech", 350000, 20, 500000),
            Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
            Product("SP004", "Màn hình Samsung", 4500000, 5, 0),
            Product("SP005", "Tai nghe Sony", 2500000, 1, 0)
        ])

    def _find_by_id(self, p_id: str):
        for p in self.products:
            if p.id.lower() == p_id.lower():
                return p
        return None

    def _print_table(self, product_list: list, title: str = "DANH SÁCH SẢN PHẨM"):
        table = Table(title=f"[bold green]{title}[/bold green]", show_header=True, header_style="bold magenta")
        
        table.add_column("Mã SP", style="cyan", width=8)
        table.add_column("Tên sản phẩm", style="green")
        table.add_column("Giá bán", justify="right", style="yellow")
        table.add_column("SL", justify="right")
        table.add_column("Giảm giá", justify="right", style="red")
        table.add_column("Tổng doanh thu", justify="right", style="bold blue")
        table.add_column("Loại DT", style="bold")

        for p in product_list:
            # Gắn màu cho Loại doanh thu
            type_color = "white"
            if p.revenue_type == "Cao": type_color = "bold green"
            elif p.revenue_type == "Khá": type_color = "bold blue"
            elif p.revenue_type == "Trung bình": type_color = "bold yellow"
            elif p.revenue_type == "Thấp": type_color = "bold red"

            table.add_row(
                p.id,
                p.name,
                f"{p.price:,.0f}",
                str(p.quantity_sold),
                f"{p.discount:,.0f}",
                f"{p.total_revenue:,.0f}",
                f"[{type_color}]{p.revenue_type}[/{type_color}]"
            )
        
        console.print(table)
        print() # Dòng trống để nhìn thoáng hơn

    def show_all(self):
        if not self.products:
            console.print("[bold red]DANH SÁCH SẢN PHẨM RỖNG[/bold red]")
            return
        self._print_table(self.products)
        
    def add_product(self):
        console.rule("[bold cyan]THÊM SẢN PHẨM[/bold cyan]")
        while True:
            p_id = Validator.get_non_empty_string("Nhập mã sản phẩm")
            if self._find_by_id(p_id):
                console.print("[bold red]Mã sản phẩm đã tồn tại. Vui lòng nhập mã khác![/bold red]")
            else:
                break

        name = Validator.get_non_empty_string("Nhập tên sản phẩm")
        price = Validator.get_valid_float("Nhập giá bán")
        quantity = Validator.get_valid_int("Nhập số lượng đã bán (0 - 10000)")
        discount = Validator.get_valid_float("Nhập giảm giá")

        new_product = Product(p_id, name, price, quantity, discount)
        self.products.append(new_product)
        console.print("[bold green]✔ Thêm sản phẩm thành công![/bold green]\n")

    def update_product(self):
        console.rule("[bold cyan]CẬP NHẬT SẢN PHẨM[/bold cyan]")
        p_id = Validator.get_non_empty_string("Nhập mã sản phẩm cần cập nhật")
        product = self._find_by_id(p_id)
        
        if not product:
            console.print("[bold red]✘ Không tìm thấy sản phẩm cần cập nhật![/bold red]\n")
            return

        product.price = Validator.get_valid_float("Nhập giá bán mới")
        product.quantity_sold = Validator.get_valid_int("Nhập số lượng đã bán mới (0 - 10000)")
        product.discount = Validator.get_valid_float("Nhập giảm giá mới")

        product.calculate_revenue()
        product.classify_revenue()
        
        console.print("[bold green]✔ Cập nhật sản phẩm thành công![/bold green]\n")

    def delete_product(self):
        console.rule("[bold cyan]XÓA SẢN PHẨM[/bold cyan]")
        p_id = Validator.get_non_empty_string("Nhập mã sản phẩm cần xóa")
        product = self._find_by_id(p_id)
        
        if not product:
            console.print("[bold red]✘ Không tìm thấy sản phẩm cần xóa![/bold red]\n")
            return

        confirm = console.input("[bold red]Bạn có chắc muốn xóa sản phẩm này không? (Y/N): [/bold red]").strip().lower()
        if confirm == 'y':
            self.products.remove(product)
            console.print("[bold green]✔ Xóa sản phẩm thành công![/bold green]\n")
        else:
            console.print("[yellow]Đã hủy thao tác xóa![/yellow]\n")

    def search_product(self):
        console.rule("[bold cyan]TÌM KIẾM SẢN PHẨM[/bold cyan]")
        keyword = Validator.get_non_empty_string("Nhập từ khóa tìm kiếm").lower()
    
        results = [p for p in self.products if keyword in p.name.lower() or keyword in p.id.lower()]

        if not results:
            console.print("[bold red]✘ Không tìm thấy sản phẩm phù hợp![/bold red]\n")
        else:
            self._print_table(results, title=f"Kết quả tìm kiếm cho: '{keyword}'")

    def statistics(self):
        console.rule("[bold cyan]THỐNG KÊ DOANH THU[/bold cyan]")
        if not self.products:
            console.print("[bold red]Chưa có dữ liệu để thống kê![/bold red]\n")
            return

        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        
        for p in self.products:
            if p.revenue_type in stats:
                stats[p.revenue_type] += 1

        # Tạo bảng thống kê nhỏ
        stat_table = Table(show_header=True, header_style="bold magenta")
        stat_table.add_column("Phân loại doanh thu", style="cyan")
        stat_table.add_column("Số lượng sản phẩm", justify="center", style="green")

        for r_type in ["Cao", "Khá", "Trung bình", "Thấp"]:
            stat_table.add_row(r_type, str(stats[r_type]))
            
        console.print(stat_table)
        print()

    def run(self):
        menu_text = (
            "[bold cyan]1.[/bold cyan] Hiển thị danh sách sản phẩm\n"
            "[bold cyan]2.[/bold cyan] Thêm sản phẩm mới\n"
            "[bold cyan]3.[/bold cyan] Cập nhật sản phẩm\n"
            "[bold cyan]4.[/bold cyan] Xóa sản phẩm\n"
            "[bold cyan]5.[/bold cyan] Tìm kiếm sản phẩm\n"
            "[bold cyan]6.[/bold cyan] Thống kê doanh thu\n"
            "[bold red]7. Thoát[/bold red]"
        )
        
        while True:
            # In Menu trong một khung Panel
            console.print(Panel(menu_text, title="[bold green]HỆ THỐNG QUẢN LÝ SẢN PHẨM[/bold green]", expand=False, border_style="green"))

            choice = console.input("[bold yellow]> Nhập lựa chọn của bạn: [/bold yellow]").strip()
            print() # Xuống dòng cho đẹp

            match(choice):
                case "1":
                    self.show_all()
                case "2":
                    self.add_product()
                case "3":
                    self.update_product()
                case "4":
                    self.delete_product()
                case "5":
                    self.search_product()
                case "6":
                    self.statistics()
                case "7":
                    console.print("[bold green]Cảm ơn bạn đã sử dụng phần mềm. Tạm biệt![/bold green]")
                    break
                case _:
                    console.print("[bold red]Lỗi:[/bold red] Lựa chọn không hợp lệ! Vui lòng chọn lại!\n")

if __name__ == "__main__":
    main = ProductManager()
    main.run()
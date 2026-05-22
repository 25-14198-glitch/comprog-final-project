import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class InventoryApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("School Supplies Inventory")
        self.geometry("450x650")
        self.configure(bg="#f5f6fa")

        # FILE NAME
        self.file_name = "inventory.json"

        # LOAD DATA (if exists)
        self.inventory = self.load_data()

        self.create_widgets()

    # 🔹 LOAD DATA
    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as f:
                return json.load(f)
        else:
            return [
                {"name": "Ballpen", "price": 10.0, "qty": 50},
                {"name": "Notebook", "price": 35.0, "qty": 30},
                {"name": "Pencil", "price": 8.0, "qty": 100},
                {"name": "Eraser", "price": 5.0, "qty": 40},
                {"name": "Ruler", "price": 15.0, "qty": 25},
                {"name": "Crayons", "price": 60.0, "qty": 10},
                {"name": "Marker", "price": 20.0, "qty": 15},
                {"name": "Folder", "price": 12.0, "qty": 20},
                {"name": "Glue", "price": 18.0, "qty": 3},
                {"name": "Sharpener", "price": 7.0, "qty": 12}
            ]

    # 🔹 SAVE DATA
    def save_data(self):
        with open(self.file_name, "w") as f:
            json.dump(self.inventory, f, indent=4)

    def create_widgets(self):
        tk.Label(self, text="Inventory Dashboard",
                 font=("Segoe UI", 16, "bold"),
                 bg="#f5f6fa").pack(pady=10)

        # ADD PRODUCT
        frame_add = tk.LabelFrame(self, text="Add Product", bg="white")
        frame_add.pack(fill="x", padx=10, pady=5)

        self.name = tk.Entry(frame_add)
        self.name.pack(fill="x", padx=5, pady=2)

        self.price = tk.Entry(frame_add)
        self.price.pack(fill="x", padx=5, pady=2)

        self.qty = tk.Entry(frame_add)
        self.qty.pack(fill="x", padx=5, pady=2)

        tk.Button(frame_add, text="Add",
                  bg="#2ecc71", fg="white",
                  command=self.add_product).pack(pady=5)

        # SEARCH
        self.search = tk.Entry(self)
        self.search.pack(fill="x", padx=10)
        self.search.insert(0, "Search product...")
        self.search.bind("<KeyRelease>", self.search_data)

        # TABLE
        columns = ("Name", "Price", "Quantity")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)

        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

        # DELETE
        tk.Button(self, text="Delete Selected",
                  bg="#e74c3c", fg="white",
                  command=self.delete_item).pack(pady=5)

        # UPDATE STOCK
        frame_update = tk.LabelFrame(self, text="Update Stock", bg="white")
        frame_update.pack(fill="x", padx=10, pady=5)

        self.update_name = tk.Entry(frame_update)
        self.update_name.pack(fill="x", padx=5, pady=2)

        self.update_qty = tk.Entry(frame_update)
        self.update_qty.pack(fill="x", padx=5, pady=2)

        tk.Button(frame_update, text="Update",
                  bg="#3498db", fg="white",
                  command=self.update_stock).pack(pady=5)

        # SUMMARY
        frame_summary = tk.LabelFrame(self, text="Summary", bg="white")
        frame_summary.pack(fill="x", padx=10, pady=5)

        self.summary_label = tk.Label(frame_summary, text="", bg="white")
        self.summary_label.pack()

        tk.Button(frame_summary, text="Compute",
                  command=self.compute_summary).pack(pady=5)

        # SAVE BUTTON (NEW)
        tk.Button(self, text="Save Data",
                  bg="#8e44ad", fg="white",
                  command=self.save_data).pack(pady=5)

        # EXIT
        tk.Button(self, text="Exit",
                  bg="black", fg="white",
                  command=self.quit).pack(pady=10)

        self.refresh_table()

    # FUNCTIONS
    def refresh_table(self):
        self.tree.delete(*self.tree.get_children())
        for item in self.inventory:
            self.tree.insert("", "end",
                             values=(item["name"], item["price"], item["qty"]))

    def add_product(self):
        name = self.name.get()
        price = self.price.get()
        qty = self.qty.get()

        if not name or not price or not qty:
            messagebox.showerror("Error", "Fill all fields")
            return

        try:
            price = float(price)
            qty = int(qty)
        except:
            messagebox.showerror("Error", "Invalid input")
            return

        self.inventory.append({
            "name": name,
            "price": price,
            "qty": qty
        })

        self.save_data()  # auto-save
        self.refresh_table()

        self.name.delete(0, tk.END)
        self.price.delete(0, tk.END)
        self.qty.delete(0, tk.END)

    def search_data(self, event):
        keyword = self.search.get().lower()
        self.tree.delete(*self.tree.get_children())

        for item in self.inventory:
            if keyword in item["name"].lower():
                self.tree.insert("", "end",
                                 values=(item["name"], item["price"], item["qty"]))

    def delete_item(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])["values"]
        name = item[0]

        self.inventory = [
            i for i in self.inventory if i["name"] != name
        ]

        self.save_data()  # auto-save
        self.refresh_table()

    def update_stock(self):
        name = self.update_name.get()
        qty = self.update_qty.get()

        try:
            qty = int(qty)
        except:
            messagebox.showerror("Error", "Invalid quantity")
            return

        for item in self.inventory:
            if item["name"].lower() == name.lower():
                item["qty"] = qty
                self.save_data()  # auto-save
                self.refresh_table()
                return

        messagebox.showerror("Error", "Product not found")

    def compute_summary(self):
        total = 0
        low = []

        for item in self.inventory:
            total += item["price"] * item["qty"]
            if item["qty"] <= 5:
                low.append(f"{item['name']} (Qty: {item['qty']})")

        text = "Low Stock:\n"
        text += "\n".join(low) if low else "None"
        text += f"\n\nTotal Value: ₱ {total}"

        self.summary_label.config(text=text)


if __name__ == "__main__":
    app = InventoryApp()
    app.mainloop()
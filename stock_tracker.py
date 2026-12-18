
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

# Predefined stock prices (sample values)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 150,
    "AMZN": 190
}

portfolio = []


# Calculate total investment
def calculate_total():
    total = sum(stock["total"] for stock in portfolio)
    total_label.config(text=f"Total Investment: ${total:,.2f}")


# Add stock
def add_stock():
    name = stock_entry.get().upper().strip()
    quantity = quantity_entry.get().strip()

    if not name or not quantity:
        messagebox.showwarning("Input Error", "Enter stock name and quantity")
        return

    if name not in stock_prices:
        messagebox.showerror(
            "Invalid Stock",
            "Available stocks: " + ", ".join(stock_prices.keys())
        )
        return

    try:
        qty = int(quantity)

        if qty <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror("Invalid Quantity", "Enter a positive whole number")
        return

    price = stock_prices[name]
    investment = price * qty

    stock = {
        "name": name,
        "quantity": qty,
        "price": price,
        "total": investment
    }

    portfolio.append(stock)

    table.insert(
        "",
        "end",
        values=(name, qty, price, investment)
    )

    stock_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)

    calculate_total()


# Delete selected stock
def delete_stock():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Selection Error", "Select a stock to delete")
        return

    for item in selected:
        values = table.item(item, "values")

        for stock in portfolio:
            if (
                stock["name"] == values[0]
                and str(stock["quantity"]) == str(values[1])
                and str(stock["price"]) == str(values[2])
                and str(stock["total"]) == str(values[3])
            ):
                portfolio.remove(stock)
                break

        table.delete(item)

    calculate_total()


# Save portfolio to CSV
def save_csv():
    if not portfolio:
        messagebox.showwarning("Empty Portfolio", "Add stocks before saving")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")],
        initialfile="stock_portfolio.csv"
    )

    if not file_path:
        return

    try:
        with open(file_path, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Stock Name",
                "Quantity",
                "Price",
                "Total Investment"
            ])

            for stock in portfolio:
                writer.writerow([
                    stock["name"],
                    stock["quantity"],
                    stock["price"],
                    stock["total"]
                ])

        messagebox.showinfo("Success", "Portfolio saved successfully!")

    except OSError as error:
        messagebox.showerror("File Error", str(error))


# Main window
root = tk.Tk()
root.title("Smart Stock Portfolio Tracker")
root.geometry("850x600")
root.configure(bg="#f0f2f5")
root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="SMART STOCK PORTFOLIO TRACKER",
    font=("Arial", 20, "bold"),
    bg="#1e293b",
    fg="white",
    pady=20
)
heading.pack(fill="x")


# Input frame
input_frame = tk.Frame(root, bg="#f0f2f5", pady=20)
input_frame.pack()

tk.Label(
    input_frame,
    text="Stock Name:",
    font=("Arial", 12),
    bg="#f0f2f5"
).grid(row=0, column=0, padx=10, pady=10)

stock_entry = tk.Entry(input_frame, font=("Arial", 12), width=15)
stock_entry.grid(row=0, column=1, padx=10)


tk.Label(
    input_frame,
    text="Quantity:",
    font=("Arial", 12),
    bg="#f0f2f5"
).grid(row=0, column=2, padx=10)

quantity_entry = tk.Entry(input_frame, font=("Arial", 12), width=15)
quantity_entry.grid(row=0, column=3, padx=10)


# Add button
add_button = tk.Button(
    input_frame,
    text="Add Stock",
    command=add_stock,
    bg="#2563eb",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15
)
add_button.grid(row=1, column=1, pady=15)


# Delete button
delete_button = tk.Button(
    input_frame,
    text="Delete Stock",
    command=delete_stock,
    bg="#dc2626",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15
)
delete_button.grid(row=1, column=2, pady=15)


# Portfolio table
columns = ("Stock", "Quantity", "Price", "Investment")

table = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=190, anchor="center")

table.pack(padx=30, pady=10)


# Total investment
total_label = tk.Label(
    root,
    text="Total Investment: $0.00",
    font=("Arial", 17, "bold"),
    bg="#f0f2f5",
    fg="#15803d"
)
total_label.pack(pady=15)


# Save button
save_button = tk.Button(
    root,
    text="Export Portfolio to CSV",
    command=save_csv,
    bg="#15803d",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=10
)
save_button.pack(pady=10)


# Run application
root.mainloop()

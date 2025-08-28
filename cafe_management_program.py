import tkinter as tk
from tkinter import messagebox

menu = {
    'Coffee': 50,
    'Sandwich': 80,
    'Pasta': 120,
    'Tea': 20,
    'Noodles': 150,
    'Pav Bhaji': 170,
    'Vada Pav': 170,
    'Pizza': 200,
    'Burger': 70,
    'Pakodi': 50,
}

order_details = {}
order_total = 0

def add_item():
    global order_total
    item = item_var.get()
    qty = qty_entry.get()

    if item not in menu:
        messagebox.showerror("Error", "Please select a valid item!")
        return
    if not qty.isdigit() or int(qty) <= 0:
        messagebox.showerror("Error", "Enter a valid quantity!")
        return

    qty = int(qty)
    if item in order_details:
        order_details[item] += qty
    else:
        order_details[item] = qty
    
    order_total_update()
    messagebox.showinfo("Added", f"{qty} {item}(s) added to your order.")

def remove_item():
    global order_total
    item = item_var.get()
    if item in order_details:
        try:
            qty = int(qty_entry.get())
            if qty <= 0:
                messagebox.showerror("Error", "Enter a valid quantity to remove.")
                return
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number!")
            return

        if qty >= order_details[item]:
            # agar user jitna remove karna chahta hai, utna ya zyada hai, to poora item remove karo
            del order_details[item]
            messagebox.showinfo("Removed", f"{item} removed from your order.")
        else:
            # sirf quantity kam kar do
            order_details[item] -= qty
            messagebox.showinfo("Updated", f"{qty} {item}(s) removed from your order.")
        
        order_total_update()
    else:
        messagebox.showwarning("Warning", f"{item} not found in your order.")

def order_total_update():
    global order_total
    order_total = sum(menu[i] * q for i, q in order_details.items())
    total_label.config(text=f"Total: Rs {order_total}")

def show_receipt():
    if not order_details:
        messagebox.showwarning("Empty", "No items in your order!")
        return

    receipt_window = tk.Toplevel(root)
    receipt_window.title("Receipt")
    receipt_text = tk.Text(receipt_window, width=40, height=15, bg="#fdf5e6", fg="#333333", font=("Courier", 12))
    receipt_text.pack(padx=10, pady=10)

    receipt_text.insert(tk.END, "--- Your Receipt ---\n\n")
    for item, qty in order_details.items():
        receipt_text.insert(tk.END, f"{item} x {qty} = Rs {menu[item]*qty}\n")

    discount = 0
    if order_total > 500:
        discount = order_total * 0.10
        receipt_text.insert(tk.END, f"\nDiscount: Rs {discount:.2f}")
    
    final_total = order_total - discount
    receipt_text.insert(tk.END, f"\nTotal Amount: Rs {final_total:.2f}\n")
    receipt_text.insert(tk.END, "\nThank you for visiting our cafe! ☕🍴")

def clear_order():
    global order_details, order_total
    order_details.clear()
    order_total_update()

# Main Window
root = tk.Tk()
root.title("Cafe Management System")
root.geometry("450x500")
root.configure(bg="#f5f5dc")  # Light cafe background

# Header
header = tk.Label(root, text="☕ Welcome to Our Cafe ☕", font=("Helvetica", 18, "bold"), bg="#f5f5dc", fg="#4b3621")
header.pack(pady=10)

# Menu Frame
menu_frame = tk.Frame(root, bg="#f5f5dc")
menu_frame.pack(pady=5)

item_var = tk.StringVar(value="Select Item")
item_menu = tk.OptionMenu(menu_frame, item_var, *menu.keys())
item_menu.config(width=15, font=("Arial", 12))
item_menu.grid(row=0, column=0, padx=5, pady=5)

qty_entry = tk.Entry(menu_frame, width=5, font=("Arial", 12))
qty_entry.grid(row=0, column=1, padx=5)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#f5f5dc")
btn_frame.pack(pady=10)

button_style = {"bg": "#d2b48c", "fg": "#fff", "font": ("Arial", 12), "width": 15}

tk.Button(btn_frame, text="Add Item", command=add_item, **button_style).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Remove Item", command=remove_item, **button_style).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Show Receipt", command=show_receipt, **button_style).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Clear Order", command=clear_order, **button_style).grid(row=1, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Exit", command=root.quit, **button_style).grid(row=2, column=0, columnspan=2, pady=10)

# Total Label
total_label = tk.Label(root, text="Total: Rs 0", font=("Helvetica", 14, "bold"), bg="#f5f5dc", fg="#4b3621")
total_label.pack(pady=10)

root.mainloop()

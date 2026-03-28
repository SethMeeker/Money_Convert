import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


def on_select():
    """Handle dropdown selection."""
    selected = combo.get()
    if selected:
        messagebox.showinfo("Selection", f"You selected: {selected}")
    else:
        messagebox.showwarning("Warning", "Please select an option first.")

def on_clear():
    """Clear the dropdown selection."""
    combo.set("")  # Reset selection

def on_convert():
    """Convert the amount based on selected currencies."""
    try:
        amount = float(amount_entry.get())
        from_currency = combo.get()
        to_currency = combo2.get()
        
        if not from_currency or not to_currency:
            messagebox.showwarning("Warning", "Please select both currencies.")
            return
        
        # Placeholder conversion rates
        rates = {
            "USD": 1.0,
            "EUR": 0.92,
            "GBP": 0.79,
            "JPY": 149.5
        }
        
        converted = amount * (rates[to_currency] / rates[from_currency])
        messagebox.showinfo("Result", f"{amount} {from_currency} = {converted:.2f} {to_currency}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

def clear_all():
    """Clear all input fields."""
    amount_entry.delete(0, tk.END)
    combo.set("")
    combo2.set("")

root = tk.Tk()
root.title("Money Converter")
root.geometry("400x400")

label = tk.Label(root, text="Welcome to Money Converter", font=("Arial", 16))
label.pack(pady=20)

frame = tk.Frame(root)
frame.pack(pady=10)

combo = ttk.Combobox(frame, values=["USD", "EUR", "GBP", "JPY"], state="readonly")
combo.pack(side=tk.LEFT, padx=5)

combo2 = ttk.Combobox(frame, values=["USD", "EUR", "GBP", "JPY"], state="readonly")
combo2.pack(side=tk.LEFT, padx=5)
combo.pack(pady=10)

amount_label = tk.Label(root, text="Amount:")
amount_label.pack(pady=5)

amount_entry = tk.Entry(root)
amount_entry.pack(pady=5)

button_convert = tk.Button(root, text="Convert", command=on_convert)
button_convert.pack(pady=5)

button_select = tk.Button(root, text="Select", command=on_select)
button_select.pack(pady=5)

button_clear = tk.Button(root, text="Clear", command=on_clear)
button_clear.pack(pady=5)

button_clear_all = tk.Button(root, text="Clear All", command=clear_all)
button_clear_all.pack(pady=5)

root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox
 
# ---------------- DATA ---------------- #
# List of appliances shown in the program
appliances = ["TV", "Fridge", "Washing Machine", "Computer", "Fan", "AC", "Food Processor", "Microwave", "WiFi"]
 
# Power rating (in watts) for each appliance
appliance_wattage = {
    "TV": 100,
    "Fridge": 150,
    "Washing Machine": 500, 
    "Computer": 200, 
    "Fan": 75,
    "AC": 1500,
    "Food Processor": 300,
    "Microwave": 1200,
    "WiFi": 20
}
 
# Cost of electricity per kWh
cost_per_kwh = 0.13
 
# ---------------- MAIN WINDOW ---------------- #
# Create the main window
root = tk.Tk()
root.title("Energy Usage Calculator")
root.geometry("1000x750")
 
# ---------------- INPUT FRAME ---------------- #
# Frame where user selects appliances and enters hours of usage
input_frame = tk.LabelFrame(root, text="Appliance Selection & Usage (hrs/day)")
input_frame.place(x=30, y=60, width=450, height=450)
 
# Dictionaries to store checkbox variables and hour entries
selected_vars = {}
hours_entries = {}
 
# Create a checkbox and entry box for each appliance
for i, appliance in enumerate(appliances):
    var = tk.IntVar()  # variable to track if appliance is selected
 
    chk = tk.Checkbutton(input_frame, text=appliance, variable=var)
    chk.grid(row=i, column=0, sticky="w", pady=5)
 
    entry = tk.Entry(input_frame, width=6)  # entry for hours used per day
    entry.grid(row=i, column=1)
    entry.insert(0, "0")  # default value
 
    selected_vars[appliance] = var
    hours_entries[appliance] = entry
 
# ---------------- TREEVIEW ---------------- #
# Frame to display table of energy and cost per appliance
table_frame = tk.LabelFrame(root, text="Appliance-wise Energy & Cost")
table_frame.place(x=500, y=60, width=460, height=250)
 
# Table with headings
tree = ttk.Treeview(table_frame, columns=("Appliance", "Hours", "kWh", "Cost"), show="headings")
tree.heading("Appliance", text="Appliance")
tree.heading("Hours", text="Hours")
tree.heading("kWh", text="Energy (kWh)")
tree.heading("Cost", text="Cost ($)")
 
tree.pack(fill="both", expand=True)
 
# ---------------- OUTPUT ---------------- #
# Text box to show final energy and solar report
result_text = tk.Text(root, height=12)
result_text.place(x=30, y=530, width=930, height=200)
 
# ---------------- CALCULATE FUNCTION ---------------- #
# Function runs when Calculate button is clicked
def calculate():
    # Clear previous table and report
    tree.delete(*tree.get_children())
    result_text.delete("1.0", tk.END)
 
    # Get list of selected appliances
    selected_appliances = [a for a in appliances if selected_vars[a].get() == 1]
 
    # If nothing selected, show warning
    if not selected_appliances:
        messagebox.showwarning("Warning", "Select at least one appliance.")
        return
 
    try:
        # Get hours entered by user for selected appliances
        usage_hours = {a: float(hours_entries[a].get()) for a in selected_appliances}
 
        # Calculate energy used in kWh for each appliance
        energy = {
            a: round((appliance_wattage[a] * usage_hours[a]) / 1000, 2)
            for a in selected_appliances
        }
 
        # Calculate cost for each appliance
        costs = {
            a: round(energy[a] * cost_per_kwh, 2)
            for a in selected_appliances
        }
 
        # Total energy calculations
        daily = round(sum(energy.values()), 2)
        monthly = round(daily * 30, 2)
        yearly = round(daily * 365, 2)
 
        # ---------------- Solar logic ---------------- #
        # Assume each solar panel produces 1.5 kWh per day
        panel_output = 1.5
        panels = max(1, round(daily / panel_output))
        solar_energy = round(panels * panel_output, 2)
 
        # Energy and money saved by solar
        saved_kwh = min(daily, solar_energy)
        saved_money = round(saved_kwh * cost_per_kwh, 2)
 
        # Solar installation cost and break-even time
        total_cost = panels * 250 + 500
        break_even = round(total_cost / saved_money, 1) if saved_money > 0 else "N/A"
 
        # ---------------- TABLE ---------------- #
        # Insert data into the table
        for a in selected_appliances:
            tree.insert("", "end", values=(a, usage_hours[a], energy[a], f"${costs[a]}"))
 
        # ---------------- REPORT ---------------- #
        # Create the final report text
        report = f"""
DAILY ENERGY REPORT
------------------------
Daily Energy: {daily} kWh
Monthly: {monthly} kWh
Yearly: {yearly} kWh
 
SOLAR ANALYSIS
------------------------
Panels Needed: {panels}
Solar Output: {solar_energy} kWh
 
SAVINGS
------------------------
Daily Savings: {saved_kwh} kWh | ${saved_money}
Monthly Savings: ${round(saved_money * 30, 2)}
Yearly Savings: ${round(saved_money * 365, 2)}
 
COST
------------------------
Total Solar Cost: ${total_cost}
Break-even: {break_even} days
"""
 
        # Display report in text box
        result_text.insert(tk.END, report)
 
    except ValueError:
        # Error if user enters non-numeric hours
        messagebox.showerror("Error", "Enter valid numeric hours.")
 
# ---------------- BUTTON ---------------- #
# Button to trigger calculation
btn = tk.Button(root, text="Calculate", command=calculate, bg="green", fg="white")
btn.place(x=500, y=330)

#deletes data and makes a copy of the default data set, like resetting the program
reset_btn = tk.Button(root, text="Reset", command=lambda: [tree.delete(*tree.get_children()), result_text.delete("1.0", tk.END), [hours_entries[a].delete(0, tk.END) or hours_entries[a].insert(0, "0") for a in appliances], [selected_vars[a].set(0) for a in appliances]], bg="red", fg="white")
reset_btn.place(x=600, y=330)
 
# ---------------- RUN ---------------- #
root.mainloop()
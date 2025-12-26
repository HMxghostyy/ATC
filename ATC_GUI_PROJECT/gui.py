# Comments for explaining

import tkinter as tk
from tkinter import ttk
from aircraft import Aircraft
from priority_queue import AircraftQueue

# ---------------- MAPS ---------------- #

PRIORITY_MAP = {
    1: "Emergency",
    2: "Medical",
    3: "VIP",
    4: "Regular"
}

OPERATION_MAP = {
    1: "Landing",
    2: "Take-off"
}

queue = AircraftQueue()

# Global references for real-time update
queue_window = None
queue_table = None

# ---------------- FUNCTIONS ---------------- #

def refresh_table():
    if queue_table is None:
        return

    # Clear existing rows
    for row in queue_table.get_children():
        queue_table.delete(row)

    # Reinsert updated data
    for ac in sorted(queue.queue):
        tag = "emergency" if ac.priority == 1 else ""
        queue_table.insert(
            "",
            "end",
            values=(
                ac.flight_number,
                ac.operation_type,
                PRIORITY_MAP[ac.priority]
            ),
            tags=(tag,)
        )


def add_aircraft():
    try:
        flight = flight_entry.get()
        op_choice = int(operation_entry.get())
        pr_choice = int(priority_entry.get())

        operation = OPERATION_MAP[op_choice]
        priority = pr_choice

        ac = Aircraft(flight, operation, priority)
        queue.add_aircraft(ac)

        # Clear inputs
        flight_entry.delete(0, tk.END)
        operation_entry.delete(0, tk.END)
        priority_entry.delete(0, tk.END)
        flight_entry.focus()

        status_label.config(text="Aircraft added successfully ✅", fg="green")

        # 🔥 REAL-TIME UPDATE
        refresh_table()

    except:
        status_label.config(text="Invalid input ❌ Use valid numbers only", fg="red")


def view_queue():
    global queue_window, queue_table

    # If already open, just bring it to front
    if queue_window is not None and queue_window.winfo_exists():
        queue_window.lift()
        return

    queue_window = tk.Toplevel(root)
    queue_window.title("Aircraft Queue")
    queue_window.geometry("600x300")

    tk.Label(
        queue_window,
        text="Highest priority aircraft are displayed first (1 = Highest)",
        font=("Arial", 10, "italic")
    ).pack(pady=5)

    columns = ("Flight", "Operation", "Priority")

    queue_table = ttk.Treeview(
        queue_window,
        columns=columns,
        show="headings"
    )
    queue_table.pack(fill="both", expand=True, padx=10, pady=10)

    queue_table.heading("Flight", text="Flight Number")
    queue_table.heading("Operation", text="Operation Type")
    queue_table.heading("Priority", text="Priority Level")

    queue_table.column("Flight", anchor="center")
    queue_table.column("Operation", anchor="center")
    queue_table.column("Priority", anchor="center")

    queue_table.tag_configure("emergency", background="#ffcccc")

    refresh_table()

    # Reset reference when window is closed
    def on_close():
        global queue_window, queue_table
        queue_window = None
        queue_table = None
        queue_window.destroy()

    queue_window.protocol("WM_DELETE_WINDOW", on_close)


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Aircraft Priority Management System")
root.geometry("450x350")

header = tk.Label(
    root,
    text="Aircraft Priority Management System",
    bg="green",
    fg="white",
    font=("Arial", 16, "bold"),
    pady=10
)
header.pack(fill="x")

form_frame = tk.Frame(root, padx=15, pady=15)
form_frame.pack(fill="x")

tk.Label(form_frame, text="Flight Number").grid(row=0, column=0, sticky="w", pady=5)
flight_entry = tk.Entry(form_frame)
flight_entry.grid(row=0, column=1, pady=5)

tk.Label(
    form_frame,
    text="Operation Type (1-Landing, 2-Take-off)"
).grid(row=1, column=0, sticky="w", pady=5)
operation_entry = tk.Entry(form_frame)
operation_entry.grid(row=1, column=1, pady=5)

tk.Label(
    form_frame,
    text="Priority (1-Emergency, 2-Medical, 3-VIP, 4-Regular)"
).grid(row=2, column=0, sticky="w", pady=5)
priority_entry = tk.Entry(form_frame)
priority_entry.grid(row=2, column=1, pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Aircraft",
    width=15,
    command=add_aircraft
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="View Queue",
    width=15,
    command=view_queue
).grid(row=0, column=1, padx=5)

status_label = tk.Label(root, text="", font=("Arial", 10))
status_label.pack()

root.mainloop()

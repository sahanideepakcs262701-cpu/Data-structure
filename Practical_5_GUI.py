import tkinter as tk
from tkinter import messagebox
from colorama import init, Fore, Style
import time
init()
class Deepak_PriorityQueue:
    def __init__(self, max_capacity):
        self.queue = []
        self.max_capacity = max_capacity
    def is_empty(self):
        return len(self.queue) == 0
    def is_full(self):
        return len(self.queue) >= self.max_capacity
    def enqueue(self, item, priority):
        if self.is_full():
            print(Fore.RED + "Priority Queue is full. Cannot enqueue." + Style.RESET_ALL)
            return        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])
        print(Fore.GREEN + f"Enqueued: {item} with priority {priority}" + Style.RESET_ALL)
        self.loading_animation()
    def dequeue(self):
        if self.is_empty():
            print(Fore.RED + "Priority Queue is empty. Cannot dequeue." + Style.RESET_ALL)
            return None
        item = self.queue.pop(0)[0]
        print(Fore.GREEN + f"Dequeued: {item}" + Style.RESET_ALL)
        self.loading_animation()
        return item
    def traverse(self):
        if self.is_empty():
            print(Fore.YELLOW + "Priority Queue is empty." + Style.RESET_ALL)
        else:
            print(Fore.CYAN + "Priority Queue contains:" + Style.RESET_ALL)
            for item, priority in self.queue:
                print(
                    Fore.CYAN +
                    f"Item: {item}, Priority: {priority}" +
                    Style.RESET_ALL
                )
    def show_ascending(self):
        if self.is_empty():
            print(Fore.YELLOW + "Priority Queue is empty." + Style.RESET_ALL)
        else:
            print(
                Fore.CYAN +
                "Priority Queue in ascending order:" +
                Style.RESET_ALL
            )
            for item, priority in sorted(self.queue, key=lambda x: x[1]):
                print(
                    Fore.CYAN +
                    f"Item: {item}, Priority: {priority}" +
                    Style.RESET_ALL
                )
    def show_descending(self):
        if self.is_empty():
            print(Fore.YELLOW + "Priority Queue is empty." + Style.RESET_ALL)
        else:
            print(
                Fore.CYAN +
                "Priority Queue in descending order:" +
                Style.RESET_ALL
            )
            for item, priority in sorted(
                self.queue,
                key=lambda x: x[1],
                reverse=True
            ):
                print(
                    Fore.CYAN +
                    f"Item: {item}, Priority: {priority}" +
                    Style.RESET_ALL
                )
    def loading_animation(self):
        for _ in range(3):
            for ch in ['-', '\\', '|', '/']:
                print(
                    Fore.BLUE +
                    f'\rLoading {ch}' +
                    Style.RESET_ALL,
                    end='',
                    flush=True
                )
                time.sleep(0.1)
        print(
            '\r' + ' ' * 20 + '\r',
            end='',
            flush=True
        )
class PriorityQueueGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Deepak Sahani - Priority Queue")
        self.root.geometry("850x650")
        self.root.resizable(False, False)
        self.pq = None
        title = tk.Label(
            root,
            text="PRIORITY QUEUE",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=10)
        name = tk.Label(
            root,
            text="Deepak Sahani",
            font=("Arial", 14, "bold")
        )
        name.pack(pady=5)
        capacity_frame = tk.Frame(root)
        capacity_frame.pack(pady=15)
        tk.Label(
            capacity_frame,
            text="Maximum Capacity:",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=0, padx=5)
        self.capacity_entry = tk.Entry(
            capacity_frame,
            width=15,
            font=("Arial", 12)
        )
        self.capacity_entry.grid(row=0, column=1, padx=5)

        tk.Button(
            capacity_frame,
            text="Create Queue",
            font=("Arial", 11, "bold"),
            width=15,
            command=self.create_queue
        ).grid(row=0, column=2, padx=10)
        input_frame = tk.LabelFrame(
            root,
            text="Queue Input",
            font=("Arial", 12, "bold")
        )
        input_frame.pack(pady=10)
        tk.Label(
            input_frame,
            text="Item:",
            font=("Arial", 11)
        ).grid(row=0, column=0, padx=10, pady=10)
        self.item_entry = tk.Entry(
            input_frame,
            width=20,
            font=("Arial", 11)
        )
        self.item_entry.grid(row=0, column=1, padx=10)
        tk.Label(
            input_frame,
            text="Priority:",
            font=("Arial", 11)
        ).grid(row=0, column=2, padx=10)
        self.priority_entry = tk.Entry(
            input_frame,
            width=10,
            font=("Arial", 11)
        )
        self.priority_entry.grid(row=0, column=3, padx=10)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="1. Enqueue",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.enqueue
        ).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="2. Dequeue",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.dequeue
        ).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="3. Traverse",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.traverse
        ).grid(row=0, column=2, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="4. Check if Empty",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.check_empty
        ).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="5. Check if Full",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.check_full
        ).grid(row=1, column=1, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="6. Ascending Order",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.show_ascending
        ).grid(row=1, column=2, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="7. Descending Order",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.show_descending
        ).grid(row=2, column=0, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="8. Exit",
            width=18,
            height=2,
            font=("Arial", 10, "bold"),
            command=self.exit_program
        ).grid(row=2, column=1, padx=5, pady=5)

        display_frame = tk.LabelFrame(
            root,
            text="Priority Queue Output",
            font=("Arial", 12, "bold")
        )
        display_frame.pack(pady=10)

        self.display = tk.Listbox(
            display_frame,
            width=75,
            height=10,
            font=("Courier New", 12)
        )
        self.display.pack(padx=10, pady=10)

        self.status = tk.Label(
            root,
            text="Enter capacity and click Create Queue",
            font=("Arial", 11, "bold")
        )
        self.status.pack(pady=5)
    def create_queue(self):

        try:
            max_capacity = int(self.capacity_entry.get())

            self.pq = Deepak_PriorityQueue(max_capacity)

            self.status.config(
                text=f"Priority Queue created with capacity: {max_capacity}"
            )

            self.display.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                "Priority Queue Created Successfully"
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter an integer value."
            )    def enqueue(self):
        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        item = self.item_entry.get()

        if item == "":
            messagebox.showerror(
                "Error",
                "Please enter an item."
            )
            return

        try:
            priority = int(self.priority_entry.get())

            if self.pq.is_full():

                messagebox.showerror(
                    "Queue Full",
                    "Priority Queue is full. Cannot enqueue."
                )
                return

            self.pq.enqueue(item, priority)

            self.status.config(
                text=f"Enqueued: {item} with priority {priority}"
            )

            self.refresh_display()

            self.item_entry.delete(0, tk.END)
            self.priority_entry.delete(0, tk.END)

        except ValueError:

            messagebox.showerror(
                "Error",
                "Invalid priority. Please enter an integer value."
            )
    def dequeue(self):

        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        if self.pq.is_empty():

            messagebox.showerror(
                "Queue Empty",
                "Priority Queue is empty. Cannot dequeue."
            )
            return

        item = self.pq.dequeue()

        self.status.config(
            text=f"Dequeued: {item}"
        )

        self.refresh_display()

    def traverse(self):

        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        self.display.delete(0, tk.END)

        if self.pq.is_empty():

            self.display.insert(
                tk.END,
                "Priority Queue is empty."
            )

            return

        self.display.insert(
            tk.END,
            "Item                       Priority"
        )

        self.display.insert(
            tk.END,
            "-" * 45
        )

        for item, priority in self.pq.queue:

            self.display.insert(
                tk.END,
                f"{item:<25} {priority}"
            )

    def check_empty(self):

        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        if self.pq.is_empty():

            messagebox.showinfo(
                "Check Empty",
                "Priority Queue is empty."
            )

            self.status.config(
                text="Priority Queue is empty."
            )

        else:

            messagebox.showinfo(
                "Check Empty",
                "Priority Queue is not empty."
            )

            self.status.config(
                text="Priority Queue is not empty."
            )

    def check_full(self):

        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        if self.pq.is_full():

            messagebox.showinfo(
                "Check Full",
                "Priority Queue is full."
            )

            self.status.config(
                text="Priority Queue is full."
            )

        else:

            messagebox.showinfo(
                "Check Full",
                "Priority Queue is not full."
            )

            self.status.config(
                text="Priority Queue is not full."
            )

    def show_ascending(self):

        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        self.display.delete(0, tk.END)

        if self.pq.is_empty():

            self.display.insert(
                tk.END,
                "Priority Queue is empty."
            )

            return

        self.display.insert(
            tk.END,
            "PRIORITY QUEUE IN ASCENDING ORDER"
        )

        self.display.insert(
            tk.END,
            "-" * 45
        )

        for item, priority in sorted(
            self.pq.queue,
            key=lambda x: x[1]
        ):

            self.display.insert(
                tk.END,
                f"Item: {item:<20} Priority: {priority}"
            )

    def show_descending(self):

        if self.pq is None:
            messagebox.showwarning(
                "Warning",
                "Please create the Priority Queue first."
            )
            return

        self.display.delete(0, tk.END)

        if self.pq.is_empty():

            self.display.insert(
                tk.END,
                "Priority Queue is empty."
            )

            return

        self.display.insert(
            tk.END,
            "PRIORITY QUEUE IN DESCENDING ORDER"
        )

        self.display.insert(
            tk.END,
            "-" * 45
        )

        for item, priority in sorted(
            self.pq.queue,
            key=lambda x: x[1],
            reverse=True
        ):

            self.display.insert(
                tk.END,
                f"Item: {item:<20} Priority: {priority}"
            )

    def refresh_display(self):

        self.display.delete(0, tk.END)

        if self.pq is None or self.pq.is_empty():

            self.display.insert(
                tk.END,
                "Priority Queue is empty."
            )

            return

        self.display.insert(
            tk.END,
            "Item                       Priority"
        )

        self.display.insert(
            tk.END,
            "-" * 45
        )

        for item, priority in self.pq.queue:

            self.display.insert(
                tk.END,
                f"{item:<25} {priority}"
            )

    def exit_program(self):

        answer = messagebox.askyesno(
            "Exit",
            "Do you want to exit?"
        )

        if answer:
            self.root.destroy()


def Main():

    root = tk.Tk()

    app = PriorityQueueGUI(root)

    root.mainloop()


if __name__ == "__main__":
    Main()

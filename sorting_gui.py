import random
import time
import tkinter as tk
from tkinter import messagebox, scrolledtext


# ---------------- Sorting Algorithms ----------------

def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)


def heap_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)
    return a


def quick_sort(arr):
    a = arr.copy()

    def _qs(low, high):
        if low < high:
            pivot = a[high]
            i = low - 1
            for j in range(low, high):
                if a[j] <= pivot:
                    i += 1
                    a[i], a[j] = a[j], a[i]
            a[i + 1], a[high] = a[high], a[i + 1]
            pi = i + 1
            _qs(low, pi - 1)
            _qs(pi + 1, high)

    _qs(0, len(a) - 1)
    return a


def counting_sort(arr):
    if not arr:
        return []
    a = arr.copy()
    max_val = max(a)
    count = [0] * (max_val + 1)

    for num in a:
        count[num] += 1

    for i in range(1, len(count)):
        count[i] += count[i - 1]

    output = [0] * len(a)
    for i in range(len(a) - 1, -1, -1):
        val = a[i]
        output[count[val] - 1] = val
        count[val] -= 1

    return output


# ---------------- GUI Application ----------------

class SortingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DAA Project - Sorting Algorithms")
        self.root.geometry("760x620")

        self.array = []
        self.sorted_results = {}
        self.time_labels = {}

        self._build_ui()

    def _build_ui(self):
        tk.Label(self.root, text="Sorting Algorithms", font=("Arial", 16, "bold")).pack(pady=10)

        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=5)

        tk.Label(top_frame, text="Size of Array:", font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.size_entry = tk.Entry(top_frame, width=12, font=("Arial", 11))
        self.size_entry.insert(0, "20")
        self.size_entry.grid(row=0, column=1, padx=5)

        tk.Button(top_frame, text="Generate Array", command=self.generate_array, font=("Arial", 10)).grid(row=0, column=2, padx=5)
        tk.Button(top_frame, text="Show Array", command=self.show_array, font=("Arial", 10)).grid(row=0, column=3, padx=5)
        tk.Button(top_frame, text="Run All & Benchmark", command=self.run_all, font=("Arial", 10)).grid(row=0, column=4, padx=5)

        stats_frame = tk.Frame(self.root)
        stats_frame.pack(pady=8)

        self.min_label = tk.Label(stats_frame, text="Minimum Element: -", font=("Arial", 11, "bold"))
        self.min_label.grid(row=0, column=0, padx=20)

        self.max_label = tk.Label(stats_frame, text="Maximum Element: -", font=("Arial", 11, "bold"))
        self.max_label.grid(row=0, column=1, padx=20)

        algo_frame = tk.LabelFrame(self.root, text="Algorithms", font=("Arial", 11, "bold"), padx=10, pady=10)
        algo_frame.pack(pady=10, fill="x", padx=20)

        algorithms = [
            ("Insertion Sort", insertion_sort),
            ("Heap Sort", heap_sort),
            ("Quick Sort", quick_sort),
            ("Counting Sort", counting_sort),
        ]

        tk.Label(algo_frame, text="Algorithm", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, sticky="w")
        tk.Label(algo_frame, text="Execution Time", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=15)
        tk.Label(algo_frame, text="Action", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=15)

        for idx, (name, func) in enumerate(algorithms, start=1):
            tk.Label(algo_frame, text=name, font=("Arial", 10)).grid(row=idx, column=0, padx=10, pady=5, sticky="w")

            t_lbl = tk.Label(algo_frame, text="- ms", font=("Arial", 10))
            t_lbl.grid(row=idx, column=1, padx=15, pady=5)
            self.time_labels[name] = t_lbl

            tk.Button(
                algo_frame,
                text="Show Sorted Array",
                command=lambda n=name, f=func: self.run_and_show_sorted(n, f),
                font=("Arial", 9),
            ).grid(row=idx, column=2, padx=15, pady=5)

        tk.Label(self.root, text="Output Console:", font=("Arial", 11, "bold")).pack(anchor="w", padx=20)
        self.output_box = scrolledtext.ScrolledText(self.root, width=85, height=14, font=("Consolas", 10))
        self.output_box.pack(pady=5, padx=20)

    def generate_array(self):
        try:
            size = int(self.size_entry.get())
            if size <= 0 or size > 200000:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a positive integer (1 to 200,000).")
            return

        upper_bound = max(100, size * 2)
        self.array = [random.randint(0, upper_bound) for _ in range(size)]
        self.sorted_results.clear()

        for lbl in self.time_labels.values():
            lbl.config(text="- ms")

        self.min_label.config(text=f"Minimum Element: {min(self.array)}")
        self.max_label.config(text=f"Maximum Element: {max(self.array)}")

        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, f"Generated array of size {size}.\nClick 'Show Array' or select an algorithm.\n")

    def show_array(self):
        if not self.array:
            messagebox.showwarning("No Array", "Generate an array first.")
            return
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, f"Original Array (size={len(self.array)}):\n{self.array}\n")

    def _measure(self, name, func):
        start = time.perf_counter()
        sorted_arr = func(self.array)
        end = time.perf_counter()
        elapsed_ms = (end - start) * 1000
        self.sorted_results[name] = sorted_arr
        self.time_labels[name].config(text=f"{elapsed_ms:.4f} ms")
        return elapsed_ms, sorted_arr

    def run_and_show_sorted(self, name, func):
        if not self.array:
            messagebox.showwarning("No Array", "Generate an array first.")
            return
        elapsed_ms, sorted_arr = self._measure(name, func)
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(
            tk.END,
            f"{name} | Time: {elapsed_ms:.4f} ms\nSorted Array:\n{sorted_arr}\n",
        )

    def run_all(self):
        if not self.array:
            messagebox.showwarning("No Array", "Generate an array first.")
            return
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, f"Benchmark for Array Size = {len(self.array)}\n" + "-" * 45 + "\n")
        for name, func in [
            ("Insertion Sort", insertion_sort),
            ("Heap Sort", heap_sort),
            ("Quick Sort", quick_sort),
            ("Counting Sort", counting_sort),
        ]:
            ms, _ = self._measure(name, func)
            self.output_box.insert(tk.END, f"{name:<16}: {ms:.4f} ms\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = SortingApp(root)
    root.mainloop()

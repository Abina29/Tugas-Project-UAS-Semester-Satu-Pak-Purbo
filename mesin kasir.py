import tkinter as tk
from tkinter import messagebox

class KasirApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Kasir Sederhana")
        self.root.geometry("500x400")

        # Variabel untuk menyimpan data keranjang
        self.keranjang = []
        self.total = 0.0

        # Label dan Entry untuk input item
        tk.Label(root, text="Nama Item:").grid(row=0, column=0, padx=10, pady=5)
        self.entry_nama = tk.Entry(root)
        self.entry_nama.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(root, text="Harga:").grid(row=1, column=0, padx=10, pady=5)
        self.entry_harga = tk.Entry(root)
        self.entry_harga.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(root, text="Jumlah:").grid(row=2, column=0, padx=10, pady=5)
        self.entry_jumlah = tk.Entry(root)
        self.entry_jumlah.grid(row=2, column=1, padx=10, pady=5)

        # Tombol untuk menambah item
        tk.Button(root, text="Tambah ke Keranjang", command=self.tambah_item).grid(row=3, column=0, columnspan=2, pady=10)

        # Listbox untuk menampilkan keranjang
        tk.Label(root, text="Keranjang:").grid(row=4, column=0, padx=10, pady=5)
        self.listbox_keranjang = tk.Listbox(root, width=50, height=10)
        self.listbox_keranjang.grid(row=5, column=0, columnspan=2, padx=10, pady=5)

        # Label untuk total
        tk.Label(root, text="Total:").grid(row=6, column=0, padx=10, pady=5)
        self.label_total = tk.Label(root, text="Rp 0.00")
        self.label_total.grid(row=6, column=1, padx=10, pady=5)

        # Tombol checkout dan reset
        tk.Button(root, text="Checkout", command=self.checkout).grid(row=7, column=0, pady=10)
        tk.Button(root, text="Reset Keranjang", command=self.reset).grid(row=7, column=1, pady=10)

    def tambah_item(self):
        nama = self.entry_nama.get()
        harga = self.entry_harga.get()
        jumlah = self.entry_jumlah.get()

        if not nama or not harga or not jumlah:
            messagebox.showerror("Error", "Semua field harus diisi!")
            return

        try:
            harga = float(harga)
            jumlah = int(jumlah)
            subtotal = harga * jumlah
            self.keranjang.append((nama, harga, jumlah, subtotal))
            self.listbox_keranjang.insert(tk.END, f"{nama} - Rp{harga} x {jumlah} = Rp{subtotal}")
            self.total += subtotal
            self.label_total.config(text=f"Rp {self.total:.2f}")
            # Reset input
            self.entry_nama.delete(0, tk.END)
            self.entry_harga.delete(0, tk.END)
            self.entry_jumlah.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Harga harus angka dan jumlah harus integer!")

    def checkout(self):
        if not self.keranjang:
            messagebox.showinfo("Info", "Keranjang kosong!")
            return
        messagebox.showinfo("Checkout", f"Total pembayaran: Rp {self.total:.2f}")
        self.reset()

    def reset(self):
        self.keranjang = []
        self.total = 0.0
        self.listbox_keranjang.delete(0, tk.END)
        self.label_total.config(text="Rp 0.00")

# Jalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = KasirApp(root)
    root.mainloop()

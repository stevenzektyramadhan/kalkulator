import tkinter as tk
import re

class Kalkulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator")
        self.root.geometry("400x550")
        self.root.resizable(True, True)
        
        # History perhitungan
        self.history = []
        
        # Setup UI
        self.setup_ui()
        
        # Keyboard binding
        self.root.bind('<Key>', self.keyboard_input)
        self.root.bind('<Return>', lambda e: self.tombol_sama_dengan())
        self.root.bind('<BackSpace>', lambda e: self.tombol_backspace())
        self.root.bind('<Escape>', lambda e: self.tombol_clear())
    
    def setup_ui(self):
        # Frame untuk history
        history_frame = tk.Frame(self.root, bg="#f0f0f0", height=50)
        history_frame.grid(row=0, column=0, columnspan=4, sticky="ew", padx=10, pady=(10, 5))
        
        self.history_label = tk.Label(
            history_frame, 
            text="", 
            font=('Arial', 10), 
            bg="#f0f0f0", 
            fg="gray",
            anchor="e"
        )
        self.history_label.pack(fill="x", padx=5, pady=5)
        
        # Layar kalkulator
        self.layar = tk.Entry(
            self.root, 
            font=('Arial', 24, 'bold'), 
            borderwidth=3,
            relief="solid",
            justify="right",
            bg="white",
            fg="#333"
        )
        self.layar.grid(row=1, column=0, columnspan=4, padx=10, pady=(5, 20), ipady=15)
        self.layar.insert(0, "0")
        
        # Layout Tombol
        buttons = [
            ('C', 2, 0, 'red', 'white'), 
            ('DEL', 2, 1, 'orange', 'white'), 
            ('(', 2, 2, '#4a90e2', 'white'), 
            (')', 2, 3, '#4a90e2', 'white'),
            
            ('7', 3, 0, '#e0e0e0', 'black'), 
            ('8', 3, 1, '#e0e0e0', 'black'), 
            ('9', 3, 2, '#e0e0e0', 'black'), 
            ('÷', 3, 3, '#4a90e2', 'white'),
            
            ('4', 4, 0, '#e0e0e0', 'black'), 
            ('5', 4, 1, '#e0e0e0', 'black'), 
            ('6', 4, 2, '#e0e0e0', 'black'), 
            ('×', 4, 3, '#4a90e2', 'white'),
            
            ('1', 5, 0, '#e0e0e0', 'black'), 
            ('2', 5, 1, '#e0e0e0', 'black'), 
            ('3', 5, 2, '#e0e0e0', 'black'), 
            ('-', 5, 3, '#4a90e2', 'white'),
            
            ('0', 6, 0, '#e0e0e0', 'black'), 
            ('.', 6, 1, '#e0e0e0', 'black'), 
            ('=', 6, 2, '#28a745', 'white'),
            ('+', 6, 3, '#4a90e2', 'white')
        ]
        
        for item in buttons:
            text, row, col, bg_color, fg_color = item
            
            if text == '=':
                btn = tk.Button(
                    self.root, 
                    text=text, 
                    font=('Arial', 18, 'bold'),
                    bg=bg_color, 
                    fg=fg_color,
                    activebackground='#218838',
                    activeforeground='white',
                    borderwidth=0,
                    command=self.tombol_sama_dengan,
                    cursor="hand2"
                )
                btn.grid(row=row, column=col, columnspan=1, sticky="nsew", padx=2, pady=2)
            elif text == 'C':
                btn = tk.Button(
                    self.root, 
                    text=text, 
                    font=('Arial', 16, 'bold'),
                    bg=bg_color, 
                    fg=fg_color,
                    activebackground='#c82333',
                    activeforeground='white',
                    borderwidth=0,
                    command=self.tombol_clear,
                    cursor="hand2"
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            elif text == 'DEL':
                btn = tk.Button(
                    self.root, 
                    text=text, 
                    font=('Arial', 14, 'bold'),
                    bg=bg_color, 
                    fg=fg_color,
                    activebackground='#e67e00',
                    activeforeground='white',
                    borderwidth=0,
                    command=self.tombol_backspace,
                    cursor="hand2"
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            else:
                btn = tk.Button(
                    self.root, 
                    text=text, 
                    font=('Arial', 16),
                    bg=bg_color, 
                    fg=fg_color,
                    activebackground='#d0d0d0' if bg_color == '#e0e0e0' else '#3a7bc8',
                    activeforeground='black' if bg_color == '#e0e0e0' else 'white',
                    borderwidth=0,
                    command=lambda t=text: self.tombol_tekan(t),
                    cursor="hand2"
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        
        # Konfigurasi responsif
        for i in range(2, 7):
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)
    
    def tombol_tekan(self, karakter):
        current = self.layar.get()
        
        # Jika layar menampilkan "0" atau "Error", ganti dengan input baru
        if current == "0" or current == "Error":
            if karakter in "×÷+-":
                # Jika operator, biarkan 0 tetap ada
                self.layar.delete(0, tk.END)
                self.layar.insert(0, "0" + karakter)
            else:
                self.layar.delete(0, tk.END)
                self.layar.insert(0, karakter)
            return
        
        # Validasi untuk mencegah operator berturut-turut
        if karakter in "×÷+-" and current and current[-1] in "×÷+-":
            # mengganti operator terakhir dengan yang baru
            self.layar.delete(len(current)-1, tk.END)
            self.layar.insert(tk.END, karakter)
            return
        
        # Validasi untuk mencegah titik desimal ganda dalam satu angka
        if karakter == ".":
            # mengambil angka terakhir setelah operator terakhir
            last_number = re.split(r'[×÷+\-()]', current)[-1]
            if "." in last_number:
                return  # Sudah ada titik, jangan tambah lagi
        
        # Validasi untuk mencegah kurung yang tidak valid
        if karakter == ")":
            open_count = current.count("(")
            close_count = current.count(")")
            if close_count >= open_count:
                return  # Sudah seimbang atau lebih banyak tutup
        
        # Tambahkan karakter ke layar
        self.layar.insert(tk.END, karakter)
    
    def tombol_clear(self):
        self.layar.delete(0, tk.END)
        self.layar.insert(0, "0")
        self.history_label.config(text="")
    
    def tombol_backspace(self):
        current = self.layar.get()
        if current and current != "0" and current != "Error":
            self.layar.delete(len(current)-1, tk.END)
            if not self.layar.get():
                self.layar.insert(0, "0")
    
    def tombol_sama_dengan(self):
        try:
            ekspresi = self.layar.get()
            
            # Simpan ekspresi asli untuk history
            ekspresi_asli = ekspresi
            
            # Mengganti simbol menjadi operator Python
            ekspresi = ekspresi.replace("×", "*").replace("÷", "/")
            
            # Validasi: Hanya izinkan karakter yang aman
            if not re.match(r'^[\d\+\-\*\/\.\(\)\s]+$', ekspresi):
                raise ValueError("Karakter tidak valid")
            
            # Validasi: Cek kurung seimbang
            if ekspresi.count("(") != ekspresi.count(")"):
                raise ValueError("Kurung tidak seimbang")
            
            hasil = self.hitung_aman(ekspresi)
            
            # Format hasil
            if isinstance(hasil, float):
                if hasil.is_integer():
                    hasil = int(hasil)
                else:
                    hasil = round(hasil, 10)  # Batasi desimal
            
            # Simpan ke history
            self.history.append(f"{ekspresi_asli} = {hasil}")
            if len(self.history) > 5:
                self.history.pop(0)
            
            # Update history label
            self.history_label.config(text=f"{ekspresi_asli} =")
            
            # menampilkan hasil
            self.layar.delete(0, tk.END)
            self.layar.insert(0, str(hasil))
            
        except ZeroDivisionError:
            self.layar.delete(0, tk.END)
            self.layar.insert(0, "Error: Dibagi 0")
        except (ValueError, SyntaxError, TypeError):
            self.layar.delete(0, tk.END)
            self.layar.insert(0, "Error: Sintaks")
        except Exception as e:
            self.layar.delete(0, tk.END)
            self.layar.insert(0, "Error")
    
    def hitung_aman(self, ekspresi):
       
        # Whitelist karakter yang diizinkan
        allowed_chars = set('0123456789+-*/.() ')
        if not all(c in allowed_chars for c in ekspresi):
            raise ValueError("Karakter tidak diizinkan")
        
        # Cegah penggunaan __ yang bisa akses fungsi berbahaya
        if '__' in ekspresi:
            raise ValueError("Ekspresi tidak valid")
        
        # Gunakan eval dengan namespace terbatas (tanpa built-in functions)
        return eval(ekspresi, {"__builtins__": {}}, {})
    
    def keyboard_input(self, event):
        """Handle input dari keyboard"""
        key = event.char
        
        # Mapping keyboard ke tombol kalkulator
        if key.isdigit() or key == '.':
            self.tombol_tekan(key)
        elif key == '+':
            self.tombol_tekan('+')
        elif key == '-':
            self.tombol_tekan('-')
        elif key == '*':
            self.tombol_tekan('×')
        elif key == '/':
            self.tombol_tekan('÷')
        elif key in '()':
            self.tombol_tekan(key)


if __name__ == "__main__":
    root = tk.Tk()
    app = Kalkulator(root)
    root.mainloop()
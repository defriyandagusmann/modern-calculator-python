import customtkinter as ctk

class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Kalkulator Modern")
        self.geometry("320x460")
        self.minsize(320, 460)
        self.resizable(True, True)

        # Tema dan warna default
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        # History Display (Kecil di atas primary display)
        self.history_var = ctk.StringVar(value="")
        self.history_display = ctk.CTkLabel(
            self, textvariable=self.history_var, font=ctk.CTkFont(size=14), text_color="gray", justify="right"
        )
        self.history_display.grid(row=0, column=0, columnspan=4, padx=20, pady=(15, 0), sticky="ne")

        # Variabel Display Utama
        self.display_var = ctk.StringVar(value="0")
        
        # Layar Display
        self.display = ctk.CTkEntry(
            self, 
            font=ctk.CTkFont(family="Helvetica", size=48, weight="bold"), 
            textvariable=self.display_var, 
            justify="right", 
            state="readonly",
            border_width=0,
            fg_color="transparent"
        )
        self.display.grid(row=1, column=0, columnspan=4, padx=20, pady=(0, 20), sticky="we")

        # Konfigurasi Grid layout untuk tombol
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure((2, 3, 4, 5, 6), weight=1)
        self.grid_rowconfigure(7, weight=0)

        # Daftar Tombol: (Teks, Baris, Kolom, [Colspan])
        buttons = [
            ('AC', 2, 0), ('Del', 2, 1), ('%', 2, 2), ('÷', 2, 3),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('×', 3, 3),
            ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('-', 4, 3),
            ('1', 5, 0), ('2', 5, 1), ('3', 5, 2), ('+', 5, 3),
            ('0', 6, 0, 2), ('.', 6, 2), ('=', 6, 3)
        ]

        # Pembuatan Tombol
        self.calc_buttons = []
        for btn in buttons:
            text = btn[0]
            row = btn[1]
            col = btn[2]
            colspan = btn[3] if len(btn) > 3 else 1

            # Pewarnaan tombol ala iOS/MacOS modern
            if text in ['AC', 'Del', '%']:
                fg_color = ("#a5a5a5", "#a5a5a5") # Light/Dark
                hover_color = ("#d4d4d2", "#d4d4d2")
                text_color = "black"
            elif text in ['÷', '×', '-', '+', '=']:
                fg_color = "#ff9f0a"
                hover_color = "#ffb340"
                text_color = "white"
            else:
                fg_color = ("#e5e5ea", "#333333") 
                hover_color = ("#d1d1d6", "#4d4d4d")
                text_color = ("black", "white")

            b = ctk.CTkButton(
                self, text=text, font=ctk.CTkFont(family="Helvetica", size=24, weight="bold"), 
                fg_color=fg_color, hover_color=hover_color, text_color=text_color,
                command=lambda t=text: self.on_button_click(t),
                corner_radius=20
            )
            b.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")
            self.calc_buttons.append(b)

        # Toggle Mode (Dark/Light)
        self.mode_switch = ctk.CTkSwitch(
            self, text="Dark Mode", command=self.toggle_mode, font=ctk.CTkFont(size=12)
        )
        self.mode_switch.select()
        self.mode_switch.grid(row=7, column=0, columnspan=4, padx=15, pady=10, sticky="w")

        # Status yang menunjukkan kalkulasi baru saja selesai
        self.last_was_eval = False
        
        # Event binding untuk auto-scale font ketika window di-resize
        self.bind("<Configure>", self.on_resize)
        self.current_scale = 48

    def on_resize(self, event):
        # Hanya jalankan jika event berasal dari main window (bukan widget lain di dalamnya)
        if event.widget == self:
            # Hitung rasio pembesaran (menggunakan basis awal 320x460)
            scale_w = event.width / 320
            scale_h = event.height / 460
            # Ambil scale minimum agar font proporsional dan tidak terpotong
            scale = min(scale_w, scale_h)
            
            # Hitung ukuran font baru berdasarkan scale
            new_large = max(24, int(48 * scale))
            new_medium = max(12, int(24 * scale))
            new_small = max(10, int(14 * scale))
            
            # Update hanya jika ukurannya berubah secara drastis
            if self.current_scale != new_large:
                self.current_scale = new_large
                
                # Set ukuran UI secara instan
                self.display.configure(font=ctk.CTkFont(family="Helvetica", size=new_large, weight="bold"))
                self.history_display.configure(font=ctk.CTkFont(size=new_small))
                
                # Set ulang ukuran font semua tombol
                btn_font = ctk.CTkFont(family="Helvetica", size=new_medium, weight="bold")
                for btn in self.calc_buttons:
                    btn.configure(font=btn_font)

    def toggle_mode(self):
        if self.mode_switch.get() == 1:
            ctk.set_appearance_mode("Dark")
            self.mode_switch.configure(text="Dark Mode")
        else:
            ctk.set_appearance_mode("Light")
            self.mode_switch.configure(text="Light Mode")

    def format_result(self, result):
        # Format hasil float (Buang .0 jika integer memadai)
        if isinstance(result, float) and result.is_integer():
            return int(result)
        # Pembulatan biar gak panjang banget untuk Float
        if isinstance(result, float):
            return round(result, 8)
        return result

    def update_display(self, text):
        text_str = str(text)
        self.display_var.set(text_str)
        
        # Pindahkan tampilan ke akhir teks supaya angka paling kanan yang baru diketik selalu terlihat
        # dan teks lama akan terdorong ke kiri.
        try:
            self.display.icursor("end")
            self.display.xview_moveto(1)
        except Exception:
            pass

    def trigger_vibrate(self):
        # Mencegah spam animasi kalau user nekan berkali-kali sangat cepat
        if self.history_var.get() == "Maksimal Angka!":
            return
            
        old_history = self.history_var.get()
        self.history_display.configure(text_color="#ff4444")
        self.history_var.set("Maksimal Angka!")
        
        def reset_notif():
            self.history_display.configure(text_color="gray")
            # Hanya kembalikan jika belum ditimpa operasi lain
            if self.history_var.get() == "Maksimal Angka!":
                self.history_var.set(old_history)
                
        self.after(1500, reset_notif)

        # Logika menggetarkan Window (mendapatkan posisi X, Y, W, H asli)
        try:
            x = self.winfo_x()
            y = self.winfo_y()
            w = self.winfo_width()
            h = self.winfo_height()
            # Deretan jarak piksel loncatan ke kiri dan kanan (X-axis) berangsur mengecil
            offsets = [12, -12, 10, -10, 8, -8, 5, -5, 3, -3, 0]
            def shake(idx=0):
                if idx < len(offsets):
                    self.geometry(f"{w}x{h}+{x+offsets[idx]}+{y}")
                    self.after(20, shake, idx+1)
                else:
                    # Kembalikan sempurna ke posisi semula
                    self.geometry(f"{w}x{h}+{x}+{y}")
            shake()
        except Exception:
            pass

    def on_button_click(self, char):
        current = self.display_var.get()

        if char == "AC":
            self.update_display("0")
            self.history_var.set("")
            self.last_was_eval = False
        elif char == "Del":
            if self.last_was_eval or current == "Error":
                self.update_display("0")
                self.history_var.set("")
                self.last_was_eval = False
            else:
                new_text = current[:-1]
                self.update_display(new_text if new_text else "0")
        elif char == "=":
            try:
                # Ganti simbol representasi ke operator python statis
                expr = current.replace("×", "*").replace("÷", "/")
                result = eval(expr)
                
                final_res = str(self.format_result(result))
                
                # Simpan di history
                self.history_var.set(current + " =")
                self.update_display(final_res)
                
                self.last_was_eval = True
            except Exception as e:
                self.update_display("Error")
                self.history_var.set(current + " =")
                self.last_was_eval = True
        elif char == "%":
            try:
                if current != "Error":
                    expr = current.replace("×", "*").replace("÷", "/")
                    result = eval(expr) / 100
                    final_res = str(self.format_result(result))
                    
                    self.history_var.set(current + "% =")
                    self.update_display(final_res)
                    self.last_was_eval = True
            except:
                self.update_display("Error")
                self.last_was_eval = True
        else: # Char adalah angka atau operator
            # Karena layar bisa diperlebar, batasan digeser ke 15 karakter
            if len(current) >= 15 and char.isdigit() and not self.last_was_eval:
                self.trigger_vibrate()
                return

            if current == "Error" or (self.last_was_eval and char.isdigit()):
                if char == ".":
                    self.update_display("0.")
                else:
                    self.update_display(char)
            elif current == "0":
                if char == ".":
                    self.update_display("0.")
                elif char in ['+', '-', '×', '÷']:
                    self.update_display("0" + char)
                else: 
                    self.update_display(char)
            else:
                # Menghindari dobel operator
                if current[-1] in ['+', '-', '×', '÷', '.'] and char in ['+', '-', '×', '÷', '.']:
                    self.update_display(current[:-1] + char)
                else:    
                    self.update_display(current + char)
                    
            if char in ['+', '-', '×', '÷'] and self.last_was_eval:
                self.history_var.set("") # bersihkan histori setelah pake operator ke hasil sebelumnya
            
            self.last_was_eval = False

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()

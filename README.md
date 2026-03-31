# Kalkulator Modern dengan Python

<p align="center">
  <img src="calculator-dark.png" alt="Tampilan Dark Mode Kalkulator" width="45%">
  &nbsp; &nbsp; &nbsp;
  <img src="calculator-light.png" alt="Tampilan Light Mode Kalkulator" width="45%">
</p>

Aplikasi kalkulator modern berbasis Graphical User Interface (GUI) yang dibuat menggunakan bahasa pemrograman Python dan library `customtkinter`.

## ✨ Fitur Unggulan
- **Desain Modern:** Mengusung desain antarmuka (*interface*) bersih yang serupa dengan kalkulator bawaan iOS/MacOS dengan sudut-sudut membulat (*rounded corners*).
- **Responsive Typography:** Ukuran *font* angka pada layar utama dan teks pada tombol akan membesar atau mengecil secara **otomatis dan proporsional** ketika Anda mengubah (*resize*) rasio ukuran jendela aplikasinya.
- **Fitur Animasi Getar:** Akan memberikan efek guncangan mekanis pada jendela layar (seperti notifikasi *error* macOS) apabila jumlah input angka telah mencapai batas maksimal, lengkap dengan indikator teks kemerahan.
- **Dark / Light Mode Toggle:** Dilengkapi *switch* bawaan untuk merubah keseluruhan tema tampilan layar secara instan.
- **History Sederhana:** Menampilkan riwayat operasi perhitungan yang terakhir kali dan sedang dieksekusi tepat di atas layar hasil utama.

## 🚀 Cara Instalasi & Menjalankan

1. Clone repositori ini ke komputer Anda:
   ```bash
   git clone https://github.com/defriyandagusmann/modern-calculator-python.git
   cd modern-calculator-python
   ```

2. Buat dan aktifkan lingkungan virtual (Virtual Environment):
   ```bash
   python -m venv venv
   
   # Untuk pengguna OS Windows:
   .\venv\Scripts\activate
   
   # Untuk pengguna OS Mac/Linux:
   source venv/bin/activate
   ```

3. Install paket/dependensi yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```

4. Jalankan aplikasinya:
   ```bash
   python main.py
   ```

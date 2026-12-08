from PIL import Image

# Penanda akhir pesan (delimiter) agar aplikasi tahu kapan harus berhenti membaca
PENANDA_AKHIR = "#####"

def teks_ke_biner(teks):
    """Mengubah teks string menjadi deretan string biner 8-bit."""
    return ''.join(format(ord(karakter), '08b') for karakter in teks)

def sisipkan_pesan(path_gambar, pesan_rahasia, path_simpan):
    """Fungsi ENCODE: Menyisipkan pesan rahasia ke dalam LSB piksel gambar."""
    # 1. Buka gambar dan pastikan format warnanya RGB (3 saluran: Merah, Hijau, Biru)
    gambar = Image.open(path_gambar).convert('RGB')
    lebar, tinggi = gambar.size
    
    # 2. Gabungkan pesan dengan penanda akhir, lalu ubah ke biner
    pesan_lengkap = pesan_rahasia + PENANDA_AKHIR
    biner_pesan = teks_ke_biner(pesan_lengkap)
    panjang_biner = len(biner_pesan)
    
    # 3. Cek apakah kapasitas gambar cukup menampung seluruh bit pesan
    kapasitas_maksimal = lebar * tinggi * 3
    if panjang_biner > kapasitas_maksimal:
        raise ValueError(f"Pesan terlalu panjang! Maksimal {kapasitas_maksimal // 8} karakter untuk gambar ini.")
    
    # 4. Ambil seluruh data piksel gambar
    piksel = list(gambar.getdata())
    piksel_baru = []
    indeks_bit = 0
    
    # 5. Telusuri setiap piksel (R, G, B) dan ubah bit terakhirnya (LSB)
    for r, g, b in piksel:
        if indeks_bit < panjang_biner:
            # Ubah LSB saluran Merah (R)
            r = (r & ~1) | int(biner_pesan[indeks_bit])
            indeks_bit += 1
        if indeks_bit < panjang_biner:
            # Ubah LSB saluran Hijau (G)
            g = (g & ~1) | int(biner_pesan[indeks_bit])
            indeks_bit += 1
        if indeks_bit < panjang_biner:
            # Ubah LSB saluran Biru (B)
            b = (b & ~1) | int(biner_pesan[indeks_bit])
            indeks_bit += 1
            
        piksel_baru.append((r, g, b))
    
    # 6. Buat gambar baru dari piksel yang sudah dimodifikasi dan simpan sebagai PNG
    gambar_stego = Image.new('RGB', (lebar, tinggi))
    gambar_stego.putdata(piksel_baru)
    gambar_stego.save(path_simpan, "PNG")

def ekstrak_pesan(path_gambar):
    """Fungsi DECODE: Membaca pesan rahasia dari LSB piksel gambar."""
    gambar = Image.open(path_gambar).convert('RGB')
    piksel = list(gambar.getdata())
    
    kumpulan_bit = ""
    pesan_hasil = ""
    
    # Telusuri setiap piksel dan ambil 1 bit terakhir dari R, G, dan B
    for r, g, b in piksel:
        for warna in (r, g, b):
            # Operasi (warna & 1) mengambil bit paling kanan (LSB)
            kumpulan_bit += str(warna & 1)
            
            # Setiap terkumpul 8 bit, ubah kembali menjadi 1 huruf
            if len(kumpulan_bit) == 8:
                karakter = chr(int(kumpulan_bit, 2))
                pesan_hasil += karakter
                kumpulan_bit = "" # Reset penampung 8-bit
                
                # Cek apakah penanda akhir sudah ditemukan
                if pesan_hasil.endswith(PENANDA_AKHIR):
                    # Kembalikan pesan asli tanpa penanda akhir
                    return pesan_hasil[:-len(PENANDA_AKHIR)]
                    
    return "" # Kembalikan kosong jika tidak ada pesan tersembunyi















import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import ImageTk

class AplikasiSteganografiLSB:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Steganografi Metode LSB")
        self.root.geometry("620x680")
        self.root.resizable(False, False)
        
        # Variabel penyimpan path gambar
        self.path_gambar_encode = None
        self.path_gambar_decode = None
        self.maks_karakter_encode = 0

        # --- HEADER APLIKASI ---
        header_frame = tk.Frame(root, bg="#2c3e50", pady=15)
        header_frame.pack(fill="x")
        
        judul = tk.Label(
            header_frame, 
            text="STEGANOGRAFI METODE LSB", 
            font=("Segoe UI", 16, "bold"), 
            bg="#2c3e50", 
            fg="white"
        )
        judul.pack()
        
        subjudul = tk.Label(
            header_frame, 
            text="Sisipkan dan Ekstrak Pesan Rahasia pada Citra Digital", 
            font=("Segoe UI", 9), 
            bg="#2c3e50", 
            fg="#bdc3c7"
        )
        subjudul.pack()

        # --- SISTEM TAB (ENCODE & DECODE) ---
        style = ttk.Style()
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[15, 5])
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill="both", padx=15, pady=15)

        self.tab_encode = ttk.Frame(self.notebook)
        self.tab_decode = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_encode, text="  Encode (Sisipkan Pesan)  ")
        self.notebook.add(self.tab_decode, text="  Decode (Baca Pesan)  ")

        # Bangun isi masing-masing tab
        self.bangun_tab_encode()
        self.bangun_tab_decode()

    # =========================================================================
    # TAMPILAN & FUNGSI TAB 1: ENCODE
    # =========================================================================
    def bangun_tab_encode(self):
        frame = tk.Frame(self.tab_encode, padx=15, pady=15)
        frame.pack(fill="both", expand=True)

        # 1. Tombol Pilih Gambar
        btn_pilih = tk.Button(
            frame, text="1. Pilih Gambar Asli (Cover Image)", 
            command=self.pilih_gambar_encode,
            font=("Segoe UI", 10, "bold"), bg="#3498db", fg="white", cursor="hand2", pady=5
        )
        btn_pilih.pack(fill="x")

        # Kotak Pratinjau Gambar
        self.label_preview_encode = tk.Label(
            frame, text="Belum ada gambar dipilih\n(Mendukung PNG, JPG, BMP)", 
            bg="#ecf0f1", fg="#7f8c8d", width=50, height=9, relief="groove"
        )
        self.label_preview_encode.pack(pady=10)

        self.label_info_encode = tk.Label(
            frame, text="Resolusi: - | Kapasitas Maksimal: 0 karakter", 
            font=("Segoe UI", 9, "italic"), fg="#34495e"
        )
        self.label_info_encode.pack()

        # 2. Input Pesan Rahasia
        tk.Label(frame, text="2. Masukkan Pesan Rahasia:", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(15, 5))
        
        self.text_pesan_encode = tk.Text(frame, height=6, font=("Segoe UI", 10), wrap="word")
        self.text_pesan_encode.pack(fill="x")
        self.text_pesan_encode.bind("<KeyRelease>", self.update_hitungan_karakter)

        self.label_hitung_karakter = tk.Label(
            frame, text="0 / 0 karakter", font=("Segoe UI", 9), fg="#7f8c8d"
        )
        self.label_hitung_karakter.pack(anchor="e", pady=(2, 10))

        # 3. Tombol Eksekusi Encode
        btn_proses = tk.Button(
            frame, text="3. Proses & Simpan Gambar Stego (.PNG)", 
            command=self.proses_encode,
            font=("Segoe UI", 11, "bold"), bg="#27ae60", fg="white", cursor="hand2", pady=8
        )
        btn_proses.pack(fill="x", pady=(5, 0))

    def pilih_gambar_encode(self):
        path = filedialog.askopenfilename(
            title="Pilih Gambar Asli",
            filetypes=[("File Gambar", "*.png *.jpg *.jpeg *.bmp")]
        )
        if not path:
            return
            
        self.path_gambar_encode = path
        img = Image.open(path)
        lebar, tinggi = img.size
        
        # Hitung kapasitas maksimal karakter (dikurangi 5 karakter untuk penanda akhir)
        self.maks_karakter_encode = max(0, ((lebar * tinggi * 3) // 8) - len(PENANDA_AKHIR))
        
        # Tampilkan thumbnail gambar di UI
        img_thumb = img.copy()
        img_thumb.thumbnail((220, 140))
        foto = ImageTk.PhotoImage(img_thumb)
        self.label_preview_encode.config(image=foto, text="", width=220, height=140)
        self.label_preview_encode.image = foto # Simpan referensi agar tidak dihapus garbage collector
        
        self.label_info_encode.config(
            text=f"Resolusi: {lebar}x{tinggi} px | Kapasitas Maksimal: {self.maks_karakter_encode:,} karakter"
        )
        self.update_hitungan_karakter()

    def update_hitungan_karakter(self, event=None):
        panjang_teks = len(self.text_pesan_encode.get("1.0", "end-1c"))
        warna = "#e74c3c" if panjang_teks > self.maks_karakter_encode else "#2c3e50"
        self.label_hitung_karakter.config(
            text=f"{panjang_teks:,} / {self.maks_karakter_encode:,} karakter", fg=warna
        )

    def proses_encode(self):
        if not self.path_gambar_encode:
            messagebox.showwarning("Peringatan", "Silakan pilih gambar asli terlebih dahulu!")
            return
            
        pesan = self.text_pesan_encode.get("1.0", "end-1c")
        if not pesan.strip():
            messagebox.showwarning("Peringatan", "Pesan rahasia tidak boleh kosong!")
            return
            
        if len(pesan) > self.maks_karakter_encode:
            messagebox.showerror("Error", "Pesan terlalu panjang untuk kapasitas gambar ini!")
            return

        path_simpan = filedialog.asksaveasfilename(
            title="Simpan Gambar Hasil Steganografi",
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")]
        )
        if not path_simpan:
            return

        try:
            sisipkan_pesan(self.path_gambar_encode, pesan, path_simpan)
            messagebox.showinfo("Berhasil", f"Pesan rahasia berhasil disisipkan!\nDisimpan di:\n{path_simpan}")
        except Exception as e:
            messagebox.showerror("Gagal", f"Terjadi kesalahan:\n{str(e)}")

    # =========================================================================
    # TAMPILAN & FUNGSI TAB 2: DECODE
    # =========================================================================
    def bangun_tab_decode(self):
        frame = tk.Frame(self.tab_decode, padx=15, pady=15)
        frame.pack(fill="both", expand=True)

        # 1. Tombol Pilih Gambar Stego
        btn_pilih = tk.Button(
            frame, text="1. Pilih Gambar Stego (.PNG / .BMP)", 
            command=self.pilih_gambar_decode,
            font=("Segoe UI", 10, "bold"), bg="#3498db", fg="white", cursor="hand2", pady=5
        )
        btn_pilih.pack(fill="x")

        # Kotak Pratinjau Gambar Stego
        self.label_preview_decode = tk.Label(
            frame, text="Belum ada gambar stego dipilih\n(Wajib format lossless PNG/BMP)", 
            bg="#ecf0f1", fg="#7f8c8d", width=50, height=9, relief="groove"
        )
        self.label_preview_decode.pack(pady=10)

        # 2. Tombol Eksekusi Decode
        btn_ekstrak = tk.Button(
            frame, text="2. Ekstrak Pesan Rahasia", 
            command=self.proses_decode,
            font=("Segoe UI", 11, "bold"), bg="#e67e22", fg="white", cursor="hand2", pady=8
        )
        btn_ekstrak.pack(fill="x", pady=(5, 15))

        # 3. Hasil Pesan Rahasia
        header_hasil = tk.Frame(frame)
        header_hasil.pack(fill="x")
        tk.Label(header_hasil, text="Hasil Pesan Rahasia:", font=("Segoe UI", 10, "bold")).pack(side="left")
        
        btn_salin = tk.Button(
            header_hasil, text="Salin Teks", command=self.salin_hasil,
            font=("Segoe UI", 8, "bold"), bg="#95a5a6", fg="white", cursor="hand2"
        )
        btn_salin.pack(side="right")

        self.text_hasil_decode = tk.Text(frame, height=7, font=("Segoe UI", 10), wrap="word", state="disabled", bg="#f9f9f9")
        self.text_hasil_decode.pack(fill="x", pady=(5, 0))

    def pilih_gambar_decode(self):
        path = filedialog.askopenfilename(
            title="Pilih Gambar Stego",
            filetypes=[("Lossless Image", "*.png *.bmp")]
        )
        if not path:
            return
            
        self.path_gambar_decode = path
        img = Image.open(path)
        img.thumbnail((220, 140))
        foto = ImageTk.PhotoImage(img)
        
        self.label_preview_decode.config(image=foto, text="", width=220, height=140)
        self.label_preview_decode.image = foto

    def proses_decode(self):
        if not self.path_gambar_decode:
            messagebox.showwarning("Peringatan", "Silakan pilih gambar stego terlebih dahulu!")
            return

        try:
            hasil = ekstrak_pesan(self.path_gambar_decode)
            self.text_hasil_decode.config(state="normal")
            self.text_hasil_decode.delete("1.0", "end")
            
            if hasil:
                self.text_hasil_decode.insert("1.0", hasil)
                messagebox.showinfo("Berhasil", "Pesan rahasia berhasil ditemukan dan diekstrak!")
            else:
                self.text_hasil_decode.insert("1.0", "[Tidak ditemukan pesan rahasia pada gambar ini]")
                messagebox.showwarning("Info", "Tidak ada pesan tersembunyi yang terdeteksi.")
                
            self.text_hasil_decode.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Gagal", f"Terjadi kesalahan saat membaca gambar:\n{str(e)}")

    def salin_hasil(self):
        teks = self.text_hasil_decode.get("1.0", "end-1c")
        if teks and not teks.startswith("[Tidak ditemukan"):
            self.root.clipboard_clear()
            self.root.clipboard_append(teks)
            messagebox.showinfo("Tersalin", "Pesan rahasia berhasil disalin ke clipboard!")

# --- MENJALANKAN APLIKASI ---
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiSteganografiLSB(root)
    root.mainloop()
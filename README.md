# TaskParallelism-Kompar

Proyek ini adalah demonstrasi **Task Parallelism** menggunakan modul `threading` bawaan Python. Program mensimulasikan alur kerja deteksi uang yang terdiri dari empat task berbeda yang dijalankan secara **bersamaan (paralel)** menggunakan thread.

---

## 📌 Deskripsi

Program ini menjalankan empat task secara paralel:

| Thread | Fungsi                  | Deskripsi                                      |
|--------|-------------------------|------------------------------------------------|
| Task 1 | `read_money_image()`    | Membaca dan memproses frame gambar uang        |
| Task 2 | `detect_watermark()`    | Mendeteksi pola watermark pada uang            |
| Task 3 | `save_detection_result()` | Menyimpan hasil deteksi                      |
| Task 4 | `system_log_monitor()`  | Memantau log sistem secara berkala             |

Setiap task berjalan secara independen dalam thread masing-masing, sehingga eksekusi keseluruhan lebih efisien dibanding dijalankan secara sekuensial.

---

## 🚀 Cara Menjalankan

Pastikan Python sudah terinstall (versi 3.x).

```bash
python taskParalelism.py
```

---

## 🛠 Teknologi

- **Python 3**
- **`threading`** — modul standar Python untuk manajemen thread
- **`time`** — untuk simulasi delay pada setiap task

---

## 📂 Struktur File

```
taskParalelism/
├── taskParalelism.py   # Script utama
└── README.md           # Dokumentasi proyek
```

---

## 📝 Catatan

- Program menggunakan `thread.join()` untuk memastikan semua thread selesai sebelum program berakhir.
- Output antar-task bisa muncul bercampur karena berjalan secara bersamaan — ini adalah perilaku normal dari parallelism.

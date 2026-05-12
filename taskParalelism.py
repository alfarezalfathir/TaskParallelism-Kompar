import threading
import time

# Task 1 : Membaca gambar uang
def read_money_image():
    print("[TASK 1] Reading money image...")
    
    for i in range(3):
        print(f"[TASK 1] Processing image frame {i+1}")
        time.sleep(1)

    print("[TASK 1] Image reading completed")


# Task 2 : Deteksi watermark
def detect_watermark():
    print("[TASK 2] Detecting watermark...")

    for i in range(3):
        print(f"[TASK 2] Checking watermark pattern {i+1}")
        time.sleep(1.5)

    print("[TASK 2] Watermark detection completed")


# Task 3 : Menyimpan hasil
def save_detection_result():
    print("[TASK 3] Saving detection result...")

    for i in range(2):
        print(f"[TASK 3] Saving process {i+1}")
        time.sleep(2)

    print("[TASK 3] Result successfully saved")


# Task 4 : Monitoring sistem
def system_log_monitor():
    print("[TASK 4] System monitoring started...")

    for i in range(5):
        print(f"[TASK 4] System log update {i+1}")
        time.sleep(0.8)

    print("[TASK 4] Monitoring completed")


# Membuat thread
thread1 = threading.Thread(target=read_money_image)
thread2 = threading.Thread(target=detect_watermark)
thread3 = threading.Thread(target=save_detection_result)
thread4 = threading.Thread(target=system_log_monitor)

# Menjalankan thread
thread1.start()
thread2.start()
thread3.start()
thread4.start()

# Menunggu semua thread selesai
thread1.join()
thread2.join()
thread3.join()
thread4.join()

print("All parallel tasks completed successfully")
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaKomentarTest:

    def __init__(self):
        print("[SETUP] Menginisialisasi Chrome WebDriver...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.base_url = "http://127.0.0.1:5000"
        self.driver.implicitly_wait(5)

    def login(self, username, password):
        """Melewati gerbang Login terlebih dahulu."""
        print(f"\n[ACTION] Login sebagai '{username}'...")
        self.driver.get(f"{self.base_url}/login")
        try:
            self.driver.find_element(By.NAME, "username").send_keys(username)
            self.driver.find_element(By.NAME, "password").send_keys(password)

            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r'Berapakah\s+(\d+)\s*\+\s*(\d+)', body_text)
            if match:
                jawaban = int(match.group(1)) + int(match.group(2))
                self.driver.find_element(By.NAME, "captcha").send_keys(str(jawaban))

            self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
            time.sleep(2)
        except Exception as e:
            print(f"[FAIL] Kesalahan saat login: {e}")

    def uji_tampilan_komentar(self):
        """Memvalidasi apakah tabel daftar komentar berhasil dimuat."""
        print("\n[ACTION] Membuka halaman Kelola Komentar...")
        self.driver.get(f"{self.base_url}/kelola-komentar")
        
        try:
            # Mengecek elemen header untuk memastikan halaman benar
            header = self.driver.find_element(By.TAG_NAME, "h5")
            if "Daftar Komentar Pembaca" in header.text:
                print("[PASS] Halaman Kelola Komentar berhasil dimuat.")
            
            # Mengecek apakah ada pesan tabel kosong
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            if "Belum ada komentar masuk" in body_text:
                print("[INFO] Tabel kosong, tidak ada komentar yang bisa dihapus.")
                return False # Mengembalikan False agar tes hapus dilewati
            else:
                print("[PASS] Ditemukan data komentar di dalam tabel.")
                return True

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat memuat halaman komentar: {e}")
            return False

    def uji_hapus_komentar(self):
        """Menguji fitur hapus komentar baris pertama."""
        print("\n[ACTION] Mencoba menghapus komentar pada baris pertama...")
        try:
            # Mencari tombol a.btn-danger pertama di dalam tabel
            btn_hapus = self.driver.find_element(By.CSS_SELECTOR, "a.btn-danger")
            
            self.driver.execute_script("arguments[0].scrollIntoView(true);", btn_hapus)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", btn_hapus)
            time.sleep(1) 

            # Menangani Alert
            alert = self.driver.switch_to.alert
            print(f"[INFO] Pop-up muncul dengan pesan: '{alert.text}'")
            alert.accept()
            print("[PASS] Berhasil menekan 'OK' pada konfirmasi penghapusan.")
            time.sleep(2)
            
        except Exception as e:
            print(f"[FAIL] Gagal menghapus komentar atau menangani alert: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Fungsional Kelola Komentar ---")
test_komentar = KelolaKomentarTest() 

AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_komentar.login(AKUN_USERNAME, AKUN_PASSWORD)

# 1. Uji Tampilan (Dan cek apakah ada komentar)
ada_komentar = test_komentar.uji_tampilan_komentar()

# 2. Uji Hapus Komentar (Hanya dijalankan jika tabel tidak kosong)
if ada_komentar:
    test_komentar.uji_hapus_komentar()

print("--- Pengujian Selesai ---\n")
# test_komentar.closeBrowser()
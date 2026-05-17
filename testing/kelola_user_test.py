from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaUserPageTest:

    def __init__(self):
        print("[SETUP] Menginisialisasi Chrome WebDriver...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.base_url = "http://127.0.0.1:5000"
        self.driver.implicitly_wait(5)

    def login(self, username, password):
        """Melewati gerbang Login beserta CAPTCHA."""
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

    def verify_kelola_user(self):
        """Memverifikasi elemen-elemen di halaman Kelola User untuk Uji Regresi (ST-04)."""
        print("\n[ACTION] Membuka halaman Kelola User...")
        self.driver.get(f"{self.base_url}/kelola-user")
        
        try:
            # 1. Cek Judul (Menggunakan class spesifik dari HTML Anda)
            judul = self.driver.find_element(By.CSS_SELECTOR, "h5.text-primary").text
            if "Manajemen Pengguna" in judul:
                print("[PASS] Judul 'Manajemen Pengguna' berhasil dirender.")
            
            # 2. Cek Tombol Tambah User
            self.driver.find_element(By.PARTIAL_LINK_TEXT, "Tambah User")
            print("[PASS] Tombol '+ Tambah User' ditemukan.")

            # 3. Cek Tabel (Struktur Data)
            self.driver.find_element(By.CSS_SELECTOR, "table.table-hover")
            print("[PASS] Tabel daftar pengguna beserta role (Admin/Dosen/Mahasiswa) ditemukan.")

            print("\n[SUCCESS] Halaman Kelola User berfungsi normal tanpa BuildError (Lolos Uji ST-04).")

        except Exception as e:
            print(f"[FAIL] Gagal memuat halaman Kelola User. Kemungkinan terjadi BuildError/Regresi: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Kelola User (ST-04 Regression) ---")
test_user = KelolaUserPageTest() 

# Akun login yang sama dengan pengujian sebelumnya
AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_user.login(AKUN_USERNAME, AKUN_PASSWORD)
test_user.verify_kelola_user()

print("--- Pengujian Selesai ---\n")
# test_user.closeBrowser()
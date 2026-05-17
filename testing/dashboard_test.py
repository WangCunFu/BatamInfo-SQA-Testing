from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class DashboardPageTest:

    def __init__(self):
        """Metode inisialisasi untuk menyiapkan WebDriver dan membuka browser."""
        print("[SETUP] Menginisialisasi Chrome WebDriver...")

        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.base_url = "http://127.0.0.1:5000"
        self.driver.implicitly_wait(5)

    def login(self, username, password):
        """Mengeksekusi login dan memecahkan CAPTCHA sebelum masuk ke Dashboard."""
        print(f"\n[ACTION] Mencoba login sebagai '{username}'...")
        self.driver.get(f"{self.base_url}/login")
        
        try:
            # 1. Isi Username & Password
            self.driver.find_element(By.NAME, "username").send_keys(username)
            self.driver.find_element(By.NAME, "password").send_keys(password)

          # 2. Baca soal CAPTCHA dan hitung jawabannya
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r'Berapakah\s+(\d+)\s*\+\s*(\d+)', body_text)
            
            if match:
                jawaban = int(match.group(1)) + int(match.group(2))
                self.driver.find_element(By.NAME, "captcha").send_keys(str(jawaban))
                print(f"[INFO] Robot berhasil menjawab CAPTCHA: {jawaban}")
                
            # 3. Klik Login
            self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
            time.sleep(2) # Beri waktu agar server merespons dan redirect ke dashboard
            
            # Validasi apakah berhasil masuk ke dashboard
            if "dashboard" in self.driver.current_url:
                print("[PASS] Login berhasil, sekarang berada di Dashboard.")
            else:
                print("[FAIL] Gagal masuk ke Dashboard. Cek username/password Anda.")
                
        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat form login: {e}")

    def checkElement(self, locator_type, locator_value):
        """Memeriksa apakah sebuah elemen ada di halaman."""
        try:
            if locator_type.lower() == 'id':
                element = self.driver.find_element(By.ID, locator_value)
            elif locator_type.lower() == 'css':
                element = self.driver.find_element(By.CSS_SELECTOR, locator_value)
            elif locator_type.lower() == 'partial_link_text':
                element = self.driver.find_element(By.PARTIAL_LINK_TEXT, locator_value)
            else:
                print(f"[ERROR] Tipe locator '{locator_type}' tidak didukung.")
                return False

            print(f"[PASS] Elemen dengan {locator_type}='{locator_value}' berhasil ditemukan.")
            return True

        except Exception as e:
            print(f"[FAIL] Elemen dengan {locator_type}='{locator_value}' TIDAK ditemukan.")
            return False

    def closeBrowser(self):
        """Menutup browser setelah pengujian selesai."""
        print("[TEARDOWN] Menutup browser...")
        self.driver.quit()


# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Halaman Dashboard ---")

test_dashboard = DashboardPageTest() 

# PENTING: Ubah dengan data akun yang ada di database MySQL Anda!
AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

# 1. Lakukan Login terlebih dahulu
test_dashboard.login(AKUN_USERNAME, AKUN_PASSWORD)

print("\n[ACTION] Mengecek elemen UI Dashboard...")
# 2. Cek Judul "Data Berita" (Berdasarkan class di tag h5)
test_dashboard.checkElement("css", "h5.mb-0")

# 3. Cek Tombol "+ Tambah Berita"
test_dashboard.checkElement("partial_link_text", "Tambah Berita")

# 4. Cek keberadaan Tabel Data (Berdasarkan class Bootstrap di tabel)
test_dashboard.checkElement("css", "table.table-hover")

print("\n--- Pengujian Selesai ---\n")
test_dashboard.closeBrowser()
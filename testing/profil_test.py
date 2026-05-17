from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class ProfilPageTest:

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

    def uji_halaman_profil(self, username_target):
        """Memvalidasi data pengguna dan interaksi tombol di halaman Profil."""
        print("\n[ACTION] Membuka halaman Profil Pengguna...")
        self.driver.get(f"{self.base_url}/profil")
        
        try:
            # 1. Validasi apakah Data Username ter-render dengan benar
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            if f"@{username_target}" in body_text:
                print(f"[PASS] Username '@{username_target}' berhasil dirender oleh template Jinja2.")
            else:
                print(f"[FAIL] Data username tidak ditemukan di layar.")

            # 2. Validasi elemen Role (Badge Info)
            badge_role = self.driver.find_elements(By.CSS_SELECTOR, ".badge.bg-info")
            if len(badge_role) > 0:
                print(f"[PASS] Elemen badge Role ditemukan dengan isi: '{badge_role[0].text}'.")

            # 3. Uji Klik Tombol Edit Profil
            print("[ACTION] Mencoba mengeklik tombol 'Edit Profil'...")
            btn_edit = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Edit Profil')]")
            
            self.driver.execute_script("arguments[0].scrollIntoView(true);", btn_edit)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", btn_edit)
            print("[INFO] Tombol 'Edit Profil' berhasil diklik (Catatan: Saat ini tombol tersebut belum memiliki aksi/link href).")
            time.sleep(2)
            
        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat memvalidasi halaman profil: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Fungsional Profil Pengguna ---")
test_profil = ProfilPageTest() 

AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_profil.login(AKUN_USERNAME, AKUN_PASSWORD)

# Menguji halaman profil untuk memastikan username 'mhs1' tampil
test_profil.uji_halaman_profil(AKUN_USERNAME)

print("--- Pengujian Selesai ---\n")
# test_profil.closeBrowser()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaHashtagTest:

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

    def uji_tambah_hashtag(self, nama_hashtag):
        """Menguji fitur penambahan hashtag."""
        print("\n[ACTION] Membuka halaman Kelola Hashtag...")
        self.driver.get(f"{self.base_url}/kelola-hashtag")
        
        try:
            print(f"[ACTION] Mencoba menambahkan hashtag: '{nama_hashtag}'")
            # Mengisi form nama hashtag
            self.driver.find_element(By.NAME, "nama_hashtag").send_keys(nama_hashtag)
            
            # Menekan tombol submit menggunakan JS Click
            btn_simpan = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            self.driver.execute_script("arguments[0].click();", btn_simpan)
            time.sleep(2)

            # Validasi apakah nama hashtag muncul di layar
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            if nama_hashtag in body_text:
                print(f"[PASS] Hashtag '{nama_hashtag}' berhasil ditambahkan ke dalam tabel.")
            else:
                print(f"[FAIL] Hashtag '{nama_hashtag}' tidak ditemukan setelah disimpan.")

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat menambah hashtag: {e}")

    def uji_hapus_hashtag(self, nama_hashtag):
        """Menguji fitur hapus menggunakan XPath spesifik."""
        print(f"\n[ACTION] Mencoba menghapus hashtag: '{nama_hashtag}'...")
        try:
            # SQA PRO TIP: Mencari baris tabel spesifik yang mengandung nama hashtag
            xpath_tombol = f"//tr[td[contains(., '{nama_hashtag}')]]//a[contains(@class, 'text-danger')]"
            btn_hapus = self.driver.find_element(By.XPATH, xpath_tombol)
            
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
            print(f"[FAIL] Gagal menghapus hashtag atau menangani alert: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Fungsional Kelola Hashtag ---")
test_hashtag = KelolaHashtagTest() 

AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_hashtag.login(AKUN_USERNAME, AKUN_PASSWORD)

# 1. Uji Tambah Hashtag
hashtag_tes = "#SQA_Selenium"
test_hashtag.uji_tambah_hashtag(hashtag_tes)

# 2. Uji Hapus Hashtag
test_hashtag.uji_hapus_hashtag(hashtag_tes)

print("--- Pengujian Selesai ---\n")
# test_hashtag.closeBrowser()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time
import re
import os

class AddDataPageTest:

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

    def isi_form_berita(self):
        """Mengisi form Tambah Berita secara otomatis."""
        print("\n[ACTION] Membuka halaman Tambah Berita...")
        self.driver.get(f"{self.base_url}/add-data")
        
        try:
            # 1. Isi Teks Standar
            self.driver.find_element(By.NAME, "judul").send_keys("Berita Robot Otomatis SQA")
            self.driver.find_element(By.NAME, "penulis").send_keys("Selenium WebDriver")
            self.driver.find_element(By.NAME, "konten").send_keys("Berita ini dihasilkan sepenuhnya oleh robot untuk menguji fungsionalitas form dan upload gambar pada modul ST-01.")
            print("[PASS] Teks Judul, Penulis, dan Konten terisi.")

            # 2. Upload Gambar (Sangat Penting untuk ST-01)
            # Mengambil jalur absolut (absolute path) dari gambar yang ada di folder testing
            jalur_gambar = os.path.abspath("testing/gambar_tes.jpg")
            
            # Memastikan file gambarnya benar-benar ada sebelum diunggah
            if os.path.exists(jalur_gambar):
                self.driver.find_element(By.NAME, "gambar").send_keys(jalur_gambar)
                print(f"[PASS] File gambar '{jalur_gambar}' berhasil disematkan.")
            else:
                print(f"[WARNING] Gambar uji coba tidak ditemukan di {jalur_gambar}.")

            # 3. Pilih Kategori dari Dropdown
            dropdown_kategori = Select(self.driver.find_element(By.NAME, "id_kategori"))
            dropdown_kategori.select_by_index(1) # Memilih opsi pertama yang tersedia
            print("[PASS] Kategori berhasil dipilih.")

            # 4. Centang Hashtag (Menggunakan index 0 untuk hashtag pertama)
            hashtag_checkbox = self.driver.find_elements(By.NAME, "hashtags")[0]
            if not hashtag_checkbox.is_selected():
                self.driver.execute_script("arguments[0].click();", hashtag_checkbox)
            print("[PASS] Hashtag berhasil dicentang.")

            # 5. Submit Form (Menggunakan JS Click untuk menghindari interception)
            submit_btn = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            
            # Gulir ke elemen tersebut
            self.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
            time.sleep(1)
            
            # Klik menggunakan eksekusi JavaScript
            self.driver.execute_script("arguments[0].click();", submit_btn)
            time.sleep(3) # Tunggu proses upload ke server selesai

            # Validasi akhir
            if "dashboard" in self.driver.current_url:
                print("[PASS] Form berhasil di-submit dan kembali ke Dashboard.")
            else:
                print("[FAIL] Gagal submit form.")

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat mengisi form: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Fungsional Tambah Data (ST-01) ---")
test_add_data = AddDataPageTest() 

AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_add_data.login(AKUN_USERNAME, AKUN_PASSWORD)
test_add_data.isi_form_berita()

print("--- Pengujian Selesai ---\n")
# test_add_data.closeBrowser()
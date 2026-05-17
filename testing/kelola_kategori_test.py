from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaKategoriTest:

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

    def uji_tambah_kategori(self, nama_kategori):
        """Menguji fitur penambahan kategori."""
        print("\n[ACTION] Membuka halaman Kelola Kategori...")
        self.driver.get(f"{self.base_url}/kelola-kategori")
        
        try:
            print(f"[ACTION] Mencoba menambahkan kategori: '{nama_kategori}'")
            # Mengisi form nama kategori
            self.driver.find_element(By.NAME, "nama_kategori").send_keys(nama_kategori)
            
            # Menekan tombol submit menggunakan JavaScript (mencegah interception)
            btn_simpan = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            self.driver.execute_script("arguments[0].click();", btn_simpan)
            time.sleep(2)

            # Validasi apakah nama kategori muncul di layar
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            if nama_kategori in body_text:
                print(f"[PASS] Kategori '{nama_kategori}' berhasil ditambahkan ke dalam tabel.")
            else:
                print(f"[FAIL] Kategori '{nama_kategori}' tidak ditemukan setelah disimpan.")

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat menambah kategori: {e}")

    def uji_hapus_kategori(self):
        """Menguji fitur hapus kategori dan menangani pop-up konfirmasi (Alert)."""
        print("\n[ACTION] Mencoba menghapus kategori teratas...")
        try:
            # Mencari tombol hapus (ikon trash) pertama yang ada di tabel
            btn_hapus = self.driver.find_element(By.CSS_SELECTOR, "a.text-danger")
            self.driver.execute_script("arguments[0].click();", btn_hapus)
            time.sleep(1) # Tunggu pop-up muncul

            # --- SQA PRO TIP: Menangani Alert JavaScript ---
            alert = self.driver.switch_to.alert
            pesan_alert = alert.text
            print(f"[INFO] Pop-up muncul dengan pesan: '{pesan_alert}'")
            
            # Menekan tombol 'OK' pada pop-up konfirmasi
            alert.accept()
            print("[PASS] Berhasil menekan 'OK' pada konfirmasi penghapusan.")
            time.sleep(2)
            
        except Exception as e:
            print(f"[FAIL] Gagal menghapus kategori atau menangani alert: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Fungsional Kelola Kategori ---")
test_kategori = KelolaKategoriTest() 

AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_kategori.login(AKUN_USERNAME, AKUN_PASSWORD)

# 1. Uji Tambah Kategori
test_kategori.uji_tambah_kategori("Kategori SQA Otomatis")

# 2. Uji Hapus Kategori
test_kategori.uji_hapus_kategori()

print("--- Pengujian Selesai ---\n")
# test_kategori.closeBrowser()
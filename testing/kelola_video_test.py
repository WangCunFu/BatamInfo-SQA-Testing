from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaVideoTest:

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

    def uji_tampilan_video(self):
        """Memvalidasi tombol tambah dan isi tabel video."""
        print("\n[ACTION] Membuka halaman Manajemen Video...")
        self.driver.get(f"{self.base_url}/kelola-video")
        
        try:
            # 1. Cek Header
            header = self.driver.find_element(By.TAG_NAME, "h5")
            if "Manajemen Video" in header.text:
                print("[PASS] Halaman Manajemen Video berhasil dimuat.")

            # 2. Cek Tombol Tambah Video
            btn_tambah = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Tambah Video")
            if btn_tambah:
                print("[PASS] Tombol navigasi '+ Tambah Video' tersedia.")

            # 3. Cek apakah ada baris data di dalam tabel (Mencari tag <tr> di dalam <tbody>)
            baris_tabel = self.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
            if len(baris_tabel) > 0:
                print(f"[PASS] Ditemukan {len(baris_tabel)} baris data video di dalam tabel.")
                return True
            else:
                print("[INFO] Tabel video saat ini kosong, pengujian hapus akan dilewati.")
                return False

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan saat memuat halaman video: {e}")
            return False

    def uji_hapus_video(self):
        """Menguji fitur hapus video baris pertama."""
        print("\n[ACTION] Mencoba menghapus video pada baris pertama...")
        try:
            # Mencari tombol hapus (a.btn-danger) pertama di tabel
            btn_hapus = self.driver.find_element(By.CSS_SELECTOR, "a.btn-danger")
            
            self.driver.execute_script("arguments[0].scrollIntoView(true);", btn_hapus)
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", btn_hapus)
            time.sleep(1) 

            # Menangani Alert JavaScript
            alert = self.driver.switch_to.alert
            print(f"[INFO] Pop-up muncul dengan pesan: '{alert.text}'")
            alert.accept()
            print("[PASS] Berhasil menekan 'OK' pada konfirmasi penghapusan.")
            time.sleep(2)
            
        except Exception as e:
            print(f"[FAIL] Gagal menghapus video atau menangani alert: {e}")

    def closeBrowser(self):
        print("\n[TEARDOWN] Menutup browser...")
        self.driver.quit()

# --- Eksekusi Utama ---
print("\n--- Memulai Pengujian Fungsional Manajemen Video ---")
test_video = KelolaVideoTest() 

AKUN_USERNAME = "mhs1"
AKUN_PASSWORD = "123"

test_video.login(AKUN_USERNAME, AKUN_PASSWORD)

# 1. Uji Tampilan Halaman
ada_video = test_video.uji_tampilan_video()

# 2. Uji Hapus (Hanya jika tabel ada isinya)
if ada_video:
    test_video.uji_hapus_video()

print("--- Pengujian Selesai ---\n")
# test_video.closeBrowser()
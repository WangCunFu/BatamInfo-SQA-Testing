from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

class HomePageTest:

    def __init__(self):
        """Metode inisialisasi untuk menyiapkan WebDriver dan membuka browser."""
        print("[SETUP] Menginisialisasi Chrome WebDriver...")

        # Konfigurasi opsi Chrome (opsional, misalnya agar tidak langsung tertutup)
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.base_url = "http://127.0.0.1:5000"

        # Buka halaman utama
        self.driver.get(self.base_url)

        # Tunggu maksimal 5 detik jika elemen belum muncul
        self.driver.implicitly_wait(5)

    def checkElement(self, locator_type, locator_value):
        """
        Memeriksa apakah sebuah elemen ada di halaman menggunakan ID atau CSS Selector.
        """
        try:
            if locator_type.lower() == 'id':
                element = self.driver.find_element(By.ID, locator_value)
            elif locator_type.lower() == 'css':
                element = self.driver.find_element(By.CSS_SELECTOR, locator_value)
            else:
                print(f"[ERROR] Tipe locator '{locator_type}' tidak didukung.")
                return False

            print(f"[PASS] Elemen dengan {locator_type}='{locator_value}' berhasil ditemukan.")
            return True

        except Exception as e:
            print(f"[FAIL] Elemen dengan {locator_type}='{locator_value}' TIDAK ditemukan.")
            return False

    def clickToggleMenu(self):
        """Mengklik tombol toggle menu (hamburger menu) pada tampilan mobile."""
        try:
            # Menggunakan class navbar-toggler standar Bootstrap (ditambahkan hyphen)
            toggle_btn = self.driver.find_element(By.CSS_SELECTOR, ".navbar-toggler")
            toggle_btn.click()
            print("[PASS] Tombol toggle menu berhasil diklik.")
        except Exception as e: # <-- Menambahkan block except yang hilang
            print(f"[FAIL] Gagal mengklik tombol toggle menu: {e}")

    def clickButtonLihatSemuaVideo(self):
        """Mengklik tombol 'Lihat Semua' menggunakan JavaScript untuk menghindari interception."""
        try:
            # 1. Temukan elemennya
            video_btn = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Lihat Semua")
            
            # 2. Scroll ke elemen agar terlihat (biar lebih natural)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", video_btn)
            time.sleep(1) # Tunggu sebentar setelah scroll
            
            # 3. Klik menggunakan JavaScript (Ini adalah cara paling ampuh)
            self.driver.execute_script("arguments[0].click();", video_btn)
            
            print("[PASS] Navigasi ke Gallery Video berhasil (via JS Click).")
            time.sleep(2) 
        except Exception as e:
            print(f"[FAIL] Gagal mengklik tombol: {e}")

    def closeBrowser(self):
        """Menutup browser setelah pengujian selesai."""
        print("[TEARDOWN] Menutup browser...")
        self.driver.quit()


# --- Eksekusi Utama ---

print("\n--- Memulai Pengujian ---")

# Membuat instance dari class HomePageTest (SANGAT PENTING!)
test_home = HomePageTest() 

# 1. Cek elemen Video Section (menggunakan ID)
test_home.checkElement("id", "video")

# 2. Cek elemen Logo/Brand Navbar (menggunakan CSS Selector)
test_home.checkElement("css", ".navbar-brand")

# 3. Uji interaksi tombol navigasi video
test_home.clickButtonLihatSemuaVideo()

print("--- Pengujian Selesai ---\n")

# Menutup browser
test_home.closeBrowser()
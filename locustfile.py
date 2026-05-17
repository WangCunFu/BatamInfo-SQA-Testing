# locustfile.py
from locust import HttpUser, task, between

class BatamInfoUser(HttpUser):
    # Waktu tunggu pengunjung saat membaca sebelum klik halaman lain (1-3 detik)
    wait_time = between(1, 3)

    # Angka 3 berarti tugas ini 3x lebih sering dilakukan (karena ini halaman utama)
    @task(3)
    def akses_beranda(self):
        self.client.get("/")

    # Angka 2 berarti pengunjung juga sering membaca spesifik artikel berita
    @task(2)
    def baca_berita(self):
        # Asumsi: Berita dengan ID 1 selalu ada di database Anda
        self.client.get("/berita/1") 
        
    # Angka 1 berarti tugas ini paling jarang dilakukan
    @task(1)
    def lihat_galeri(self):
        # Ganti "/video" dengan rute URL galeri video publik Anda jika ada
        self.client.get("/video")
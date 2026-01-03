import pygame
import sys
import random

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Latihan Koordinat")

# 1. Setup Variabel
posisi_x = 400
posisi_y = 300

WARNA_BG = (0, 0, 0) # Hitam
WARNA_PLAYER = (0, 255, 0) # Hijau Neon

# setup Musuh/Target
musuh_x = random.randint(0, 750) # Acak X dari 0 sampai 750
musuh_y = random.randint(0, 550) # Acak Y dari 0 sampai 550 
WARNA_MUSUH = (255, 0, 0) # Merah

skor = 0
# Membuat font. None artinya font default, 36 adalah ukurannya
font_game = pygame.font.Font(None, 36)

durasi_detik = 10
start_ticks = pygame.time.get_ticks() # Catat waktu saat game baru mulai

clock = pygame.time.Clock()
kecepatan = 10

# 2. Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    # Hitung berapa detik sudah berlalu
    seconds_passed = (pygame.time.get_ticks() - start_ticks) / 1000
    sisa_waktu = durasi_detik - seconds_passed
    
    # Cek jika waktu habis
    if sisa_waktu <= 0:
        print(f"GAME OVER! Skor Akhir Kamu: {skor}")
        pygame.quit()
        sys.exit()
    
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_LEFT] and posisi_x > 0:
        posisi_x -= kecepatan # Kurangi X (Gerak Kiri)
    if keys[pygame.K_RIGHT] and posisi_x < 750:
        posisi_x += kecepatan # Tambah X (Gerak Kanan)
            
    if keys[pygame.K_UP] and posisi_y > 0:
        posisi_y -= kecepatan # Kurang Y (Gerak Atas)
    if keys[pygame.K_DOWN] and posisi_y < 550:
        posisi_y += kecepatan # Tambah Y (Gerak Bawah)
    
    # Logika Tabrakan (Collision)
    player_rect = pygame.Rect(posisi_x, posisi_y, 50, 50)
    musuh_rect = pygame.Rect(musuh_x, musuh_y, 50, 50)
    
    # Cek apakah dua kotak ini bersentuhan?
    if player_rect.colliderect(musuh_rect):
        print("KENA! Pindah posisi...")
        skor += 1
        # Acak ulang posisi musuh
        musuh_x = random.randint(0, 750)
        musuh_y = random.randint(0, 550)
    
    # A. Bersihkan layar dulu (Cat ulang background)
    # Kalau ini dihapus, jejak pergerakan player akan tertinggal!
    screen.fill(WARNA_BG)
    
    # Render tulisan menjadi gambar
    text_surface = font_game.render(f"Skor: {skor}", True, (255, 255, 255))
    
    # Tempel tulisan ke layar di posisi (10, 10) alias pojok kiri atas
    screen.blit(text_surface, (10, 10))
    
    # Render teks waktu (Ambil 1 angka di belakang koma biar keren: 1.f)
    timer_text = font_game.render(f"Waktu: {int(sisa_waktu)}", True, (255, 255, 0)) # Warna Kuning
    screen.blit(timer_text, (650, 10))    
    # B. Gambar Kotak (Player)
    # Rumus: pygame.draw.rect(di_mana, warna, (x, y, lebar, tinggi))
    pygame.draw.rect(screen, WARNA_PLAYER, (posisi_x, posisi_y, 50, 50))
    pygame.draw.rect(screen, WARNA_MUSUH, (musuh_x, musuh_y, 50, 50))
    
    # C. Update Layar
    pygame.display.update()
    
    clock.tick(60) # Paksa game berjalan maksimal 60 kali per detik
    
    
    
    
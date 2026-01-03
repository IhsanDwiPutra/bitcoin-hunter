import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600
framerates = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bitcoin Hunter by Ihsan")

WARNA_BG = (255, 255, 255)

# WARNA_PLAYER = (0, 255, 0)
gambar_player_asli = pygame.image.load("player.png").convert_alpha()
gambar_player = pygame.transform.scale(gambar_player_asli, (50, 50))
player_panjang = 50
player_lebar = 50
player_x = 400
player_y = 300
kecepatan_player = 10

# WARNA_MUSUH = (255, 0, 0)
gambar_musuh_asli = pygame.image.load("coin.png").convert_alpha()
gambar_musuh = pygame.transform.scale(gambar_musuh_asli, (50, 50))
musuh_panjang = 50
musuh_lebar = 50
musuh_x = random.randint(0, (WIDTH - musuh_lebar))
musuh_y = random.randint(0, (HEIGHT - musuh_panjang))

# Load Background Music (Streaming, jadi ringan)
pygame.mixer.music.load("music2.mp3")

# Load Sound Effect (Dimuat utuh ke RAM, biar responsif)
suara_coin = pygame.mixer.Sound("coin.mp3")
suara_kalah = pygame.mixer.Sound("music1.mp3")

skor = 0
font_game = pygame.font.Font(None, 36)
durasi = 5
start_ticks = pygame.time.get_ticks()
clock = pygame.time.Clock()
game_aktif = True
pygame.mixer.music.play(-1)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # LOGIKA TOMBOL RESTART
        # Cek jika tombol Spasi ditekan DAN game sedang mati
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and (game_aktif == False):
                # Reset variabel lain di sini
                # Jangan lupa reset start_ticks!
                print("Restarting Game...")
                pygame.mixer.music.play(-1)
                suara_kalah.stop()
                game_aktif = True
                durasi = 5
                skor = 0
                start_ticks = pygame.time.get_ticks()
    
    if game_aktif:
        # === DUNIA HIDUP ===
        # Pindahkan semua logika gerak, hitung waktu, dan tabrakan ke sini.
        
        # - Logika Gerak
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_x > 0:
            player_x -= kecepatan_player
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player_x < (WIDTH - player_lebar):
            player_x += kecepatan_player
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and player_y > 0:
            player_y -= kecepatan_player
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and player_y < (HEIGHT - player_panjang):
            player_y += kecepatan_player
        
        # - Hitung Waktu 
        second_passed = (pygame.time.get_ticks() - start_ticks) // 1000
        sisa_waktu = durasi - second_passed
        
        # Logika mematikan saklar (Game Over Trigger)
        if sisa_waktu <= 0:
            pygame.mixer.music.stop()
            suara_kalah.play(-1)
            game_aktif = False # Matikan game
        
        # - Logika Tabrakan
        player_rect = pygame.Rect(player_x, player_y, player_lebar, player_panjang)
        musuh_rect = pygame.Rect(musuh_x, musuh_y, musuh_lebar, musuh_panjang)
        
        if player_rect.colliderect(musuh_rect):
            suara_coin.play()
            skor += 1
            durasi += 1
            musuh_x = random.randint(0, (WIDTH - musuh_lebar))
            musuh_y = random.randint(0, (HEIGHT - musuh_panjang))
        
    
    # === GAMBAR LAYAR ===
    screen.fill(WARNA_BG)
    
    if game_aktif:
        # Gambar Player, Musuh, Skor
        screen.blit(gambar_player, (player_x, player_y))
        screen.blit(gambar_musuh, (musuh_x, musuh_y))
        
        skor_text = font_game.render(f"Skor: {skor}", True, (0, 0, 0))
        waktu_text = font_game.render(f"Waktu: {sisa_waktu}", True, (255, 0, 0))
        
        screen.blit(skor_text, (10, 10))
        screen.blit(waktu_text, (650, 10))
        
    else:
        # Gambar Tulisan GAME OVER
        skor_akhir_text = font_game.render(f"Skor Anda: {skor}", True, (0, 0, 255))
        end_text = font_game.render("GAME OVER!", True, (255, 0, 0))
        lanjut_text = font_game.render("Tekan Spasi untuk 'Restart'", True, (0, 0, 0,))
        
        screen.blit(skor_akhir_text, (300, 280))
        screen.blit(end_text, (300, 300))
        screen.blit(lanjut_text, (300, 320))

    pygame.display.update()
    clock.tick(framerates)
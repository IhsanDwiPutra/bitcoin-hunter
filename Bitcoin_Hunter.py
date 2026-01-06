import pygame
import sys
import random

WIDTH = 800
HEIGHT = 600

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bitcoin Hunter")

# --- Background ---
background_asli = pygame.image.load("image\\bg.jpg").convert_alpha()
gambar_background = pygame.transform.scale(background_asli, (WIDTH, HEIGHT))

# --- Player ---
# WARNA_PLAYER = (0, 255, 0)
gambar_player_asli = pygame.image.load("image\\player.png").convert_alpha()
gambar_player = pygame.transform.scale(gambar_player_asli, (50, 50))
player_lebar = 50
player_panjang = 50
player_x = 400
player_y = 300
player_kecepatan = 5

# --- Enemy ---
# WARNA_MUSUH = (255, 0, 0)
gambar_musuh_asli = pygame.image.load("image\\coin.png").convert_alpha()
gambar_musuh = pygame.transform.scale(gambar_musuh_asli, (50, 50))
musuh_lebar = 50
musuh_panjang = 50
musuh_x = random.randint(0, (WIDTH - musuh_lebar))
musuh_y = random.randint(0, (HEIGHT - musuh_panjang))

# --- Box Waktu ---
# WARNA_BOX = (255, 255, 0)
gambar_box_asli = pygame.image.load("image\\apple.png").convert_alpha()
gambar_box = pygame.transform.scale(gambar_box_asli, (50, 50))
box_lebar = 25
box_panjang = 25
box_x = random.randint(0, (WIDTH - box_lebar))
box_y = random.randint(0, (HEIGHT - box_panjang))

# --- Bomb ---
gambar_bomb_asli = pygame.image.load("image\\bomb.png").convert_alpha()
gambar_bomb = pygame.transform.scale(gambar_bomb_asli, (50, 50))
bomb_lebar = 50
bomb_panjang = 50
bomb_x = random.randint(0, (WIDTH - bomb_lebar))
bomb_y = random.randint(0, (HEIGHT - bomb_panjang))

# --- Teks ---
font_main = pygame.font.Font(None, 36)
font_menu = pygame.font.Font(None, 50)

# --- Time ---
time = pygame.time.Clock()

# --- Sound ---
suara_koin = pygame.mixer.Sound("sound\\coin.mp3")
suara_kalah = pygame.mixer.Sound("sound\\fail.mp3")
suara_ding = pygame.mixer.Sound("sound\\ding1.wav")
suara_bomb = pygame.mixer.Sound("sound\\duar.wav")

# --- Music ---
pygame.mixer.music.load("music\\music_bg.mp3")


skor = 0
game_state = "menu"

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
                
            if event.key == pygame.K_SPACE and (game_state == "kalah" or game_state == "menu"):
                durasi = 5
                skor = 0
                start_ticks = pygame.time.get_ticks()
                player_kecepatan = 5
                game_state = "main"
                pygame.mixer.music.play(-1)
                

    if game_state == "main":
        # === LOGIKA GAME ===
        second_passed = (pygame.time.get_ticks() - start_ticks) // 1000
        waktu = durasi - second_passed
        if waktu < 0:
            suara_kalah.play()
            pygame.mixer.music.stop()
            game_state = "kalah"
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and player_x > 0:
            player_x -= player_kecepatan
        if keys[pygame.K_d] and player_x < (WIDTH - player_lebar):
            player_x += player_kecepatan
        if keys[pygame.K_w] and player_y > 0:
            player_y -= player_kecepatan
        if keys[pygame.K_s] and player_y < (HEIGHT - player_panjang):
            player_y += player_kecepatan
        
        # === Rect ===
        player_rect = pygame.Rect(player_x, player_y, player_lebar, player_panjang)
        musuh_rect = pygame.Rect(musuh_x, musuh_y, musuh_lebar, musuh_panjang)
        box_rect = pygame.Rect(box_x, box_y, box_lebar, box_panjang)
        bomb_rect = pygame.Rect(bomb_x, bomb_y, bomb_lebar, bomb_panjang)
        
        if player_rect.colliderect(musuh_rect):
            suara_koin.play()
            skor += 1
            musuh_x = random.randint(0, (WIDTH - musuh_lebar))
            musuh_y = random.randint(0, (HEIGHT - musuh_panjang))
            if skor < 10:
                player_kecepatan = 5
            elif skor >= 10 and skor < 20:
                player_kecepatan = 8
            else:
                player_kecepatan = 20
        
        if player_rect.colliderect(box_rect):
            suara_ding.play()
            durasi += 5
            box_x = random.randint(0, (WIDTH - box_lebar))
            box_y = random.randint(0, (HEIGHT - box_panjang))
        
        if player_rect.colliderect(bomb_rect):
            suara_bomb.play()
            durasi -= 5
            bomb_x = random.randint(0, (WIDTH - bomb_lebar))
            bomb_y = random.randint(0, (HEIGHT - bomb_panjang))
            
    # === TEKS ===
        skor_teks = font_main.render(f"Skor: {skor}", True, (255, 0, 0))
        waktu_teks = font_main.render(f"Waktu: {waktu}", True, (255, 255, 0))
        level1_teks = font_main.render("Level 1 (Skor 0-9)", True, (0, 0, 255))
        level2_teks = font_main.render("Level 2 (Skor 10-19)", True, (0, 0, 255))
        level3_teks = font_main.render("Level 3 (Skor 20+)", True, (0, 0, 255))
        
    
    end1_teks = font_menu.render("GAME OVER!!!", True, (255, 0, 0))
    end2_teks = font_menu.render(f"Skor Anda: {skor}", True, (0, 0, 255))
    menu1_teks = font_menu.render("Bitcoin Hunter by Ihsan Dwi Putra 31-12-2025", True, (255, 0, 0))
    menu2_teks = font_main.render("Tekan tombol 'spasi' untuk main", True, (0, 255, 0))

    # === GAMBAR LAYAR ===
    screen.blit(gambar_background, (0, 0))

    if game_state == "main":    
        screen.blit(gambar_player, (player_x, player_y))
        screen.blit(gambar_musuh, (musuh_x, musuh_y))
        screen.blit(gambar_box, (box_x, box_y))
        screen.blit(gambar_bomb, (bomb_x, bomb_y))
        screen.blit(skor_teks, (10, 10))
        screen.blit(waktu_teks, (650, 10))
        if skor < 10:
            screen.blit(level1_teks, (10,550))
        elif skor >= 10 and skor < 20:
            screen.blit(level2_teks, (10, 550))
        else:
            screen.blit(level3_teks, (10, 550))
        
    elif game_state == "menu":
        screen.blit(menu1_teks, (30, 230))
        screen.blit(menu2_teks, (200, 290))
    else:
        screen.blit(end1_teks, (300, 200))
        screen.blit(end2_teks, (300, 250))
        screen.blit(menu2_teks, (300, 300))
        
        
    pygame.display.update()
    time.tick(60)
import pygame
import sys
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Game Apa Ini?")

WARNA_BG = (0, 0, 0)

player_x = 400
player_y = 300
player_panjang = 50
player_lebar = 50
WARNA_PLAYER = (0, 255, 0)
kecepatan = 10

musuh_x = random.randint(0, 750)
musuh_y = random.randint(0, 550)
WARNA_MUSUH = (255, 0, 0)

skor = 0
font_game = pygame.font.Font(None, 36)

durasi_detik = 10
start_ticks = pygame.time.get_ticks()

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    second_passed = (pygame.time.get_ticks() - start_ticks) // 1000
    sisa_waktu = durasi_detik - second_passed
    
    keys = pygame.key.get_pressed()
    
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and player_x > 0: # Kiri
        player_x -= kecepatan
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and player_x < (800 - player_lebar): # Kanan
        player_x += kecepatan
    if (keys[pygame.K_w] or keys[pygame.K_UP]) and player_y > 0:
        player_y -= kecepatan
    if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and player_y < (600 - player_panjang):
        player_y += kecepatan
    
    player_rect = pygame.Rect(player_x, player_y, player_lebar, player_panjang)
    musuh_rect = pygame.Rect(musuh_x, musuh_y, 50, 50)
    
    if player_rect.colliderect(musuh_rect):
        print("Terkena Hit")
        skor += 1
        musuh_x = random.randint(0, 750)
        musuh_y = random.randint(0, 550)
    
    screen.fill(WARNA_BG)
    
    pygame.draw.rect(screen, WARNA_PLAYER, (player_x, player_y, player_lebar, player_panjang))
    pygame.draw.rect(screen, WARNA_MUSUH, (musuh_x, musuh_y, 50, 50))
    
    text_surface = font_game.render(f"Skor: {skor}", True, (255, 255, 255))
    screen.blit(text_surface, (10, 10))
    
    timer_text = font_game.render(f"Waktu: {int(sisa_waktu)}", True, (255, 255, 0))
    screen.blit(timer_text, (650, 10))
    
    if sisa_waktu <= 0:
        print("Game Over")
        running = False
    
    pygame.display.update()
    
    clock.tick(60)


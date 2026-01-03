import pygame
import sys

class Mobil:
    
    def __init__(self, posisi_x, posisi_y, kecepatan, warna):
        self.posisi_x = posisi_x
        self.posisi_y = posisi_y
        self.kecepatan = kecepatan
        self.warna = warna
    
    def mobil_jalan(self):
        self.posisi_x += self.kecepatan
        if self.posisi_x > 800:
            self.posisi_x = 0
    
    def gambar_mobil(self, layar):
        pygame.draw.rect(layar, self.warna, (self.posisi_x, self.posisi_y, 50, 50))

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Game Apa Ini?")

WARNA_PLAYER = (0, 255, 0)
player_x = 350
player_y = 550
kecepatan = 5

WARNA_ENEMY = (255, 0, 0)
musuh_x = 0
musuh_y = 400
kecepatan_musuh = 3

mobil1 = Mobil(musuh_x, musuh_y, kecepatan_musuh, WARNA_ENEMY)


time = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    # === LOGIC ===
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player_x -= kecepatan
    if keys[pygame.K_d]:
        player_x += kecepatan
    if keys[pygame.K_w]:
        player_y -= kecepatan
    if keys[pygame.K_s]:
        player_y += kecepatan
    
    mobil1.mobil_jalan()
    
    # === END LOGIC ===
    
    
    
    
    
    # === DRAW ===
    screen.fill((255, 255, 255))
    
    pygame.draw.rect(screen, WARNA_PLAYER, (player_x, player_y, 50, 50))
    mobil1.gambar_mobil(screen)
    
    # === END DRAW ===
    
    pygame.display.update()
    time.tick(60)
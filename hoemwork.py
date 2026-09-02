import pygame

pygame.init()

WIDTH = 700
HEIGHT = 500
screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption("Orange game")

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("orange.png")
        self.image = pygame.transform.scale(self.image, (70, 70))
        self.rect = self.image.get_rect()

    def update(self, pressed_keys):
        if pressed_keys[pygame.K_UP]:
            self.rect.move_ip(0, -2)
        if pressed_keys[pygame.K_DOWN]:
            self.rect.move_ip(0, 2)
        if pressed_keys[pygame.K_RIGHT]:
            self.rect.move_ip(2, 0)
        if pressed_keys[pygame.K_LEFT]:
            self.rect.move_ip(-2, 0)

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT

sprites = pygame.sprite.Group()

def start_game():
    orange = Player()
    sprites.add(orange)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)

        pressed_keys = pygame.key.get_pressed()
        orange.update(pressed_keys)

        bg = pygame.image.load("grassland.webp")
        bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))
        screen.blit(bg, (0, 0))
        sprites.draw(screen)
        pygame.display.update()

start_game()

import pygame

pygame.init()

WIDTH = 700
HEIGHT = 500
screen = pygame.display.set_mode([WIDTH,HEIGHT])
pygame.display.set_caption("Space game")

class Player(pygame.sprite.Sprite):

    def __init__(self):
        # super() takes the attributes of a sprite class whice is also known as the parent class
        super().__init__()

        self.image=pygame.image.load("rocket.png")
        self.image = pygame.transform.scale(self.image,(70 ,100))
        self.rect=self.image.get_rect()

    def update(self,pressed_keys):
        if(pressed_keys[pygame.K_UP]):
            self.rect.move_ip(0,-2)

        if(pressed_keys[pygame.K_DOWN]):
            self.rect.move_ip(0,+2)

        if(pressed_keys[pygame.K_RIGHT]):
            self.rect.move_ip(+2,0)

        if(pressed_keys[pygame.K_LEFT]):
            self.rect.move_ip(-2,0)

        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > 700:
            self.rect.right = 700

        if self.rect.top < 0:
            self.rect.top = 0

        if self.rect.bottom > 500:
            self.rect.bottom = 500

sprites = pygame.sprite.Group()

def start_game():
    rocket = Player()
    sprites.add(rocket)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)
        pressed_keys = pygame.key.get_pressed()
        rocket.update(pressed_keys)
        bg = pygame.image.load("bg.webp")
        bg = pygame.transform.scale(bg,(700,500))
        screen.blit(bg,(0,0))
        sprites.draw(screen)
        pygame.display.update()

start_game()
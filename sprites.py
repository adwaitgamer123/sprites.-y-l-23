import pygame
import random

pygame.init()
SPRITE_COLOUR_CHANGE_EVENT = pygame.USEREVENT +1
BACKGROUND_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 2
class sprite(pygame.sprite.Sprite):
    def __init__(self,colour,width,hight):
        super().__init__()
        self.image = pygame.Surface([width,hight])
        self.image.fill(colour)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]),random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        hit = False 
        if self.rect.left == 0 or self.rect.right == 500:
            hit = True
            self.velocity[0] = -self.velocity[0]
        if self.rect.top == 0 or self.rect.bottom == 400:
            hit = True
            self.velocity[1] = -self.velocity[1]  
        if hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOUR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOUR_CHANGE_EVENT))
    def change_color(self):
        self.image.fill(random.choice([pygame.Color("blue"),pygame.Color("yellow"),pygame.Color("green"),pygame.Color("red"),pygame.Color("orange")]))
def change_background_color():
    global bg_color
    bg_color = random.choice([pygame.Color("lightblue"),pygame.Color("darkblue"),pygame.Color("lightgreen")])
all_sprites_list = pygame.sprite.Group()

# Instantiate the sprite

sp1 = sprite(pygame.Color("WHITE"), 20, 30)

# Randomly position the sprite

sp1.rect.x = random.randint(0, 480)

sp1.rect.y = random.randint(0, 370)

# Add the sprite to the group

all_sprites_list.add(sp1)

# Create the game window

screen = pygame.display.set_mode((500, 400))

# Set the window title

pygame.display.set_caption("Colorful Bounce")

# Set the initial background color

bg_color = pygame.Color("Blue")

# Apply the background color

screen.fill(bg_color)

# Game loop control flag

exit = False

# Create a clock object to control frame rate

clock = pygame.time.Clock()

# Main game loop

while not exit:

# Event handling loop

 for event in pygame.event.get():

# If the window's close button is clicked, exit the game

  if event.type == pygame.QUIT:

   exit = True

# If the sprite color change event is triggered, change the sprite's color
  elif event.type == SPRITE_COLOUR_CHANGE_EVENT:

   sp1.change_color()

# If the background color change event is triggered, change the background color

  elif event.type == BACKGROUND_COLOUR_CHANGE_EVENT:

   change_background_color()

# Update all sprites

 all_sprites_list.update()

# Fill the screen with the current background color

 screen.fill(bg_color)

# Draw all sprites to the screen

 all_sprites_list.draw(screen)

# Refresh the display

 pygame.display.flip()

# Limit the frame rate to 240 fps

 clock.tick(240)

# Uninitialize all pygame modules and close the window

pygame.quit()
            


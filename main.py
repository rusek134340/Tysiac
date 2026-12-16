import pygame

def main():
    pygame.init()
    screen = pygame.display.set_mode((1024, 768))   # window size in pixels
    pygame.display.set_caption("Tysiąc")
    clock = pygame.time.Clock()

    running = True
    while running:                                  # the game loop
        for event in pygame.event.get():            # check what the user did
            if event.type == pygame.QUIT:           # clicked the X button
                running = False
        screen.fill((20, 100, 50))                  # paint the window green
        pygame.display.flip()                       # show what we drew
        clock.tick(60)                              # at most 60 frames per second

    pygame.quit()

if __name__ == "__main__":
    main()
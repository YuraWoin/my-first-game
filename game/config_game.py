import pygame
def walk():
    walk_left = [
        pygame.image.load(r'sprites/left/1.png'),
        pygame.image.load(r'sprites/left/2.png'),
        pygame.image.load(r'sprites/left/3.png'),
        pygame.image.load(r'sprites/left/4.png'),
    ]
    walk_right = [
        pygame.image.load(r'sprites/right/1.png'),
        pygame.image.load(r'sprites/right/2.png'),
        pygame.image.load(r'sprites/right/3.png'),
        pygame.image.load(r'sprites/right/4.png'),
    ]
    return walk_left, walk_right



        
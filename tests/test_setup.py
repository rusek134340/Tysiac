import sys

def test_python_version():
    assert sys.version_info[:2] == (3, 14)

def test_pygame_imports():
    import pygame
    assert pygame.version.ver
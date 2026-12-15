#problem17
class BankAccount:
    def __init__(self, owner, balance=0):
        if not isinstance(owner, str) or owner.strip() == "":
            raise ValueError("Owner must be a non-empty string.")
        if not isinstance(balance, (int, float)):
            raise TypeError("Initial balance must be a number.")
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Deposit amount must be a number.")
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Withdrawal amount must be a number.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}'s account balance: ${self.balance:.2f}"

#problem21
import pygame

pygame.init()

WIDTH = 1024
HEIGHT = 1024
screen = pygame.display.set_mode((WIDTH, HEIGHT))

circles = []  # remember every circle that has been clicked


def draw_scene():
    screen.fill((0, 0, 0))
    for pos in circles:
        pygame.draw.circle(screen, (255, 0, 0), pos, 10)
    pygame.display.flip()


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            cent = pygame.mouse.get_pos()
            circles.append(cent)

    draw_scene()

pygame.quit()

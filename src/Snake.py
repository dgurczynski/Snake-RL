import pygame as pg
import numpy as np
import random
from collections import deque


LIGHT_GREEN = (143, 188, 143)
DARK_GREEN = (133, 178, 133)
SNAKE_BODY = (60, 80, 150)
SNAKE_HEAD = (40, 60, 120)
FOOD = (200, 40, 40)

class Snake:
    def __init__(self):
        pg.init()
        pg.font.init()
        self.screen = pg.display.set_mode((760, 760))
        self.clock = pg.time.Clock()
        self.font = pg.font.Font('PressStart2P-Regular.ttf', 20)
        pg.display.set_caption("SNAKE")

        self.is_over = False
        self.score = 0
        self.reward = 0

        self.speed = 40
        self.x_pos = 360
        self.y_pos = 120
        self.x_dir = 0
        self.y_dir = 1
        self.x_next_dir = 0
        self.y_next_dir = 1
        self.body = [(self.x_pos, self.y_pos), (360, 80), (360, 40)]

        self.x_food = 0
        self.y_food = 0

        self.spawn_food()

    def step(self):
        self.x_dir = self.x_next_dir
        self.y_dir = self.y_next_dir

        self.x_pos += self.speed * self.x_dir
        self.y_pos += self.speed * self.y_dir
        self.body.insert(0, (self.x_pos, self.y_pos))
        self.food_manager()
        self.check_collision()

    def bfs(self, x, y):
        if x < 40 or x >= 720 or y < 40 or y >= 720 or (x, y) in self.body:
            return 0

        counter = 0
        queue = deque([(x, y)])
        visited = set()
        visited.add((x, y))

        while queue:
            curent_x, curent_y = queue.popleft()
            counter += 1

            neighbors = [
            (curent_x - 40, curent_y),
            (curent_x + 40, curent_y),
            (curent_x, curent_y - 40),
            (curent_x, curent_y + 40)
            ]

            for neighbor in neighbors:
                if 40 <= neighbor[0] < 720 and 40 <= neighbor[1] < 720:
                    if neighbor not in self.body:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)

        return counter

    def observe(self):
        d_r = d_l = d_u = d_d = 0
        f_r = f_l = f_u = f_d = 0
        m_r = m_l = m_u = m_d = 0

        s_l = self.bfs(self.x_pos - self.speed, self.y_pos) / 289.0
        s_r = self.bfs(self.x_pos + self.speed, self.y_pos) / 289.0
        s_u = self.bfs(self.x_pos, self.y_pos - self.speed) / 289.0
        s_d = self.bfs(self.x_pos, self.y_pos + self.speed) / 289.0

        if self.x_pos + 40 >= 720 or (self.x_pos + 40, self.y_pos) in self.body:
            d_r = 1
        if self.x_pos - 40 < 40 or (self.x_pos - 40, self.y_pos) in self.body:
            d_l = 1
        if self.y_pos - 40 < 40 or (self.x_pos, self.y_pos - 40) in self.body:
            d_u = 1
        if self.y_pos + 40 >= 720 or (self.x_pos, self.y_pos + 40) in self.body:
            d_d = 1

        if self.x_pos < self.x_food:
            f_r = 1
        if self.x_pos > self.x_food:
            f_l = 1
        if self.y_pos > self.y_food:
            f_u = 1
        if self.y_pos < self.y_food:
            f_d = 1

        if self.x_dir == 1:
            m_r = 1
        if self.x_dir == -1:
            m_l = 1
        if self.y_dir == 1:
            m_d = 1
        if self.y_dir == -1:
            m_u = 1

        reset_list = np.array([s_l, s_r, s_u, s_d, m_r, m_l, m_u, m_d, f_r, f_l, f_u, f_d, d_r, d_l, d_u, d_d])
        return reset_list

    def close(self):
        if self.screen is not None:
            pg.quit()
            self.screen = None

    def render(self):
        self.screen.fill(DARK_GREEN)

        self.screen.blit(self.font.render(f"SCORE: {str(self.score)}", True, (255, 215, 0)), (570, 13))


        for r in range(17):
            for c in range(17):
                pg.draw.rect(self.screen, (DARK_GREEN if (r + c) % 2 == 0 else LIGHT_GREEN),
                             pg.Rect(40 * c + 40, 40 * r + 40, 40, 40))

        for i, segment in enumerate(self.body):
            pg.draw.rect(self.screen, (SNAKE_HEAD if i == 0 else SNAKE_BODY), pg.Rect(segment[0], segment[1], 40, 40))

        pg.draw.rect(self.screen, LIGHT_GREEN, pg.Rect(37, 37, 686, 686), 3)
        pg.draw.rect(self.screen, FOOD, pg.Rect(self.x_food, self.y_food, 40, 40))

        if self.is_over:
            self.screen.blit(self.font.render("GAME OVER", True, (255, 0, 0)), (290, 350))

        pg.display.flip()

    def set_direction(self, event):
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_UP or event.key == pg.K_w:
                    if self.y_dir != 1:
                        self.x_next_dir = 0
                        self.y_next_dir = -1

                if event.key == pg.K_DOWN or event.key == pg.K_s:
                    if self.y_dir != -1:
                        self.x_next_dir = 0
                        self.y_next_dir = 1

                if event.key == pg.K_LEFT or event.key == pg.K_a:
                    if self.x_dir != 1:
                        self.x_next_dir = -1
                        self.y_next_dir = 0

                if event.key == pg.K_RIGHT or event.key == pg.K_d:
                    if self.x_dir != -1:
                        self.x_next_dir = 1
                        self.y_next_dir = 0

    def check_collision(self):
        if self.x_pos < 40 or self.x_pos >= 720 or self.y_pos < 40 or self.y_pos >= 720:
            self.is_over = True
            self.reward -= 1

        for i in range(1, len(self.body)):
            if self.body[i][0] == self.x_pos and self.body[i][1] == self.y_pos:
                self.is_over = True
                self.reward -= 1

    def spawn_food(self):
        while True:
            self.x_food = random.randrange(40, 720, 40)
            self.y_food = random.randrange(40, 720, 40)
            if (self.x_food, self.y_food) not in self.body:
                break

    def food_manager(self):
        if self.x_pos == self.x_food and self.y_pos == self.y_food:
            self.score += 1
            self.reward = 1
            self.spawn_food()
        else:
            self.body.pop()


def main():
    snake = Snake()
    running = True

    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            if not snake.is_over:
                snake.set_direction(event)

        if not snake.is_over:
            snake.step()

        snake.render()
        snake.clock.tick(8)

if __name__ == "__main__":
    main()

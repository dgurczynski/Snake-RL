import gymnasium as gym
from gymnasium import spaces
import numpy as np
from Snake import Snake

ACTION = {
    0: (0, - 1),
    1: (0, 1),
    2: (-1, 0),
    3: (1, 0)
}

class SnakeEnv(gym.Env):
    def __init__(self):
        super().__init__()
        self.action_space = spaces.Discrete(4)
        self.observation_space = spaces.Box(low=0, high=1, shape=(16,), dtype=np.float32)
        self.snake = Snake()
        self.is_truncated = False

    def reset(self, seed=None, options=None):
        super().reset(seed=seed, options=options)
        self.snake = Snake()
        self.snake.score = 0
        self.snake.reward = 0
        return self.snake.observe(), {}

    def step(self, action):
        self.snake.reward = 0
        x, y = ACTION[int(action)]

        if not (x == -self.snake.x_dir and y == -self.snake.y_dir):
            self.snake.x_next_dir = x
            self.snake.y_next_dir = y

        self.snake.step()
        return self.snake.observe(), self.snake.reward, self.snake.is_over, self.is_truncated, {}

    def render(self):
        self.snake.render()

    def close(self):
        self.snake.close()

import pygame as pg
from stable_baselines3 import PPO
from Snake_env import SnakeEnv

env = SnakeEnv()
model = PPO.load("models/last_model.zip", env=env)

obs, _ = env.reset()

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            env.close()
            exit()

    action, _ = model.predict(obs)
    obs, reward, terminated, truncated, _ = env.step(int(action))
    env.render()
    env.snake.clock.tick(10)
    if terminated or truncated:
        obs, _ = env.reset()
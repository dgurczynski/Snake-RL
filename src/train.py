import os
from stable_baselines3 import PPO
from Snake_env import SnakeEnv

os.makedirs('models', exist_ok=True)
os.makedirs('logs', exist_ok=True)

model_path = "models/last_model.zip"
env = SnakeEnv()
iters = 0

if os.path.exists(model_path):
    model = PPO.load(model_path, env=env)
else:
    model = PPO(
        policy="MlpPolicy",
        env=env,
        verbose=1,
        learning_rate=0.0003,
        n_steps=2048,
        batch_size=64,
        gamma=0.99,
        ent_coef = 0.01
    )

while True:
    iters += 1
    model.learn(total_timesteps=25000, reset_num_timesteps=False)
    model.save(model_path)
    model.save(f"models/algo_{25000 * iters}.zip")
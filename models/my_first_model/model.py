
import numpy as np
import pandas as pd
import mesa
class MoneyAgent(mesa.Agent):
	def __init__(self, model):
		super().__init__(model)
		self.wealth = 1
	def exchange(self):
			if self.wealth > 0:
				other_agent = self.random.choice(self.model.agents)
				if other_agent is not None:
					other_agent.wealth += 1
					self.wealth -= 1
class MoneyModel(mesa.Model):	 
	def __init__(self, n=10, seed=None):
		super().__init__(seed=seed)
		self.num_agents = n
		MoneyAgent.create_agents(model=self, n=n)
	def step(self):
		"""Advance the model by one step."""
		self.agents.shuffle_do("exchange")
model = MoneyModel(10)
for _ in range(10):
    model.step()
print([agent.wealth for agent in model.agents])
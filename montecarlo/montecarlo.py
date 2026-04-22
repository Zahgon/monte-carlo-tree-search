import random

class MonteCarlo:

	def __init__(self, root_node):
		self.root_node = root_node
		self.child_finder = None
		self.node_evaluator = lambda child, montecarlo: None

	def make_choice(self):
		pass

	def make_exploratory_choice(self):
		pass

	def simulate(self, expansion_count = 1):
		pass

	def expand(self, node):
		pass

	def random_rollout(self, node):
		pass

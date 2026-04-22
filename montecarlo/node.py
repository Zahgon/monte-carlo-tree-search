import random
from math import log, sqrt

class Node:

	def __init__(self, state):
		self.state = state
		self.win_value = 0
		self.policy_value = None
		self.visits = 0
		self.parent = None
		self.children = []
		self.expanded = False
		self.player_number = None
		self.discovery_factor = 0.35

	def update_win_value(self, value):
		pass

	def update_policy_value(self, value):
		pass

	def add_child(self, child):
		pass

	def add_children(self, children):
		pass

	def get_preferred_child(self, root_node):
		pass

	def get_score(self, root_node):
		pass

	def is_scorable(self):
		pass

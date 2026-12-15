from importlib.util import find_spec
assert find_spec('experiments.ax17_hrlr'), 'missing AX17 HRLR runner'
from experiments.ax17_hrlr import gates
z = dict(correct=0, discordant=61, both=0)
a = dict(correct=242, discordant=0, both=121)
assert all(gates(z,a).values())
assert not any(gates(z,dict(correct=241,discordant=1,both=120)).values())
print('gate boundaries passed')

import numpy as np, judge as J
def job(s, k, start): return J.test(*J.made_up(s, np.random.default_rng(100 + k)), seed=k, START=start)

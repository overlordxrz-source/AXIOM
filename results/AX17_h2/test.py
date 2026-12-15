from experiments.ax17_h2 import decide, best_threshold, np, generate
x = np.array([[0.,0.],[1.,1.],[-.1,-.2]])
assert decide(x,0).tolist()==[-1,0,-1]
assert decide(x,-.1).tolist()==[0,0,-1]
assert best_threshold([(-.1,1),(.1,1),(0,0)])==-.1
assert best_threshold([(-.1,1),(.1,1),(0,1)])==0
assert generate(1,[0]*8)['truth'].min()>=0
print('Toy controls passed')

import json,re
from label import *
p,q=lists(P,LP);n1,n2=lists(N,LN);x1,x2=lists(X,LX)
S={}
S['problem']=dict(question=f"""A signal processor has two memory banks. Each of the twelve data arrays A to L must be stored whole in one of the two banks; any number of arrays fits into a bank. Only certain pairs of arrays matter. Some pairs are read in the same step: if the two arrays lie in different banks, both reads happen at once and time is saved; if they lie in the same bank, nothing is saved. Other pairs are read through one shared address counter: if the two arrays lie in different banks, the counter must be reloaded and time is lost; if they lie in the same bank, nothing is lost.
Time saved if in different banks (microseconds): {p}.
Time lost if in different banks (microseconds): {q}.
What is the largest net saving (all savings minus all losses) that a placement can reach? Give one whole number.""",
solution="""Start from all savings, 88, and subtract what goes wrong: a saving missed or a loss paid. Walk round a closed chain of pairs: you change bank an even number of times. So a chain with an odd number of saving pairs cannot be all right; at least one of its pairs goes wrong.
The small chains: C-K-B-D has 2 saving pairs, D-G-E-F has 2: no trouble. B-D-F-I has 3, A-G-E-J has 1, C-L-H-A-G-D has 5: trouble.
B-D-F-I: its cheapest pair is F-I, 3. The other two chains share A-G, 8; without it they need two separate pairs, at least C-D 6 and E-J 4, together 10. So at least 3 + 8 = 11 is wasted.
This is reached with B, C, D, H in one bank and the rest in the other: only F-I and A-G are missed. 88 - 11 = 77.""",answer="77")
nm=['a%d'%i for i in range(1,6)]+['b%d'%i for i in range(1,6)]
far=', '.join('%s-%s %+d'%(nm[a],nm[b],-w) for (a,b),w in FAR.items())
S['far']=dict(question=f"""Ten magnetic spins stand in two rows of five: a1 to a5 in the upper row and b1 to b5 directly below them. Each spin points either up or down. Only certain neighbouring spins act on each other, and each such pair has a coupling J, measured in the same unit of energy. If the two spins of a pair point the same way, the pair adds -J to the energy; if they point opposite ways, it adds +J. A pair with a positive coupling is therefore content when its spins are parallel, and a pair with a negative coupling is content when they are opposite. There is no outside field, and pairs that are not listed do not act on each other.
Couplings: {far}.
What is the lowest total energy that the ten spins can have? Give one whole number, with its sign.""",
solution="""Turn one spin over and change the signs of all its couplings: every energy term stays the same. So single signs mean little. What this never changes is the product of the signs round a closed chain, because a turned spin alters two of its links. If the number of negative couplings round a chain is odd, not every link can be content; at least one is violated.
Negative signs in the four squares, left to right: 3, 4, 3, 1. The first, third and fourth are in trouble.
First square: cheapest link a1-a2, strength 3. Third and fourth share a4-b4, strength 12; without it they need two separate links, at least 10 + 10. So violated links have strength at least 3 + 12 = 15.
This is reached with a1, a2, a4, b3 up and the rest down. All strengths add to 127; each violated link costs twice its strength: -127 + 2 x 15 = -97.""",answer="-97")
S['near']=dict(question=f"""A sound chip has two memory banks, and nine data arrays A to I must be stored. Each array goes whole into one of the two banks; there is room for any number of arrays in each. Only certain pairs of arrays matter. Some pairs are fetched in the same step: if the two arrays lie in different banks, both fetches run at once and time is saved; if they lie in the same bank, nothing is saved. Other pairs are fetched through one shared address counter: if the two arrays lie in different banks, the counter must be reloaded and time is lost; if they lie in the same bank, nothing is lost.
Time saved if in different banks (microseconds): {n1}.
Time lost if in different banks (microseconds): {n2}.
What is the largest net saving (all savings minus all losses) that a placement can reach? Give one whole number.""",
solution="""All savings together are 61. Subtract what goes wrong: a saving missed or a loss paid. Round any closed chain of pairs the bank changes an even number of times, so a chain with an odd number of saving pairs has at least one pair that goes wrong.
Small chains: B-E-D-F has 2 saving pairs: no trouble. D-F-I has 1, A-C-G-H has 3, A-E-B-H has 3: trouble.
D-F-I: cheapest pair D-I, 3. The other two chains share A-H, 11; without it they need two separate pairs, at least C-G 6 and B-E 6, together 12. So at least 3 + 11 = 14 is wasted.
This is reached with C, E, H in one bank and A, B, D, F, G, I in the other: D-I is missed and the loss A-H is paid, all else is right. 61 - 14 = 47.""",answer="47")
S['false_relative']=dict(question=f"""A signal processor is still being designed, and its maker may give it as many memory banks as she likes, even one for each array. Each of the ten data arrays A to J must be stored whole in one bank; any number of arrays fits into a bank. Only certain pairs of arrays matter. Some pairs are read in the same step: if the two arrays lie in different banks, both reads happen at once and time is saved; if they lie in the same bank, nothing is saved. Other pairs are read through one shared address counter: if the two arrays lie in different banks, the counter must be reloaded and time is lost; if they lie in the same bank, nothing is lost.
Time saved if in different banks (microseconds): {x1}.
Time lost if in different banks (microseconds): {x2}.
What is the largest net saving (all savings minus all losses) that a placement can reach? Give one whole number.""",
solution="""With as many banks as we like, two arrays can always be put apart without forcing any third array. So only the loss pairs tie arrays together. Join them: A, B, C, D, J form one block (A-C, B-C, B-D, B-J); E, G, H form another (E-H, G-H); F and I stand alone. Give each block its own bank. No loss is paid, and every saving between different blocks is won.
Two saving pairs lie inside a block. C-D, 12: C and D hang together only through C-B-D; cutting B-D costs 7, less than 12, so give D its own bank. E-G, 6: they hang together through E-H-G; cutting costs at least 9, more than 6, so leave them and give up the 6.
The blocks can be judged separately. All savings are 76: 76 - 7 - 6 = 63, with five banks.""",answer="63")
wc=lambda t:len(t.split())
if __name__=='__main__':
    import os
    assert not os.path.exists('first.json')
    json.dump(S,open('first.json','w'),indent=1)
    json.dump(S,open('set.json','w'),indent=1)
    for k,v in S.items(): print(k,wc(v['question']),wc(v['solution']),len(re.findall(r'\w+',v['question'])),len(re.findall(r'\w+',v['solution'])))

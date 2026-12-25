import json,re
from write_first import p,q,n1,n2,x1,x2,far
def bank(intro,verb,a,b): return f"""{intro} Only certain pairs of arrays matter. Some pairs are {verb} in the same instruction: if the two arrays lie in different banks, this happens at once and cycles are saved; if they lie in the same bank, nothing is saved. Other pairs are {verb} through one shared address counter: if the two arrays lie in different banks, the counter must be reloaded and cycles are lost; if they lie in the same bank, nothing is lost.
Cycles saved if in different banks: {a}.
Cycles lost if in different banks: {b}.
What is the largest net saving (all savings minus all losses) that a placement can reach? Give one whole number."""
S={}
S['problem']=dict(question=bank("A signal processor has two memory banks. Each of the twelve data arrays A to L must be stored whole in one of the two banks; any number of arrays fits into a bank.","read",p,q),
solution="""Start from all savings, 88, and subtract what goes wrong: a saving missed or a loss paid. Walk round a closed chain of pairs: you change bank an even number of times. So in a chain with an odd number of saving pairs, at least one pair goes wrong.
Small chains: CKBD and DGEF have 2 saving pairs each: no trouble. BDFI has 3, AGEJ has 1, CLHAGD has 5: trouble.
BDFI: its cheapest pair is F-I, 3. The other two chains share A-G, 8; without it they need two separate pairs, at least C-D 6 and E-J 4, together 10. BDFI has no pair in common with them, so at least 3 + 8 = 11 is wasted.
This is reached with B, C, D, H in one bank and the rest in the other: only F-I and A-G are missed. 88 - 11 = 77.""",answer="77")
S['far']=dict(question=f"""Ten magnetic spins stand in two rows of five: a1 to a5 in the upper row and b1 to b5 directly below them. Each spin is either up or down. Only certain neighbouring spins act on each other, and each such pair has a coupling J, measured in the same unit of energy. If the two spins of a pair are alike, the pair adds -J to the energy; if they are opposite, it adds +J. A pair with a positive coupling is therefore content when its spins are alike, and a pair with a negative coupling is content when they are opposite. There is no outside field, and pairs that are not listed do not act on each other.
Couplings: {far}.
What is the lowest total energy that the ten spins can have? Give one whole number, with its sign.""",
solution="""Flip one spin and change the signs of all its couplings: every energy term stays the same. The product of signs round a closed chain stays too, since a flipped spin on it alters two of its links. If all links of a chain are content, flipping its down spins makes all signs positive. So a chain with an odd number of negative couplings has at least one violated link.
Negative couplings in the four squares, left to right: 3, 4, 3, 1.
First square: weakest link 3. Third and fourth share a4-b4, strength 12; without it they need two separate links, at least 10 + 10. The first shares no link with them, so at least 3 + 12 = 15 is violated.
Reached with a1, a2, a4, b3 up, the rest down. Strengths add to 127; a violated link costs double: -127 + 2 x 15 = -97.""",answer="-97")
S['near']=dict(question=bank("A sound chip has two memory banks, and nine data arrays A to I must be stored. Each array goes whole into one of the two banks; there is room for any number of arrays in each.","fetched",n1,n2),
solution="""All savings together are 61. Subtract what goes wrong: a saving missed or a loss paid. Round any closed chain of pairs the bank changes an even number of times, so in a chain with an odd number of saving pairs at least one pair goes wrong.
Small chains: BEDF has 2 saving pairs: no trouble. DFI has 1, ACGH has 3, AEBH has 3: trouble.
DFI: its cheapest pair is D-I, 3. The other two chains share A-H, 11; without it they need two separate pairs, at least C-G 6 and B-E 6, together 12. DFI has no pair in common with them, so at least 3 + 11 = 14 is wasted.
This is reached with C, E, H in one bank and the rest in the other: D-I is missed and the loss A-H is paid; all else is right. 61 - 14 = 47.""",answer="47")
S['false_relative']=dict(question=bank("A signal processor is still being designed and may get as many memory banks as wanted, even one per array. Each of the ten data arrays A to J must be stored whole in one bank; any number of arrays fits into a bank.","read",x1,x2),
solution="""With as many banks as we like, two arrays can be put apart without forcing any third array. So only the loss pairs tie arrays together. Join them: A, B, C, D, J form one block (A-C, B-C, B-D, B-J); E, G, H form another (E-H, G-H); F and I stand alone. Give each block its own bank. No loss is paid, and every saving between different blocks is won.
Two saving pairs lie inside a block. C-D, 12: these hang together only through B; cutting B-D costs 7, less than 12, so give D its own bank. E-G, 6: these hang together through H; cutting costs at least 9, more than 6, so leave them and give up the 6.
The blocks can be judged separately. All savings are 76: 76 - 7 - 6 = 63, with five banks.""",answer="63")
SRC={
'problem':("Setting: assigning data to two parallel memory banks, partition of the interference graph treated as Max Cut (Sipkova, TU Wien, https://www.complang.tuwien.ac.at/cd/papers/dualmem.pdf; Saghir, Chow, Lee 1996, https://doi.org/10.1145/248209.237193). Both seen ONLY as search-result excerpts, not read. Method: section 7 of https://ar5iv.labs.arxiv.org/html/cond-mat/9705010",
 "From the sources: the task type (put data into two banks so that pairs used together are apart; this is Max Cut) and the general method (an odd number of wrong pairs in each odd loop; pair up the odd loops as cheaply as possible). Mine: the loss pairs with the shared address counter, all twelve arrays, the network, all numbers, the wording and the short proof. No numerical example in the pages I opened; a search excerpt mentions a worked example in a 2017 paper (https://koreascience.kr/article/JAKO201732073077430.pdf), which I did not open."),
'far':("https://ar5iv.labs.arxiv.org/html/cond-mat/9705010 (lecture notes on optimisation in disordered systems, section 7) and https://ar5iv.labs.arxiv.org/html/1012.3699 (sign-flip argument in the two-dimensional spin glass); both read as machine summaries of the page",
 "From the sources: the task type (lowest energy of up/down spins with couplings of both signs on a flat net), violated links in odd squares, energy = minus the sum of all strengths plus twice the violated strength, and the flip of a spin together with its signs. Mine: the two rows of five, all couplings, the wording and the short proof."),
'near':("invented; setting and method as for the problem (https://www.complang.tuwien.ac.at/cd/papers/dualmem.pdf, excerpt only; https://ar5iv.labs.arxiv.org/html/cond-mat/9705010)",
 "From the sources: only task type and method, as for the problem. Mine: network, numbers, wording."),
'false_relative':("https://en.wikipedia.org/wiki/Correlation_clustering (read as a machine summary)",
 "From the source: grouping with pairs that want to be together or apart when the number of groups is free, and the method of dropping the 'apart' pairs and taking the connected pieces. Mine: moving it to memory banks, the two conflicts inside blocks and how they are settled, all numbers, wording."),
}
for k in S: S[k]['source'],S[k]['taken']=SRC[k]
json.dump(S,open('set.json','w'),indent=1)
for k,v in S.items(): print(k,[len(v[f].split()) for f in ('question','solution')],[len(re.findall(r'\w+',v[f])) for f in ('question','solution')])

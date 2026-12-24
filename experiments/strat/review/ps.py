import re
r=[l for l in open('price_out.txt') if l.startswith('200_4')]
x=[float(re.search(r'kind2 ([\d.]+)',l)[1]) for l in r]; print('kind2 products per look-up',min(x),max(x))
r=[l for l in open('price_out.txt') if l.startswith('30_200')]
print([round(int(re.search(r'both (\d+)',l)[1])/22000,2) for l in r])

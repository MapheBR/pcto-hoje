import sys
import re

t = open('pesquisa/fontes-primarias/edital-oficial-investigador.txt', encoding='utf-8').read()
parts = re.split(r'===== PAGINA (\d+) =====', t)
d = {}
for i in range(1, len(parts), 2):
    d[int(parts[i])] = parts[i + 1].strip()

arg = sys.argv[1]
if '-' in arg:
    a, b = map(int, arg.split('-'))
    rng = range(a, b + 1)
else:
    rng = [int(arg)]
for n in rng:
    print(f'\n######## PAGINA {n} ########')
    print(d.get(n, '[sem texto]'))

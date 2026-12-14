import sys
src, blk, dst = sys.argv[1:4]
t = open(src, encoding='utf8').read(); b = open(blk, encoding='utf8').read()
a = "if (!empty($isAdmin)) {\n"
assert t.count(a) == 1
t = t.replace(a, a + b + "\n", 1)
open(dst, 'w', encoding='utf8').write(t); print('ok')

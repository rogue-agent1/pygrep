#!/usr/bin/env python3
"""pygrep - Grep with Python regex. Zero deps."""
import sys,re
def main():
    if len(sys.argv)<2:print('Usage: pygrep.py <pattern> [files]');sys.exit(1)
    pat=re.compile(sys.argv[1]);files=sys.argv[2:];n=0
    sources=[(f,open(f)) for f in files] if files else [('stdin',sys.stdin)]
    for name,src in sources:
        for i,line in enumerate(src,1):
            if pat.search(line):
                prefix=f'{name}:{i}: ' if files else f'{i}: '
                print(f'{prefix}{line.rstrip()}');n+=1
    sys.stderr.write(f'{n} matches\n')
if __name__=='__main__':main()

# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/string-validators/problem?isFullScreen=true
# Problem     String Validators
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-11-28, 08:02 p.m.
# ──────────────────────────────────────────────────

if __name__ == '__main__':
    s = input()
    a,b,c,d,e=0,0,0,0,0
    
    for ch in s:
        if ch.isalnum():
            e = 1
        if ch.isalpha():
            a = 1
        if ch.isdigit():
            b = 1
        if ch.islower():
            c = 1
        if ch.isupper():
            d = 1
            
    print(bool(e))
    print(bool(a))
    print(bool(b))
    print(bool(c))
    print(bool(d))

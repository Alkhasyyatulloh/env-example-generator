import argparse, re, sys
KEY=re.compile(r"^(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=")
def make_example(text):
    out=[]; seen=set(); dupes=[]
    for line in text.splitlines():
        m=KEY.match(line.strip())
        if m:
            key=m.group(1)
            if key in seen: dupes.append(key)
            seen.add(key); out.append(f"{key}=")
        else: out.append(line)
    return "\n".join(out)+"\n",dupes
def main(argv=None):
    p=argparse.ArgumentParser(description="Make .env.example (values removed)")
    p.add_argument("input"); a=p.parse_args(argv)
    result,dupes=make_example(open(a.input,encoding="utf-8").read())
    sys.stdout.write(result)
    for d in dupes: print(f"warning: duplicate key {d}",file=sys.stderr)
    return 0
if __name__=="__main__": raise SystemExit(main())

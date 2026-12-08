import sys,importlib,shutil,os
mod,dest,titulo=sys.argv[1],sys.argv[2],sys.argv[3]
TX=importlib.import_module(mod); os.makedirs(dest,exist_ok=True)
with open(f"{dest}/roteiro.md","w") as f:
    f.write(f"# {titulo} — roteiro narrado\n")
    for p,c in TX.PARTES.items():
        f.write(f"\n## Parte {p}\n")
        for i,(n,t,_) in enumerate(c,1): f.write(f"{i}. {t}\n")
        shutil.copy(f"{TX.PASTA}{p}/{TX.ARQ}_Parte{p}.mp4",dest)

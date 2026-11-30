#!/usr/bin/env python3
import os, sys
RECIPE="""1 KG HIGH-PROTEIN DONUTS

DOUGH (1000 g high-protein flour, 66% hydration):
1000 g flour; 660 g milk (40 C); 12 g instant yeast (1.2%);
85 g sugar; 85 g butter softened; 2 eggs (~100 g); 19 g salt (1.9%); 1 tsp vanilla.

1. Whisk flour, sugar, yeast; add eggs, warm milk, vanilla; mix.
2. Knead 10 min smooth & elastic.
3. Add butter, knead 6 min glossy; salt last; knead 2 min.
4. Cover; proof 60-75 min at 24-26 C until doubled.
5. Punch down; roll 1.3 cm; cut 8 cm rounds, 2.5 cm hole.
6. Second proof 45-50 min at 24-26 C until puffy - never skip.
7. Oil 175-180 C; fry 60-90 s/side, deep golden, don't crowd.
8. Drain 2 min; toss cinnamon sugar OR dip vanilla glaze.

A Cinnamon sugar: 100 g sugar + 2 tsp cinnamon.
B Vanilla glaze: 150 g icing sugar + 2 tsp milk + 1/2 tsp vanilla.

TIPS: 1) Weigh all; no extra flour kneading (tough, greasy).
2) Oil 175-180 C - cold greasy, hot burnt/raw.
3) Proof until doubled/puffy - under-proved stays dense."""
def main():
    outdir=os.environ.get("MAKEFUN_LOCAL_OUTPUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"; os.makedirs(outdir,exist_ok=True)
    path=os.path.join(outdir,"entry.txt"); data=RECIPE.encode("utf-8"); n=len(data)
    if not (1<=n<=1000): sys.stderr.write("entry.txt %d bytes, must be 1-1000\n"%n); sys.exit(1)
    if data.strip()==b"": sys.stderr.write("entry.txt only whitespace\n"); sys.exit(1)
    tmp=path+".tmp.%d"%os.getpid()
    with open(tmp,"wb") as f: f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp,path); print("wrote %s (%d bytes)"%(path,n)); return 0
if __name__=="__main__": sys.exit(main())

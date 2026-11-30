#!/usr/bin/env python3
import os, sys
RECIPE="""DONUT RECIPE - 1 kg HIGH-PROTEIN FLOUR

DOUGH: 1 kg high-protein flour; 660 g milk at 40 C; 12 g instant yeast; 85 g sugar; 85 g butter; 2 eggs; 19 g salt; 1 tsp vanilla.

1. Whisk flour, sugar, yeast; add eggs, milk, vanilla; mix.
2. Knead 10 min - strong flour needs full gluten.
3. Add butter, knead 6 min glossy; salt last, knead 2 min.
4. Cover; proof 60-75 min at 24-26 C until doubled.
5. Punch down; roll 1.3 cm; cut 8 cm rounds, 2.5 cm centre hole.
6. Proof 45-50 min at 24-26 C until puffy - never skip both rests.
7. Oil 175-180 C; fry 60-90 s/side, deep golden, don't crowd.
8. Drain on rack 2 min; toss cinnamon sugar or dip vanilla glaze warm.

A cinnamon sugar: 100 g sugar + 2 tsp cinnamon.
B vanilla glaze: 150 g icing sugar + 2 tsp milk + 1/2 tsp vanilla.

TIPS: 1) Weigh all; no extra flour while kneading (greasy).
2) Hold oil 175-180 C - cold = greasy, too hot = burnt outside raw inside.
3) Proof 24-26 C until doubled/puffy - under-proved strong flour stays dense."""
def main():
    outdir=os.environ.get("MAKEFUN_LOCAL_OUTPUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"; os.makedirs(outdir,exist_ok=True)
    path=os.path.join(outdir,"entry.txt"); data=RECIPE.encode("utf-8"); n=len(data)
    if not (1<=n<=1000): sys.stderr.write("entry.txt %d bytes, must be 1-1000\n"%n); sys.exit(1)
    if data.strip()==b"": sys.stderr.write("entry.txt only whitespace\n"); sys.exit(1)
    tmp=path+".tmp.%d"%os.getpid()
    with open(tmp,"wb") as f: f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp,path); print("wrote %s (%d bytes)"%(path,n)); return 0
if __name__=="__main__": sys.exit(main())

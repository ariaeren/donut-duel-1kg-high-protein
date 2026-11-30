#!/usr/bin/env python3
import os, sys
RECIPE="""1 kg high-protein flour donuts: milk 660 g at 40 C, instant yeast 12 g, sugar 85 g, salt 19 g, 2 eggs (100 g), butter 85 g softened, vanilla 1 tsp.
Topping A: cinnamon sugar (100 g sugar + 2 tsp cinnamon). Topping B: vanilla glaze (150 g icing sugar + 2 tsp milk + 1/2 tsp vanilla).
Method: 1) Warm milk to 40 C; whisk flour, sugar, yeast; add eggs, milk, vanilla. 2) Knead 10 min smooth. 3) Add butter, knead 6 min glossy; salt, 2 min (late salt builds gluten fast). 4) First proof covered 60-75 min at 24-26 C until doubled. 5) Punch down; roll 1.3 cm; cut 8 cm rounds, 2.5 cm centre hole. 6) Second proof 45-50 min at 24-26 C until puffy. 7) Oil 175-180 C; fry 60-90 s/side deep golden; don't crowd pan. 8) Drain on a rack, cool 2 min; toss in A or dip B while warm so glaze sets.
Tips: 1) No extra flour while kneading - makes tough greasy donuts. 2) Hold oil at 175-180 C - too cold is greasy, too hot burns outside raw inside. 3) Never skip the second proof - dense under-risen donuts."""
def main():
    outdir=os.environ.get("MAKEFUN_LOCAL_OUTPUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"; os.makedirs(outdir,exist_ok=True)
    path=os.path.join(outdir,"entry.txt"); data=RECIPE.encode("utf-8"); n=len(data)
    if not (1<=n<=1000): sys.stderr.write("entry.txt %d bytes, must be 1-1000\n"%n); sys.exit(1)
    if data.strip()==b"": sys.stderr.write("entry.txt only whitespace\n"); sys.exit(1)
    tmp=path+".tmp.%d"%os.getpid()
    with open(tmp,"wb") as f: f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp,path); print("wrote %s (%d bytes)"%(path,n)); return 0
if __name__=="__main__": sys.exit(main())

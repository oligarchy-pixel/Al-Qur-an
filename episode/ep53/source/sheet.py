import sys,glob
from PIL import Image
d,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3])
fs=sorted(glob.glob(d+'/f_*.jpg'));W,H=640,360;rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(W*cols,H*rows))
for i,f in enumerate(fs): S.paste(Image.open(f).resize((W,H)),((i%cols)*W,(i//cols)*H))
S.save(out,quality=85);print(len(fs))

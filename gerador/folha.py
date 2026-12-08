import json,subprocess,sys
from PIL import Image
pasta,arq=sys.argv[1],sys.argv[2]
for p in (1,2,3,4):
    tl=json.load(open(f"{pasta}{p}/timeline.json")); ims=[]
    for i,s in enumerate(tl):
        t=s["ini"]+s["dur"]*(0.97 if i==len(tl)-1 else 0.72)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{pasta}{p}/{arq}_Parte{p}.mp4","-frames:v","1","-vf","scale=240:427",f"{pasta}{p}/f{i}.png"])
        ims.append(Image.open(f"{pasta}{p}/f{i}.png"))
    sh=Image.new("RGB",(250*len(ims)+10,447),(20,20,20))
    for i,im in enumerate(ims): sh.paste(im,(10+i*250,10))
    sh.save(f"folha_{pasta}{p}.png")

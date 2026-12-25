from PIL import Image
D="/home/claude/kb/ww3/cov/"
S=Image.new("RGB",(3*420+20,747)); [S.paste(Image.open(D+f"{n}_V.png").convert("RGB").resize((420,747)),(i*430,0)) for i,n in enumerate(("bird","plate","phone"))]; S.save(D+"sheetV.png")
S=Image.new("RGB",(3*640+20,360)); [S.paste(Image.open(D+f"{n}_W.png").convert("RGB").resize((640,360)),(i*650,0)) for i,n in enumerate(("bird","plate","phone"))]; S.save(D+"sheetW.png")

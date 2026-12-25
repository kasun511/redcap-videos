import re,sys,json
cfg={
"mites":([("two thousand","2,000"),("\u2026"," ")],{0:.10,1:.10,2:.32,3:.55,4:.10,5:.30,6:.18,7:.30,8:.35,9:.15,10:.30,11:.35,12:.18,13:.15,14:.30}),
"diamond":([("more than three billion","more than 3 billion"),("a hundred and fifty","150"),("forty five","45"),("Twenty two million","22 million"),("\u2026"," ")],{0:.18,1:.10,2:.22,3:.40,4:.16,5:.20,6:.38,7:.20,8:.22,9:.50,10:.32,11:.30}),
"kola":([("a hundred and eighty","180"),("a hundred degrees","100 degrees"),("twenty years","20 years"),("four hundred thousand","400,000"),("twelve","12"),("\u2026"," ")],{0:.18,1:.32,2:.28,3:.16,4:.22,5:.20,6:.22,7:.30,8:.28,9:.16,10:.28,11:.32,12:.32}),
}
for r,(rep,gap) in cfg.items():
    p=f"/home/claude/kb/{r}/assemble.py"; s=open(p).read()
    s=re.sub(r"^# No line in this script.*\n","",s,flags=re.M)
    s=re.sub(r"^REPL = .*$",lambda m:"REPL = "+repr(rep),s,flags=re.M)
    s=re.sub(r"\{0: 0\.10, 1: 0\.45.*?\}\.get\(i, 0\)",lambda m:repr(gap)+".get(i, 0)",s)
    s=s.replace("BLOCK_END = set(range(15))","BLOCK_END = set(range(20))"); open(p,"w").write(s)

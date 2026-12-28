import json; from script import LINES
t=.02; W=[]
for i,l in enumerate(LINES):
    for x in l.split():
        W.append(dict(w=x,t=round(t,3),line=i)); n=len(x.strip('.,?!')); t+=.115+.042*n+(.30 if x[-1] in '.?!' else .12 if x[-1]==',' else 0)
    t+=.22
json.dump(dict(words=W,dur=round(t+1.0,2),est=True),open('timeline.json','w')); print(len(W),t)

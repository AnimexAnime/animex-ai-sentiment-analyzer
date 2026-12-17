"""ANiMExANiME Universe TECH - AI Sentiment Analyzer. Free, private, offline. TSGG community."""
import re, sys
POS={"love":2,"great":2,"good":1,"happy":2,"amazing":3,"fun":1,"win":2,"best":3,"like":1,"awesome":3}
NEG={"hate":-2,"bad":-1,"sad":-2,"terrible":-3,"boring":-1,"lose":-2,"worst":-3,"angry":-2,"awful":-3,"slow":-1}
NEGATORS={"not","no","never","isnt","dont","cant"}
INTENS={"very":1.5,"really":1.5,"so":1.3,"extremely":2.0}
def analyze(text):
    words=re.findall(r"[a-z']+", text.lower().replace("'", ""))
    score=0.0; hits=[]
    for i,w in enumerate(words):
        v=POS.get(w, NEG.get(w, 0))
        if not v: continue
        if i and words[i-1] in INTENS: v*=INTENS[words[i-1]]
        if any(x in NEGATORS for x in words[max(0,i-2):i]): v*=-1
        score+=v; hits.append((w, round(v,2)))
    label="positive" if score>0.5 else "negative" if score<-0.5 else "neutral"
    return {"label":label,"score":round(score,2),"signals":hits}
if __name__=="__main__":
    text=" ".join(sys.argv[1:]) or input("Text: ")
    print(analyze(text))

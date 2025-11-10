import pickle
import json

with open('3.pay.tcl', mode='br') as fi2:
  l_pays = pickle.load(fi2)
#print(len(l_pays))
print("loaded l_pay")

def hs4 (a):
  return a[0]+a[1]+a[2]+a[3]

Path="sa2405.txt"
with open(Path) as f:
  s = f.read()
lg=s.split("\n")
f.close()

#print(len(lg))
lg=list(set(lg))
print(f"loaded {Path}")
print(f"len(lg):{len(lg)}")

ii=0
a="GBDJKPZNYZSM2I6KB6UNFLOIITPMGD56Q3ZEIZOSG4YWHSTXAH6S6YE4"
for lp in l_pays:
  for key in lp:
    for a in lg:
      if key == a:
        print(ii, key)
        #print(lp[key])
        #print(type(lp[key]))
        for dd in lp[key]:
          #tmp = json.dumps(dd, indent=2, ensure_ascii=False)
          #print(tmp)
          if a == dd["from"]:
            #print(dd["amount"],dd["from"],dd["to"])
            amo=float(dd["amount"])
            afr=dd["from"]
            ato=dd["to"]
            print(f"amount:{amo:10.1f} from {hs4(afr)} to {ato}")
  ii+=1


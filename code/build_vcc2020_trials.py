"""Build VCC2020 trial tables (similarity + quality) from the official listening-test JSON files."""
import json,os,pandas as pd,re
B=os.path.join(os.path.dirname(__file__),"..")
D=os.path.join(B,"data","vcc2020","info","VCC2020-listeningtest-info","VCC202-listeningtest-scores")
rows=[]
for lang,f,qm,sm in [("en","VCC2020-scores-EnglishListeners.json","3aW7q2AMO5V2","WKL5qMLbOM9g"),("ja","VCC2020-scores-JapaneseListeners.json","rve6o1b6Odw2","Ew6LBKN3q5J1")]:
    j=json.load(open(os.path.join(D,f),encoding="utf-8"))
    for s in j["result"]["scores"]:
        if s["listener"]["state"]!="Valid": continue
        q=s["question"]["experimental_manifest_id"]
        a=s["samples"]["sample_a"]; b=s["samples"].get("sample_b") or {}
        rows.append({"lang":lang,"listener":lang+"_"+s["listener"]["listener_id"],"q":"sim" if q==sm else ("mos" if q==qm else "other"),
                     "score":s["score_value"],"a":a["name"],"a_sys":a["system"]["abbreviation"],"b":b.get("name",""),"b_sys":(b.get("system") or {}).get("abbreviation","")})
df=pd.DataFrame(rows)
def parse(n):
    m=re.match(r"(team\d+)_(intra|cross)-([A-Z0-9]+)_([A-Z0-9]+)_(E\d+)",n)
    return m.groups() if m else (None,)*5
p=df.a.apply(parse); df["team"],df["task"],df["target"],df["source"],df["utt"]=zip(*p)
df.loc[df.a.str.startswith("ref-"),"team"]="ref"
os.makedirs(os.path.join(B,"features"),exist_ok=True)
df.to_csv(os.path.join(B,"features","vcc2020_trials.csv"),index=False)
print(df.groupby(["lang","q"]).size())
s=df[df.q=="sim"]
print(s.team.value_counts().head(8))
for t in ["team34","ref"]:
    x=s[s.team==t]; print(t,len(x),x.score.value_counts().sort_index().to_dict())
x=s[s.a.str.startswith("ref")]; print("a=ref",len(x),x.score.value_counts().sort_index().to_dict())
print("listeners",s.groupby("lang").listener.nunique().to_dict())
print(s.head(3).to_string())

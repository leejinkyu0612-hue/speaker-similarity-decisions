import urllib.request,os,sys,time
base="https://datashare.ed.ac.uk/bitstreams/%s/download"
F={"README.txt":"180e6c7f-304c-4b0e-9435-04af5240a7ce","vcc2018_evaluation_results.zip":"af4d70dc-bc2a-4212-8162-49055beffc86","vcc2018_evaluation_listening_test_raw_results.txt":"28bbed68-ddb3-4339-b28d-fc9ed6ec1522","vcc2018_evaluation_listeners_information.txt":"eed8eefd-678a-41b8-a750-3349188f6577","vcc2018_database_evaluation_transcriptions.tar.gz":"63ab84b8-59f0-4a0f-b937-8e6a3fe343f4","vcc2018_submitted_systems_system_descriptions.zip":"7e5243b0-dfa1-44d4-a75a-c23af279d169","End-user_Licence.txt":"d686ca31-1960-47c3-a85d-6f166e42d3f7","vcc2018_database_reference.zip":"cdd78f50-fe0a-4708-b576-4b361948c885","vcc2018_database_evaluation.zip":"2e5ddbcf-a91f-462a-992b-3f1dc5e70256","vcc2018_database_training.zip":"7289a752-1a69-44f2-9452-8df776f7cda4","vcc2018_submitted_systems_converted_speech.tar.gz":"0096c045-bde7-468d-bc7f-b3247d13492e"}
out=sys.argv[1]
for n,u in F.items():
    p=os.path.join(out,n)
    if os.path.exists(p) and os.path.getsize(p)>0: continue
    t=time.time()
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(base%u,headers={"User-Agent":"Mozilla/5.0"}),timeout=120) as r, open(p+".part","wb") as f:
                while True:
                    b=r.read(1<<20)
                    if not b: break
                    f.write(b)
            os.replace(p+".part",p); break
        except Exception as e:
            print("retry",n,e,flush=True); time.sleep(5)
    print(n,os.path.getsize(p) if os.path.exists(p) else -1,round(time.time()-t),"s",flush=True)
print("DONE",flush=True)

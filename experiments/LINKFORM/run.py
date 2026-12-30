import json
from solve import fit,verify,MODELS,features
from data import extract

def run(tag,labels,table):
    fits=[]
    n=len(labels)
    for name in MODELS:
        result=fit(n,table,name)
        assert verify(n,table,result)
        fits.append(result)
    return dict(source=tag,labels=labels,fits=fits,
                selected=next((x['model'] for x in fits if x['twice_error']<=20),'abstain'))

if __name__=='__main__':
    for source in extract():
        print(json.dumps(run(*source)),flush=True)

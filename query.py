import subprocess,json,os,pathlib
root=pathlib.Path.cwd(); home=root/'sandbox-home'
p=subprocess.Popen([str(root/'node_modules/.bin/knolo-mcp'),'--config',str(home/'.knolo/box/knolo-mcp.json')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env={**os.environ,'HOME':str(home)})
def call(i,m,params):
    p.stdin.write(json.dumps({"jsonrpc":"2.0","id":i,"method":m,"params":params})+'\n');p.stdin.flush()
    out=json.loads(p.stdout.readline());assert 'error' not in out,out;return out['result']
try:
    call(1,'initialize',{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"receiving-policy-demo","version":"1"}})
    p.stdin.write(json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"})+'\n');p.stdin.flush()
    for i,(qid,q,rule) in enumerate([('units','"verified units_per_case"','RU-1'),('damage','"quarantined damaged units"','RD-2'),('duplicates','"receipt identity"','RI-3')],2):
        result=call(i,'tools/call',{"name":"knolo_search","arguments":{"query":q,"limit":1}})['structuredContent']
        assert result['hits'][0]['match']=='all' and rule in result['hits'][0]['excerpt'],result
        print(qid,result['receipts'][0]['receiptId'])
        (root/'proof'/f'{qid}.search.json').write_text(json.dumps(result,indent=2))
finally:p.terminate();p.wait(timeout=5)

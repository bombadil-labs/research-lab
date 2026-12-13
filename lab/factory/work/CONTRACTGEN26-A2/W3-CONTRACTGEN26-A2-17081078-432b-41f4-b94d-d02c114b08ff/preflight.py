import sys,importlib.util,importlib.metadata,socket,datetime,time,json,platform
s=time.monotonic(); d={'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':sys.version,'platform':platform.platform(),'packages':{},'dns':{},'graph_attempts':0,'optimizer_calls':0}
for p in ('cotengra','kahypar','autoray','optuna'):
 try: version=importlib.metadata.version(p)
 except importlib.metadata.PackageNotFoundError: version=None
 d['packages'][p]={'module_available':importlib.util.find_spec(p) is not None,'distribution_version':version}
for h in ('pypi.org','files.pythonhosted.org'):
 try: socket.getaddrinfo(h,443);d['dns'][h]={'resolved':True}
 except OSError as e:d['dns'][h]={'resolved':False,'errno':e.errno,'message':str(e)}
d['elapsed_seconds']=time.monotonic()-s
print(json.dumps(d,indent=2))

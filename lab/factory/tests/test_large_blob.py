"""Regression tests for GitHub Contents' >1 MiB response and immutable blob fallback."""
import base64
import hashlib
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import Rejected
from runner import API,POOL,COORD

class MemoryAPI(API):
    def __init__(self,raw,inline=True):
        self.raw=raw
        self.sha=hashlib.sha1(('blob '+str(len(raw))).encode()+bytes([0])+raw).hexdigest()
        self.inline=inline
        self.requests=[]
        self.blob={'sha':self.sha,'size':len(raw),'encoding':'base64',
                   'content':base64.b64encode(raw).decode()}
        self.meta={'sha':self.sha,'size':len(raw),'type':'file',
                   'encoding':'base64' if inline else 'none',
                   'content':self.blob['content'] if inline else ''}
    def request(self,method,path,body=None):
        self.requests.append((method,path,body))
        if method=='GET' and path.startswith('git/ref/heads/'):
            return {'object':{'sha':'a'*40}}
        if method=='GET':
            return self.blob if path.startswith('git/blobs/') else self.meta
        return {'commit':{'sha':'a'*40}}

class LargeFileTests(unittest.TestCase):
    def test_inline_utf8(self):
        raw='arithmetic π'.encode()
        api=MemoryAPI(raw)
        self.assertEqual(api.read('main','test.txt'),(raw.decode(),api.sha))
        self.assertEqual(len(api.requests),1)
    def test_large_pool_reads_exact_blob(self):
        raw=b'{"payload":"'+b'x'*1_049_000+b'"}'
        api=MemoryAPI(raw,inline=False)
        obj,sha=api.json(COORD,POOL)
        self.assertEqual(len(obj['payload']),1_049_000)
        self.assertEqual(sha,api.sha)
        self.assertEqual(api.requests[-1][1],'git/blobs/'+sha)
    def test_reject_wrong_blob(self):
        api=MemoryAPI(b'hello',inline=False)
        api.blob['content']=base64.b64encode(b'world').decode()
        with self.assertRaises(Rejected):api.read(COORD,POOL)
    def test_reject_size_mismatch(self):
        api=MemoryAPI(b'hello',inline=False);api.blob['size']=1
        with self.assertRaises(Rejected):api.read(COORD,POOL)
    def test_reject_nonfile_or_oversized(self):
        api=MemoryAPI(b'hello',inline=False);api.meta['type']='symlink'
        with self.assertRaises(Rejected):api.read(COORD,POOL)
        api.meta['type']='file';api.meta['size']=2_000_000
        with self.assertRaises(Rejected):api.read('main','test.txt')
    def test_compact_only_pool(self):
        api=MemoryAPI(b'{}')
        data={'z':[1,2],'a':{'n':3}}
        api.put(COORD,POOL,data,api.sha)
        b=base64.b64decode(api.requests[-1][2]['content'])
        self.assertEqual(b,b'{"a":{"n":3},"z":[1,2]}\n')

if __name__=='__main__':unittest.main()

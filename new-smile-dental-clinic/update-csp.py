import io,re,hashlib,base64,json,sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; vj = sys.argv[2] if len(sys.argv) > 2 else "vercel.json"  # default: python update-csp.py
s=io.open(p,encoding='utf-8').read()
s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*/>\n','',s)
hs=[]
for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>',s,re.S):
    hs.append("'sha256-"+base64.b64encode(hashlib.sha256(m.group(1).encode('utf-8')).digest()).decode()+"'")
csp=("default-src 'self'; script-src 'self' "+' '.join(hs)+" https://unpkg.com https://cdn.jsdelivr.net; "
 "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://unpkg.com; font-src 'self' https://fonts.gstatic.com; "
 "img-src 'self' data: https://images.unsplash.com https://tile.openstreetmap.org https://unpkg.com; media-src 'self'; "
 "connect-src 'self' https://cdn.jsdelivr.net; object-src 'none'; base-uri 'self'; form-action 'self'")
s=s.replace('<meta charset="utf-8" />\n','<meta charset="utf-8" />\n<meta http-equiv="Content-Security-Policy" content="'+csp+'" />\n',1)
io.open(p,'w',encoding='utf-8',newline='').write(s)
v={"cleanUrls":True,"headers":[{"source":"/(.*)","headers":[
 {"key":"Content-Security-Policy","value":csp+"; frame-ancestors 'none'; upgrade-insecure-requests"},
 {"key":"X-Content-Type-Options","value":"nosniff"},{"key":"X-Frame-Options","value":"DENY"},
 {"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},
 {"key":"Permissions-Policy","value":"camera=(), microphone=(), geolocation=(), payment=()"},
 {"key":"Strict-Transport-Security","value":"max-age=31536000; includeSubDomains"}]},
 {"source":"/images/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=604800"}]}]}
io.open(vj,'w',encoding='utf-8').write(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
print(len(hs),'inline scripts hashed')

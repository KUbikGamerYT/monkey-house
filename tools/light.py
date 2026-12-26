import re
def light_css(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    out=[]
    cmap=[(r'rgba\(255,255,255,(\.?\d*\.?\d+)\)',lambda m:'rgba(0,0,0,%.3f)'%(float(m.group(1))*.75)),
          (r'#0e0d14','#f5f5f7'),(r'#1a1822','#ffffff'),(r'#16151d|#17161e|#14131a','#ffffff'),(r'#1b1924','#e8e8ed'),
          (r'#f4f1ea','#1d1d1f'),(r'#1b1500','#ffffff'),(r'#ffd76e','#3a95ff'),(r'#ffb43d','#0071e3'),(r'rgba\(255,190,60,\.7\)','rgba(0,113,227,.45)'),
          (r'rgba\(255,201,77,\.5\)','rgba(0,113,227,.35)')]
    pat='|'.join(p for p,_ in cmap)
    # walk top-level rules, entering @media but skipping @keyframes/@property
    def walk(t,wrapper=None):
        i=0
        while i<len(t):
            j=t.find('{',i)
            if j<0:break
            sel=t[i:j].strip()
            # find matching brace
            d=0;k=j
            while True:
                if t[k]=='{':d+=1
                elif t[k]=='}':
                    d-=1
                    if d==0:break
                k+=1
            body=t[j+1:k]
            if sel.startswith('@media') or sel.startswith('@supports'):
                walk(body,sel)
            elif sel.startswith('@'):
                pass
            elif sel==':root':
                pass
            else:
                decls=[x for x in body.split(';') if re.search(pat,x)]
                if decls:
                    nd=[]
                    for x in decls:
                        for p,r in cmap: x=re.sub(p,r,x)
                        x=x.strip()
                        if not x.endswith('!important'):x+='!important'
                        nd.append(x)
                    sels=','.join('html.lt '+s2.strip() if not s2.strip().startswith(('html','body')) else s2.strip().replace('html','html.lt',1) if s2.strip().startswith('html') else 'html.lt '+s2.strip() for s2 in sel.split(','))
                    r=sels+'{'+';'.join(nd)+'}'
                    out.append(wrapper+'{'+r+'}' if wrapper else r)
            i=k+1
    walk(css)
    return '\n'.join(out)

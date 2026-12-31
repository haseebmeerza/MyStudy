p='index.html'; h=open(p,encoding='utf-8',newline='').read()
if '<title>MyStudy</title>' not in h:
    assert h.count('<title>index.html</title>')==1
    h=h.replace('<title>index.html</title>','<title>MyStudy</title>\n  <meta property="og:title" content="MyStudy" />')
    h=h.replace('My class','MyStudy')
    open(p,'w',encoding='utf-8',newline='').write(h)

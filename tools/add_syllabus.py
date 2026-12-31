p='index.html'; h=open(p,encoding='utf-8',newline='').read()
img='IMG-20261231-WA0013.jpg'
if img not in h:
    old='<div id="syllabusList"></div>'
    assert h.count(old)==1
    new=('<a href="%s" target="_blank" rel="noopener" style="display:block; margin-bottom:10px;">'
         '<img src="%s" alt="Final Term syllabus poster" style="width:100%%; height:auto; border-radius:12px;" onerror="this.parentNode.style.display=\'none\'">'
         '</a>\n      ') % (img,img)
    open(p,'w',encoding='utf-8',newline='').write(h.replace(old,new+old))

import re
p='index.html'; h=open(p,encoding='utf-8',newline='').read()
if 'hm-protect' in h: raise SystemExit(0)
C='Haseeb Mirza +971507256801'
head='''
<!-- App designed by %s. (c) 2026 Haseeb Mirza. All rights reserved. Copying or reuse without permission is prohibited. -->
<meta name="author" content="%s">
<meta name="copyright" content="(c) 2026 Haseeb Mirza">''' % (C,C)
h,n=re.subn(r'<head[^>]*>',lambda m:m.group(0)+head,h,count=1); assert n==1
h,n=re.subn(r'\s*<div class="brand-sub"[^>]*>\s*Sheet ID: <code>[^<]*</code>\s*</div>','',h); assert n==1
h,n=re.subn(r'\s*<a [^>]*href="https://docs\.google\.com/spreadsheets/[^"]*/edit"[^>]*>[^<]*</a>','',h); assert n==1
i=h.index('id="appDevFooter"'); j=h.index('</div>',i)
h=h[:j]+'<br><strong>App designed by %s</strong>\n      ' % C+h[j:]
svg="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='200'%3E%3Ctext x='10' y='120' transform='rotate(-30 130 100)' font-family='sans-serif' font-size='13' fill='gray' fill-opacity='0.09'%3EHaseeb Mirza +971507256801%3C/text%3E%3C/svg%3E"
tail='''<style id="hm-protect">
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:2147483647;background-image:url("%s");}
body{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
input,textarea,[contenteditable]{-webkit-user-select:text;user-select:text}
</style>
<script>
(function(){
  var free=function(t){return t&&t.closest&&t.closest("input,textarea,[contenteditable]")};
  ["contextmenu","copy","cut","dragstart"].forEach(function(n){document.addEventListener(n,function(e){if(!free(e.target))e.preventDefault()})});
  document.addEventListener("keydown",function(e){
    var k=(e.key||"").toLowerCase();
    if(k==="f12"||((e.ctrlKey||e.metaKey)&&(k==="u"||k==="s"||(e.shiftKey&&"ijc".indexOf(k)>-1))))e.preventDefault();
  });
  console.log("App designed by %s. All rights reserved.");
})();
</script>
''' % (svg,C)
k=h.rindex('</body>'); h=h[:k]+tail+h[k:]
open(p,'w',encoding='utf-8',newline='').write(h)
# rerun

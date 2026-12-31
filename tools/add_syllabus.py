import json
p='index.html'; h=open(p,encoding='utf-8',newline='').read()
if 'id="syllabusView"' in h: raise SystemExit(0)
def S(subject, rows): return {"s":subject,"i":[r if isinstance(r,list) else [r,""] for r in rows]}
D=[
S("English",[["Unit 7: The Ambassador's Disguise","^Unit 7:"],["Unit 8: The Story of Doctor Dolittle","^Unit 8:"],"Unit 9: Haircut","Poem: My Doves","Unit 10: The Wise Villagers","Unit 11: Against All Odds","Unit 12: The Thousand-Rupee Note","Unit 13: The 'Weeping Princess' (I)","Unit 14: The 'Weeping Princess' (II)","Worksheet pages: 6-7, 16, 17, 26, 33, 34, 35, 41, 43, 48, 50, 52, 53, 57, 58, 62, 73, 74, 79-82, 84, 85"]),
S("Urdu",["سبق 12: میں کیا بنوں گا","سبق 14: جب ہر چیز سونے کی سیر","سبق 16: حضرت سیدہ فاطمہ رضی اللہ تعالیٰ عنہا","سبق 17: گرمی","سبق 18: باتیں دانائی کی","سبق 19: رائے کا احترام","سبق 21: یہ بات سمجھنے آئی نہیں","سبق 23: تاریخی عمارتیں","ورک شیٹ: متشابہ الفاظ، گروہی الفاظ، استعارہ، سابقے لاحقے، قوسین/واوین، ختمہ و سکتہ، کلمہ و مہمل، حروفِ جار، فعل، امر و نہی، فعل فاعل، مفعول، محاورات، تفہیمِ عبارت، مرکب جملے","مضمون: میرا وطن، میرا گاؤں","کہانی: بندر اور سوداگر کی کہانی، تصویری کہانی نمبر 2"]),
S("Mathematics",[["Unit 5: Measurements","Measurements"],"Unit 6: Perimeter and Area",["Unit 7: Geometry","Geometry"],["Unit 8: Data Handling","Information Handling"]]),
S("Science",[["Chapter 5: Forms of Energy and Energy Transfer","^Unit 5:"],["Chapter 7: The Earth and its Resources","^Unit 7:"],["Chapter 8: Earth's Weather and Climate","^Unit 8:"],["Chapter 9: Earth in the Solar System","^Unit 9:"],["Chapter 10: Technology in Everyday Life","^Unit 10:"]]),
S("Social Studies",[["Chapter 2: Economics and the Choices We Make","Economics"],["Chapter 3: State and Government","State and Government"],["Chapter 5: Geography","Geography"]]),
S("Islamiyat",[["1. آسمانی کتابوں پر ایمان","— (آسمانی|چار|صحیفے)"],["2. تلاوتِ قرآن مجید","— (تلاوت|آداب|قرآن)"],"3. شعبِ ابی طالب","4. وقت کی پابندی","5. حقوق العباد","6. حضرت عمر فاروق"]),
S("Nazra Quran",["1. پارہ 10: رکوع 17 تک","2. پارہ 11: رکوع 16 تک","3. پارہ 12: رکوع 3 تک","4. پارہ 12: رکوع 16 تک","5. پارہ 10 تا 12: دہرائی"])]
JS='''    const SYLLABUS = %s;
    function renderSyllabus() {
      const box = $("syllabusList");
      box.innerHTML = "";
      SYLLABUS.forEach(g => {
        const card = document.createElement("div");
        card.className = "card";
        card.style.cssText = "margin-bottom:10px; padding:12px; gap:6px;";
        const head = document.createElement("strong");
        head.textContent = g.s;
        card.appendChild(head);
        g.i.forEach(([label, pattern]) => {
          const re = pattern ? new RegExp(pattern) : null;
          const qs = re ? allMcqs.filter(m => m.subject === g.s && re.test(m.chapter)) : [];
          const row = document.createElement(qs.length ? "button" : "div");
          row.dir = "auto";
          row.textContent = qs.length ? `${label} \u25B6 ${qs.length} MCQs` : label;
          row.style.cssText = "text-align:start; padding:8px 10px; border-radius:10px; border:1px solid rgba(128,128,128,0.3); font:inherit; color:var(--text); background:transparent;";
          if (qs.length) {
            row.type = "button";
            row.style.cursor = "pointer";
            row.style.background = "rgba(16,185,129,0.15)";
            row.addEventListener("click", () => {
              activeSubject = g.s;
              renderChapters();
              startQuiz(label, qs, true, false);
            });
          }
          card.appendChild(row);
        });
        box.appendChild(card);
      });
    }
    $("btnHomeSyllabus").addEventListener("click", () => { renderSyllabus(); showView("syllabusView"); });

''' % json.dumps(D,ensure_ascii=False)
def rep(old,new):
    global h
    assert h.count(old)==1,(old,h.count(old))
    h=h.replace(old,new)
rep('<div class="home-grid">','''<button class="feature-btn-card hc-rose" id="btnHomeSyllabus" type="button" style="width:100%; margin-bottom:10px;">
        <div style="flex:1; min-width:0;"><div class="feature-title">&#128221; Final Term Syllabus</div><div class="feature-desc">7CS School &bull; Grade 4</div></div>
      </button>
      <div class="home-grid">''')
rep('<!-- 2. SUBJECTS VIEW (Inside MCQ) -->','''<section id="syllabusView" class="hidden" style="max-width:760px; margin:0 auto;">
      <div class="section-bar"><div><h2 class="section-title">Final Term Syllabus</h2><div class="brand-sub">Tap a green topic to practise. Others have no MCQs yet.</div></div></div>
      <div id="syllabusList"></div>
    </section>

    <!-- 2. SUBJECTS VIEW (Inside MCQ) -->''')
rep('"homeView", "subjectsView",','"homeView", "syllabusView", "subjectsView",')
rep('    function renderSubjects() {',JS+'    function renderSubjects() {')
rep('<span id="homeAppVersionVal">v2.5</span>','<span id="homeAppVersionVal">v2.6</span>')
open(p,'w',encoding='utf-8',newline='').write(h)

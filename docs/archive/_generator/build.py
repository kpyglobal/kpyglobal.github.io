# -*- coding: utf-8 -*-
# 產生網站的 HTML（中英兩版）。產生後的 .html 就是可以直接手改的檔案。
import os, re, shutil

OUT = "/home/claude/site3"
LANG = "en"
def t(en, zh):
    return zh if LANG == "zh" else en

# ---- 之後只要在這裡填網址，左側／聯絡區就會自動出現圖示 ----
EMAILS = ["Kristen.Yang@austin.utexas.edu"]
GITHUB = "https://github.com/kpyglobal"      # 例：https://github.com/你的帳號
LINKEDIN = "https://www.linkedin.com/in/kristen-p-yang"    # 例：https://www.linkedin.com/in/你的帳號
SCHOLAR = "https://scholar.google.com/citations?user=yU73QM8AAAAJ&hl=en"     # Google Scholar（如果有）
ORCID = "https://orcid.org/0000-0003-4123-9192"       # ORCID（如果有）

ICON = {
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "gh": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m8 7-5 5 5 5M16 7l5 5-5 5"/></svg>',
 "in": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>',
 "sch": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11.5V16c0 1.5 3 3 6 3s6-1.500 6-3v-4.500"/></svg>',
 "id": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M9 8v8M9 8h2.500a3.500 3.500 0 0 1 0 8H9"/></svg>',
}

def icons(with_mail=True):
    li = []
    if with_mail:
        for e in EMAILS:
            li.append(f'<li><a href="mailto:{e}">{ICON["mail"]}<span>{e}</span></a></li>')
    for url, ic, name in [(LINKEDIN, "in", "LinkedIn"), (GITHUB, "gh", "GitHub"), (SCHOLAR, "sch", "Google Scholar"), (ORCID, "id", "ORCID")]:
        if url:
            li.append(f'<li><a href="{url}">{ICON[ic]}<span>{name}</span></a></li>')
    return '<ul class="icons">' + "".join(li) + "</ul>"

def NAV():
    return [("index", t("Home", "首頁")), ("about", t("About", "關於")), ("research", t("Research", "研究")),
            ("teaching", t("Teaching", "教學")), ("publications", t("Publications", "著作與演講")), ("cv", t("CV", "履歷"))]

def page(key, title, desc, body):
    zh = LANG == "zh"
    pre = "../" if zh else ""
    other = (f"../{key}.html" if zh else f"zh/{key}.html")
    nav = "".join(f'<a href="{k}.html"{" class=on" if k == key else ""}>{l}</a>' for k, l in NAV())
    tagline = t("Nutrition and global health researcher", "營養與全球健康研究者")
    full_title = title if key == "index" else f"{title} | Kristen Pin-Chun Yang"
    return f'''<!DOCTYPE html>
<html lang="{"zh-Hant" if zh else "en"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f4f0e8">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@500;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<link rel="stylesheet" href="{pre}site.css">
</head>
<body>
<a class="skip" href="#main">{t("Skip to content", "跳到內容")}</a>

<!-- ============ Header and navigation (same on every page; edit all 6 when changing) ============ -->
<header class="site-header"><div class="header-in">
  <a class="brand" href="index.html"><b>Kristen Pin-Chun Yang</b><span>{tagline}</span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</div></header>

<!-- ============ This page's content ============ -->
<main id="main">
{body}
</main>

<footer class="site-footer"><div class="wrap">
  <span>© 2026 Kristen Pin-Chun Yang</span>
  <span>{t("Austin, Texas", "美國德州奧斯汀")} · kristenyang.com</span>
</div></footer>
<script src="{pre}site.js"></script>
{'<script src="map.js"></script>' if key=="research" else ""}
</body>
</html>
'''

def write(key, title, desc, body):
    d = os.path.join(OUT, "zh") if LANG == "zh" else OUT
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, f"{key}.html"), "w", encoding="utf-8").write(page(key, title, desc, body))

def contact_block():
    return f'''
    <section class="contact reveal wrap-in">
      <p class="kicker">{t("Contact", "聯絡")}</p>
      <h2>{t("Get in touch", "歡迎聯絡")}</h2>
      <p class="muted read">{t("I am glad to talk about research collaborations, teaching, and community nutrition projects.", "如果你想交流研究合作、教學或社區營養計畫，歡迎來信。")}</p>
      {icons()}
      <p class="muted" style="margin-top:16px">{t("The University of Texas at Austin · Austin, Texas", "德州大學奧斯汀分校 · 美國德州奧斯汀")}</p>
    </section>'''

# =====================================================================
# 共用資料
# =====================================================================
def bold_me(s):
    for pat in [r"Yang, K\. ?P\.", r"Yang, P\.", r"Pinchun Yang", r"Yang, K\.P\."]:
        s = re.sub(pat, lambda m: f"<b>{m.group(0)}</b>", s)
    return s

ARTICLES = [
 ("04", "Yang, K. P., Bray, T. M., Chaudhuri, A., Syam, S. B., &amp; Khanna, S. K.*", "Barriers to child nutrition in Bengaluru slums: Caregiver insights from the SCOPE strategy", "<i>Evaluation and Program Planning</i>, 111, e102612", "2025", "https://doi.org/10.1016/j.evalprogplan.2025.102612"),
 ("03", "Yang, K. P.*, Khanna, S. K., Chaudhuri, A., Syam, S. B., &amp; Bray, T. M.", "A community-based mixed-methods study: Fish by-catch protein supplementation as a sustainable solution for child malnutrition in Bengaluru, India", "<i>Nutrients</i>, 17(11), 1751", "2025", "https://doi.org/10.3390/nu17111751"),
 ("02", "Yang, K. P.*, Wong, C. P., Khanna, S. K., &amp; Bray, T. M.", "A locally-produced plant-based supplement Swathi Savi (SAVI) enrichment improves body growth, bone development, and immune functions in protein malnourished mice: Implications for strategies to combat child malnutrition", "<i>Ecology of Food and Nutrition</i>, 1–19", "2021", "https://doi.org/10.1080/03670244.2021.1977636"),
 ("01", "Yang, K. P., Wong, C. P., Khanna, S. K., &amp; Bray, T. M.*", "Supplementation of ocean-based Advanced Protein Powder (APP) for restoration of body growth, bone development, and immune functions in protein malnourished mice: Implications for preventing child malnutrition", "<i>Ecology of Food and Nutrition</i>, 1–23", "2020", "https://doi.org/10.1080/03670244.2020.1754811"),
]
THESES = [
 ("02", "Kristen Pinchun Yang", "Bridging Bench to Society: A multimethod framework for delivering sustainable protein enriched meals to malnourished children in marginalized communities in India", "Ph.D. dissertation, Oregon State University", "2024", "https://ir.library.oregonstate.edu/concern/graduate_thesis_or_dissertations/c247f2023"),
 ("01", "Pinchun Yang", "The effects of exercise intervention and dietary intake on the risk factors of osteoporotic fracture in menopause women", "Master&#8217;s thesis, Fu Jen Catholic University", "2016", "https://etds.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi/ccd=wtJZ8V/record?r1=1&amp;h1=2"),
]
def PREP_():
  return [
 ("06", "Yang, K. P.*", "A scoping review of secondary nutrition education in Texas: Scaling the UT Austin OnRamps dual enrollment model for food security and nutrition literacy", ""),
 ("05", "Yang, K. P.*, Chiang, V., Lu, I., Chien, H., Jyavizong, S., Ko, W., Bray, T. M.", "TAROS: A community-led AI framework for revitalizing Indigenous food sovereignty in Pacific Austronesian communities", t("Ready to submit to <i>Health Promotion Practice</i>", "已準備投稿 <i>Health Promotion Practice</i>")),
 ("04", "Yang, K. P.*, Kickner, I., Chiang, V., Lu, I., Ko, W., Bray, T. M.", "Indigenous youth at the crossroads: Mental health, cultural identity, and belonging among Tao adolescents in Taiwan and Pacific Islanders in the U.S.", ""),
 ("03", "Kickner, I., Yang, K. P.*, Chiang, V., Lu, I., Ko, W., Bray, T. M.", "Enhancing food security and nutritional health among Indigenous Austronesian communities: A systematic review of tribal food culture, culinary heritage, and nutrition initiatives for children and adolescent health", ""),
 ("02", "Yang, K. P.*, Khanna, S. K., Chaudhuri, A., Syam, S. B., &amp; Bray, T. M.", "A community-based assessment of child malnutrition and nutrient deficiencies in Bengaluru&#8217;s urban slums", ""),
 ("01", "Yang, K. P.*, Khanna, S. K., Chaudhuri, A., Syam, S. B., &amp; Bray, T. M.", "Addressing child malnutrition through community-based and locally-sourced plant supplementation strategies in Bangalore", ""),
]
# (編號, 作者, 題目, 會議, 地點, 年月, 類型, 連結)
def TALKS_():
  return [
 ("13", "Huang, H.-C.*, Kickner, I. S., Yang, K. P., Lu, M.-Y., Bray, T. M., Ko, W.-H., &amp; Chiang, M.-H.", "Cultural and contextual adaptation and preliminary evaluation of a sports nutrition literacy questionnaire for Indigenous high school athletes", "6th Asia Pacific Nutrigenomics &amp; Nutrigenetics Organization (APNNO) Biennial Conference", "Kuala Lumpur, Malaysia", t("December 2026", "2026 年 12 月"), "poster_acc", ""),
 ("12", "Huang, B.-Y., Yang, K. P., Bray, T. M., Ko, W.-H., Hsieh, W.-L., Li, S.-L., Chien, H.-M., &amp; Chiang, M.-H.", "Nutrient composition of traditional taro varieties from Lanyu Island: Preliminary evidence to inform culturally appropriate dietary assessment", "2026 International Conference on Dietary and Nutritional Standards", "New Taipei, Taiwan", t("November 21, 2026", "2026 年 11 月 21 日"), "poster", ""),
 ("11", "Kickner, I.*, Chiang, M.-H., Huang, H.-C., Wang, H.-L., Yang, K. P., Lu, M.-Y., Ko, W.-H., Bray, T. M.", "Beyond nutrients: Feasibility of a culturally responsive mixed-methods nutritional assessment for adolescents in rural Taiwan", "82nd Annual Conference and Meeting of the Oregon Public Health Association (OPHA)", "Salem, Oregon, USA", t("October 21–22, 2026", "2026 年 10 月 21–22 日"), "poster", ""),
 ("10", "Kickner, I.*, Chiang, V., Huang, H.-C., Wang, H.-L., Yang, K. P., Lu, M.-Y., Ko, W., Bray, T. M.", "Beyond nutrients: Redefining healthy eating through intergenerational knowledge in Atayal Indigenous food systems and cultural transmission in Taiwan", "American Society for Nutrition (ASN) 2026", "Washington, DC, USA", "2026", "poster", ""),
 ("09", "Yang, K. P.*, Ko, W., Chiang, M., Lu, M., Bray, T. M.", "The TAROS framework: AI-supported knowledge systems for Pacific Austronesian Island culinary heritage and hospitality education", "International Council on Hotel, Restaurant, and Institutional Education (ICHRIE)", "Las Vegas, Nevada, USA", "2026", "poster", ""),
 ("08", "Yang, K. P.*, Bray, T. M., Chaudhuri, A., Syam, S. B., &amp; Khanna, S. K.", "Bridging Bench to Society: A multimethod framework for delivering sustainable protein-enriched meals to malnourished children in marginalized communities in India", "International Congress of Nutrition, IUNS-ICN 2025", "Paris, France", "2025", "oral_sel", ""),
 ("07", "Yang, K. P.*, Bray, T. M., Chaudhuri, A., Syam, S. B., &amp; Khanna, S. K.", "Impact of amino acid-rich fish waste supplementation on cognitive function and eating behavior in children: A mixed-methods study in urban slums of Bengaluru, India", "American Society for Nutrition (ASN) 2025", "Orlando, Florida, USA", "2025", "poster", ""),
 ("06", "Yang, K. P.*, Khanna, S. K., &amp; Bray, T. M.", "Finding the appropriate solution of child protein malnutrition in Indian slums: An example in Bangalore, India", "American Public Health Association (APHA) 2022", "Boston, Massachusetts, USA", "2022", "oral", ""),
 ("05", "Yang, K. P.*, Khanna, S. K., &amp; Bray, T. M.", "From laboratory to the community: Finding sustainable protein to combat global child malnutrition", "American Public Health Association (APHA) 2021", t("Denver, Colorado, USA and virtual", "美國科羅拉多州丹佛與線上"), "2021", "oral", ""),
 ("04", "Pinchun Yang*, GuooShyng Wang Hsu, Chihhwa Chen, Feili Lo Yang, YiJie Kuo", "Higher plasma aluminum concentration exists in fracture patients with a lower bone mass density of the spine in Taiwan", "American Society of Nutrition 2018", "Boston, Massachusetts, USA", "2018", "poster", "https://doi.org/10.13140/RG.2.2.19265.89448"),
 ("03", "Pinchun Yang*, GuooShyng Wang Hsu, Chihhwa Chen, Feili Lo Yang, YiJie Kuo", "Plasma levels of bone health-related minerals (calcium, phosphorus, magnesium, and aluminum) in patients with fractures in Taiwan", "<i>Journal of Food and Nutrition</i> conference", "Zurich, Switzerland", "2017", "oral", "https://doi.org/10.4172/2155-9600-C1-047"),
 ("02", "Yang, P.*, Chen, C., Chiou, H.-Y., Li, Y.-L., &amp; Hsu, G.-S. W.", "The exercise intervention may influence the dietary intake and reduce the risk of osteoporosis and sarcopenia in menopausal women", "Experimental Biology and American Society of Nutrition; <i>The FASEB Journal</i>, 31: 967.9", "Chicago, Illinois, USA", "2017", "poster", "https://doi.org/10.1096/fasebj.31.1_supplement.967.9"),
 ("01", "Yang, P.*, Chen, C., Chiou, H.-Y., Li, Y.-L., &amp; Hsu, G.-S. W.", "Osteoporosis prevention program: Evaluation of nutritional intake, cognition and bone density for sub-metropolitan people in Taiwan", "Experimental Biology and American Society of Nutrition; <i>The FASEB Journal</i>, 30: 1154.7", "San Diego, California, USA", "2016", "poster", "https://doi.org/10.1096/fasebj.30.1_supplement.1154.7"),
]
TALKTYPE = lambda k: {"poster": t("Poster", "海報"), "poster_acc": t("Poster (accepted)", "海報（已獲接受）"),
                      "oral": t("Oral", "口頭報告"), "oral_sel": t("Selected oral", "獲選口頭報告")}[k]
TITV = "https://www.youtube.com/watch?v=r14y8H6Qb88&amp;t=3s"

# =====================================================================
# 首頁
# =====================================================================
def home():
    slides = [
      (t("High school nutrition education", "高中營養教育"),
       t("I design college-aligned nutrition instruction for Texas high school students. At UT Austin, I am adapting NTR 306: Fundamentals of Nutrition for the OnRamps dual-enrollment program, with about 2,000 students anticipated in 2027, using a Canvas-based curriculum built on evidence-based nutrition science, nutrition policy, and the Texas TEKS standards.",
         "我為德州高中生設計與大學接軌的營養課程。在 UT Austin，我正在把 NTR 306: Fundamentals of Nutrition 改編給 OnRamps 雙學籍計畫，預計 2027 年約有 2,000 名學生修讀；課程在 Canvas 上建構，結合實證營養科學、營養政策與德州 TEKS 課綱。"),
       [("teaching.html", t("Teaching", "教學")), ("research.html#usa", t("United States", "美國"))]),
      (t("Epidemiology and population health", "流行病學與族群健康"),
       t("My training is grounded in population-based nutrition research: survey design, dietary assessment (24-hour recalls, FFQs), anthropometrics and body composition, GIS mapping of health disparities, and quantitative analysis in R, Python, SAS, and SPSS. I have applied it to child malnutrition in Bengaluru, bone health and osteoporosis risk in Taiwan, and Indigenous adolescent nutrition, including a systematic review of 70 studies on Indigenous food systems and health equity.",
         "我的訓練建立在以族群為基礎的營養研究上：問卷設計、飲食評估（24 小時回憶、食物頻率問卷）、體位與身體組成測量、以 GIS 繪製健康不平等地圖，以及用 R、Python、SAS、SPSS 做量化分析。我把這些方法用在班加羅爾的兒童營養不良、台灣的骨骼健康與骨質疏鬆風險，以及原住民族青少年營養，也包括一項涵蓋 70 篇研究、探討原住民族飲食體系與健康平等的系統性文獻回顧。"),
       [("about.html", t("Methods", "方法")), ("research.html#taiwan", t("Taiwan", "台灣")), ("research.html#india", t("India", "印度"))]),
      (t("Community-based nutrition research", "以社區為本的營養研究"),
       t("Mixed-methods studies with families in Bengaluru&#8217;s urban slums: a protein supplementation study with 150 malnourished children, plus 15 focus groups with 75 caregivers.",
         "和班加羅爾都市貧民窟的家庭一起做混合方法研究：150 名營養不良兒童的蛋白質補充研究，以及和 75 位照顧者進行的 15 場焦點團體。"),
       [("research.html#india", t("India", "印度"))]),
      (t("From the bench to the community", "從實驗台到社區"),
       t("Mouse models of protein malnutrition used to test fish-derived and plant-based supplements for growth, bone, and immune function, before the same ideas were tried with children.",
         "先用蛋白質營養不良的小鼠模式，測試魚類來源與植物性補充品對生長、骨骼與免疫功能的影響，再把同樣的想法帶到兒童身上。"),
       [("research.html#india", t("India", "印度")), ("research.html#taiwan", t("Taiwan", "台灣"))]),
      (t("Indigenous food sovereignty", "原住民族食物主權"),
       t("Leading an international, interdisciplinary team with Oregon State University and Fu Jen Catholic University on food knowledge, cultural identity, and the nutrition and mental health of Atayal and Yami/Tao youth, with funding from Taiwan&#8217;s National Science and Technology Council and National Health Research Institutes.",
         "與奧勒岡州立大學和輔仁大學組成國際跨領域團隊，我帶領研究泰雅族與雅美（達悟）族青少年的飲食知識、文化認同，以及營養與心理健康，並獲得台灣國家科學及技術委員會與國家衛生研究院的補助。"),
       [("research.html#taiwan", t("Taiwan", "台灣")), ("research.html#pacific", t("Pacific", "太平洋"))]),
      (t("Nutrition policy and dietary guidelines", "營養政策與飲食指標"),
       t("Data harmonization and nutrient analysis for the 2017 revision of Taiwan&#8217;s National Food Guidelines, Dietary Reference Intakes, and Food Exchange Lists.",
         "參與 2017 年台灣國民飲食指標、膳食營養素參考攝取量與食物代換表的修訂，負責資料整合與營養成分分析。"),
       [("research.html#taiwan", t("Taiwan", "台灣"))]),
      (t("AI-supported knowledge systems", "結合 AI 的知識系統"),
       t("TAROS, a community-led framework that uses AI to document and revitalize the culinary heritage of Pacific Austronesian communities.",
         "TAROS 是一套由社區主導的架構，用 AI 協助記錄並復振太平洋南島民族的飲食文化。"),
       [("research.html#pacific", t("Pacific", "太平洋"))]),
    ]
    sl = "".join(f'''
        <div class="slide" role="group" aria-label="{i+1}">
          <h3>{h}</h3><p>{p}</p>
          <div class="tags">{"".join(f'<a class="tag" href="{u}">{n}</a>' for u, n in tags)}</div>
        </div>''' for i, (h, p, tags) in enumerate(slides))

    return f'''
<div class="wrap">
  <section class="hero">
    <div>
      <p class="kicker">{t("Nutrition science · Global health", "營養科學 · 全球健康")}</p>
      <h1>Kristen Pin-Chun Yang</h1>
      <ul class="roles">
        <li>Ph.D., CDM, CFPP</li>
        <li>{t("Course Builder for Nutrition, The University of Texas at Austin", "營養課程設計師，德州大學奧斯汀分校")}</li>
        <li>{t("Certified Dietitian, Taiwan", "台灣合格營養師")}</li>
      </ul>
      {icons()}
      <p class="places">
        <a href="research.html#india">Bengaluru</a><i>/</i><a href="research.html#taiwan">Taipei &amp; Lanyu</a><i>/</i><a href="research.html#usa">Corvallis</a><i>/</i><a href="research.html#usa">Austin</a>
      </p>
    </div>
    <div class="portrait-wrap"><img class="portrait" src="{"../" if LANG=="zh" else ""}images/profile.jpg" alt="{t("Portrait of Kristen Pin-Chun Yang", "楊品君的照片")}" width="520" height="650"></div>
  </section>

  <section class="read reveal" style="padding-top:28px">
    <p>{t("I study how nutrition science can reach the children and communities who need it most. My work runs from mouse models of malnutrition in the lab to a supplementation study with 150 children in Bengaluru, and from Taiwan&#8217;s national dietary guidelines to Indigenous food sovereignty projects. Today I build university-level nutrition courses for Texas high school students.",
          "我研究的是：營養科學要怎麼送到最需要的孩子和社區手上。我的工作從實驗室裡的營養不良小鼠模式，到班加羅爾 150 名兒童的補充研究，從台灣的國民飲食指標，到原住民族的食物主權計畫。現在，我為德州的高中生設計大學程度的營養課程。")}</p>
    <p><a class="arrow" href="about.html">{t("More about me", "更多關於我")}</a></p>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Expertise", "專長")}</p>
    <h2>{t("What I work on", "我在做什麼")}</h2>
    <div class="slider" data-slider tabindex="0" aria-roledescription="carousel" aria-label="{t("Areas of expertise", "專長領域")}">
      {sl}
      <div class="slider-bar">
        <span class="counter" aria-live="polite">01 / 07</span>
        <span class="arrows"><button data-prev aria-label="{t("Previous", "上一個")}">&#8592;</button><button data-next aria-label="{t("Next", "下一個")}">&#8594;</button></span>
      </div>
    </div>
  </section>

  <p class="read" style="padding-top:22px"><a class="arrow" href="research.html">{t("See all research", "看全部研究")}</a> &nbsp; <a class="arrow" href="publications.html">{t("Publications and talks", "著作與演講")}</a></p>
  {contact_block()}
</div>'''

# =====================================================================
# 關於
# =====================================================================
def about():
    edu = [
      ("2018–2024", t("<b>Ph.D. in Public Health</b>, concentration in Global Health", "<b>公共衛生博士</b>（全球健康組）"), "Oregon State University, Corvallis, Oregon, USA"),
      ("2014–2016", t("<b>M.S. in Nutrition</b>", "<b>營養學碩士</b>"), "Fu Jen Catholic University, New Taipei, Taiwan"),
      ("2004–2008", t("<b>B.S. in Nutrition</b>", "<b>營養學學士</b>"), "Chung Shan Medical University, Taichung, Taiwan"),
    ]
    edu_h = "".join(f'<li class="row"><span class="when">{w}</span><div>{a}<p class="where">{b}</p></div></li>' for w, a, b in edu)

    exp_main = [
      ("2026–" + t("present", "至今"), t("<b>Course Builder for Nutrition</b>", "<b>營養課程設計師</b>"), "The University of Texas at Austin"),
      ("2026–" + t("present", "至今"), t("<b>Part-time Dietetic Intern</b> (RDN pathway; expected completion before May 2027)", "<b>兼職營養師實習生</b>（美國 RDN 資格；預計 2027 年 5 月前完成）"), "Keith &amp; Associates Distance Dietetic Internship (KADDI), Oklahoma, USA"),
      ("2024–2025", t("<b>Postdoctoral Scholar</b>", "<b>博士後研究員</b>"), "Oregon State University, Corvallis, Oregon"),
      ("2018–2024", t("<b>Doctoral Student, Graduate Teaching Assistant, Instructor</b>", "<b>博士生、研究生助教、授課教師</b>"), "Oregon State University, Corvallis, Oregon"),
      ("2014–2018", t("<b>Graduate Teaching and Research Assistant</b>", "<b>研究生教學與研究助理</b>"), "Fu Jen Catholic University, New Taipei, Taiwan"),
    ]
    exp_more = [
      ("2016", t("<b>Research Intern</b>, WAVE ~ Ripples for Change (USDA)", "<b>研究實習生</b>，WAVE ~ Ripples for Change（美國農業部）"), "Oregon State University, Corvallis, Oregon"),
      ("2013–2016", t("<b>Research Assistant</b>, osteoporosis and musculoskeletal health", "<b>研究助理</b>，骨質疏鬆與肌肉骨骼健康"), "Taipei Medical University and Hospital, Taiwan"),
      ("2015", t("<b>Medical Group Intern</b>", "<b>醫藥部實習生</b>"), "Abbott, Taipei, Taiwan"),
      ("2008–2012", t("<b>Executive Secretary to the CEO, HR Specialist, and Tour Manager</b>", "<b>總經理秘書、人資專員、領隊</b>"), "Hung Shee Travel Agency, New Taipei City, Taiwan"),
      ("2007", t("<b>Dietetic Intern</b> (474 hours)", "<b>營養師實習</b>（474 小時）"), "Cheng Hsin General Hospital, Taipei, Taiwan"),
      ("2006–2007", t("<b>Research Assistant</b>, Central Taiwan Science Park exposure project", "<b>研究助理</b>，中部科學園區環境暴露研究計畫"), "Chung Shan Medical University, Taichung, Taiwan"),
    ]
    def rws(L): return "".join(f'<li class="row"><span class="when">{w}</span><div>{a}<p class="where">{b}</p></div></li>' for w, a, b in L)

    skills = [
      (t("Clinical and translational", "臨床與轉譯研究"), [t("Anthropometrics and body composition (BMI, DXA)", "體位與身體組成測量（BMI、DXA）"), t("24-hour recalls and FFQs", "24 小時飲食回憶與食物頻率問卷"), t("Wearables for activity and sleep", "穿戴裝置監測活動與睡眠"), t("Cognitive and behavioral assessment (Kaufman, KABC)", "認知與行為評估（Kaufman 兒童測驗）"), t("IRB protocols in Taiwan, India, and the U.S.", "台灣、印度、美國三地 IRB 申請"), t("Indigenous research and tribal agreement processes", "原住民族研究與部落同意程序")]),
      (t("Epidemiology and population health", "流行病學與族群健康"), [t("Population-based and community-based study design", "族群與社區為基礎的研究設計"), t("Dietary assessment: 24-hour recalls and FFQs", "飲食評估：24 小時回憶與食物頻率問卷"), t("Systematic review (Covidence)", "系統性文獻回顧（Covidence）"), t("School- and community-based programs", "學校與社區營養與運動計畫"), t("Focus groups, caregiver interviews, needs assessments", "焦點團體、照顧者訪談、需求評估"), t("Survey design in Qualtrics", "Qualtrics 問卷設計"), t("GIS mapping in ArcGIS Pro", "ArcGIS Pro 地理資訊分析"), t("Research with rural, tribal, and underserved populations", "偏鄉、部落與弱勢族群研究")]),
      (t("Laboratory and animal models", "實驗室與動物模式"), [t("Mouse malnutrition models", "小鼠營養不良模式"), t("Ovariectomy models (rat, guinea pig)", "卵巢切除模式（大鼠、天竺鼠）"), t("RT-PCR, Western blot, ELISA", "RT-PCR、西方墨點法、ELISA"), t("Stem cell culture, osteogenic differentiation", "幹細胞培養、成骨分化"), t("Bone histology (H&amp;E) and microscopy", "骨組織切片（H&amp;E）與顯微鏡")]),
      (t("Data and computation", "資料與運算"), [t("R, Python, SAS, SPSS", "R、Python、SAS、SPSS"), t("NVivo for qualitative coding", "NVivo 質性編碼"), t("NLP and AI modeling for Indigenous knowledge preservation", "NLP 與 AI 模型用於原住民族知識保存"), t("Covidence, Zotero, EndNote", "Covidence、Zotero、EndNote"), t("Canvas learning platform", "Canvas 學習平台")]),
    ]
    sk = "".join(f'<div><h4>{h}</h4><ul>{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for h, L in skills)

    creds = [
      ("2025", t("Certified Dietary Manager, Certified Food Protection Professional (CDM&reg;, CFPP&reg;), USA", "美國膳食經理人、食品安全防護專業人員（CDM&reg;、CFPP&reg;）")),
      ("2022", t("Registered Dietitian, Taiwan", "台灣專門職業營養師")),
      (t("In progress", "進行中"), t("U.S. Registered Dietitian Nutritionist (RDN) pathway, anticipated spring 2027. The RDN credential is not yet held.", "美國註冊營養師（RDN）資格進行中，預計 2027 年春季完成，目前尚未取得 RDN 資格。")),
      ("2025–2028", t("Human Subjects Research Training (CITI Program); National Food Handler (USA)", "人類受試者研究訓練（CITI）；美國 National Food Handler")),
      (t("Other", "其他"), t("DELE Spanish A1 (2025) · Class C Technician Certificates in Chinese (2016) and Western (2017) Cuisine · English-Language Tour Guide and Tour Manager License (2010) · PADI Open Water (2018), Advanced (2021), Enriched Air (2022)", "DELE 西班牙語 A1（2025）· 中餐（2016）與西餐（2017）烹調丙級技術士 · 外語導遊與領隊執照（2010）· PADI 開放水域（2018）、進階（2021）、高氧（2022）潛水員")),
    ]
    cr = "".join(f'<li class="row"><span class="when">{w}</span><p>{x}</p></li>' for w, x in creds)

    return f'''
<div class="wrap">
  <header class="page-head read">
    <p class="kicker">{t("About", "關於")}</p>
    <h1>{t("About me", "關於我")}</h1>
    <p class="lede">{t("Nutrition and global health researcher, educator, and dietetic intern, working between the lab, the clinic, and the community.", "營養與全球健康研究者、教育工作者，也是營養師實習生，工作在實驗室、臨床與社區之間。")}</p>
  </header>

  <section class="sec reveal read">
    <p>{t("My path began in Taiwan, where I trained as a dietitian and worked on bone health, clinical research, and national nutrition policy. I then moved to Oregon State University for a Ph.D. in Global Health, where I coordinated the SCOPE child malnutrition project in Bengaluru, India, and later led community-engaged research with Indigenous and Pacific Islander youth in partnership with Fu Jen Catholic University. Before graduate school, I worked as a tour manager for international educational exchange programs across seven countries, which still shapes how I build partnerships across cultures.",
          "我的路從台灣開始：我在台灣接受營養師訓練，做過骨骼健康、臨床研究和國家營養政策的工作。之後到奧勒岡州立大學攻讀全球健康博士，協調印度班加羅爾的 SCOPE 兒童營養不良計畫，後來與輔仁大學合作，帶領以社區為主體、針對原住民族與太平洋島民青少年的研究。讀研究所之前，我曾擔任國際教育交流團的領隊，足跡涵蓋七個國家，這段經驗到現在仍影響我建立跨文化合作的方式。")}</p>
    <p>{t("Now at UT Austin, I design college-aligned nutrition instruction for Texas high school students, and I am completing supervised practice toward the RDN credential.", "現在我在 UT Austin 為德州高中生設計與大學接軌的營養課程，同時完成營養師實習，朝 RDN 資格邁進。")}</p>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Education", "學歷")}</p>
    <ul class="rows">{edu_h}</ul>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Experience", "經歷")}</p>
    <ul class="rows">{rws(exp_main)}</ul>
    <details style="margin-top:12px"><summary>{t("Earlier positions", "更早的職務")}</summary>
      <ul class="rows" style="margin-top:12px">{rws(exp_more)}</ul>
    </details>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Skills", "專長")}</p>
    <div class="cols">{sk}</div>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Credentials", "證照")}</p>
    <ul class="rows">{cr}</ul>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Languages", "語言")}</p>
    <p>{t("Mandarin (native) · Taiwanese (native) · English (fluent) · Spanish (DELE A1)", "華語（母語）· 台語（母語）· 英語（流利）· 西班牙語（DELE A1）")}</p>
    <p><a class="btn" href="{"../" if LANG=="zh" else ""}files/CV_Yang.pdf">{t("Download CV (PDF)", "下載履歷（PDF，英文）")}</a> &nbsp; <a class="arrow" href="cv.html">{t("CV in brief", "履歷摘要")}</a></p>
  </section>
  {contact_block()}
</div>'''

# =====================================================================
# 研究
# =====================================================================
def entry(meta, title, summary, details="", outputs="", badge=""):
    det = f'<details><summary>{t("More details", "更多細節")}</summary><ul>{details}</ul></details>' if details else ""
    out = f'<p class="out">{outputs}</p>' if outputs else ""
    return f'''
      <article class="entry reveal">
        <p class="meta">{meta}</p>
        <h3>{badge}{title}</h3>
        <p>{summary}</p>{det}{out}
      </article>'''

def journey_map():
    steps = [
      ("2013–2018", "Taiwan", "Fu Jen Catholic University and Taipei Medical University: bone health and osteoporosis research, then national dietary guidelines and a Taiwan–USA–India collaboration workshop.", "#taiwan"),
      ("2018–2024", "Corvallis, Oregon", "Ph.D. in Public Health (Global Health) at Oregon State University, with youth nutrition research in Oregon.", "#usa"),
      ("2018–2024", "Bengaluru, India", "Child protein malnutrition: mouse models at the bench and a supplementation study with 150 children in the community.", "#india"),
      ("2024–present", "Taiwan and the Pacific", "Indigenous food sovereignty and youth well-being with Atayal and Yami/Tao communities, and connecting Indigenous youth across the Pacific.", "#pacific"),
      ("2026–present", "Austin, Texas", "Course Builder for Nutrition at The University of Texas at Austin, building university-level nutrition courses for high school students.", "#usa"),
    ]
    tabs = "".join(f'<button type="button" class="jtab" role="tab" aria-selected="false"><span>{i+1}</span>{w}</button>' for i,(w,_,_,_) in enumerate(steps))
    panels = "".join(f'<div class="jpanel" role="tabpanel"><p class="kicker">{w}</p><h3>{p}</h3><p>{d}</p><p><a class="arrow" href="research.html{a}">Read more</a></p></div>' for w,p,d,a in steps)
    return f'''<section class="sec reveal journey" data-journey aria-label="Research journey map">
    <p class="kicker">Research journey</p>
    <h2>From Taipei to Austin, by way of Bengaluru</h2>
    <div class="jmap-slot"></div>
    <div class="jtabs" role="tablist">{tabs}</div>
    <div class="jpanels">{panels}</div>
    <p class="jctl"><button type="button" class="jbtn" data-play data-label-play="Play the journey" data-label-stop="Stop">Play the journey</button><button type="button" class="jbtn" data-talks aria-pressed="false">Show conference locations</button></p>
    <noscript><p class="muted">Taiwan, Oregon, India, Taiwan and the Pacific, Texas.</p></noscript>
  </section>'''

def research():
    funded = t("Funded", "獲補助")
    b = f'<span class="badge">{funded}</span>'

    return f'''
<div class="wrap">
  <header class="page-head read">
    <p class="kicker">{t("Research · Places and projects", "研究 · 地方與計畫")}</p>
    <h1>{t("Research", "研究")}</h1>
    <p class="lede">{t("Different places, one question: how can locally sourced, culturally grounded nutrition reach the children and communities who need it most?", "不同的地方，同一個問題：在地、有文化根基的營養方案，要怎麼送到最需要的孩子和社區手上？")}</p>
    <p class="jump">
      <a href="#india">{t("India", "印度")}</a><a href="#taiwan">{t("Taiwan", "台灣")}</a><a href="#pacific">{t("Pacific", "太平洋")}</a><a href="#usa">{t("United States", "美國")}</a><a href="#methods">{t("Methods", "研究方法")}</a>
    </p>
  </header>

{journey_map()}

  <section class="sec read" id="india">
    <p class="kicker">{t("India", "印度")}</p>
    <h2>{t("Child protein malnutrition in Bengaluru", "班加羅爾的兒童蛋白質營養不良")}</h2>
    {entry(t("Oregon State University · 2018–2024 · PI: Dr. Tammy Bray · my role: project coordinator and doctoral researcher", "奧勒岡州立大學 · 2018–2024 · 計畫主持人：Tammy Bray 博士 · 我的角色：計畫協調人與博士研究員"),
           t("SCOPE: Sustainable protein for malnourished children", "SCOPE：用永續蛋白質幫助營養不良的孩子"),
           t("SCOPE (Sustainability, Community Ownership, Partnerships, and Empowerment) works with industry, nonprofit, and community health partners to test protein supplements that can be produced locally. It became the core of my dissertation, <i>Bridging Bench to Society</i>.",
             "SCOPE（永續、社區自主、夥伴關係與賦權）計畫與產業、非營利組織及社區衛生夥伴合作，測試可以在地生產的蛋白質補充品。它也是我博士論文《從實驗台到社會》（<i>Bridging Bench to Society</i>）的核心。"),
           "".join([
             f'<li>{t("<b>At the bench:</b> protein-malnutrition mouse models to test fish-derived and plant-based supplements for growth, bone development, and immune function.", "<b>在實驗室：</b>用蛋白質營養不良小鼠模式，測試魚類與植物性補充品對生長、骨骼發育與免疫功能的影響。")}</li>',
             f'<li>{t("<b>In the community:</b> a mixed-methods supplementation study with 150 malnourished children, with dietary assessment, caregiver education, and 15 focus groups with 75 caregivers.", "<b>在社區：</b>150 名營養不良兒童的混合方法補充研究，包括飲食評估、照顧者衛教，以及和 75 位照顧者進行的 15 場焦點團體。")}</li>',
             f'<li>{t("<b>Outcomes:</b> linear growth, bone health, anemia, cognition, academic performance, and eating behavior.", "<b>評估項目：</b>身高生長、骨骼健康、貧血、認知、學業表現與飲食行為。")}</li>',
             f'<li>{t("Managed research ethics submissions across India and the U.S.", "負責印度與美國兩地的研究倫理申請。")}</li>']),
           t('See <a href="publications.html#articles">two articles in <i>Ecology of Food and Nutrition</i> (2020, 2021)</a>, <a href="https://doi.org/10.3390/nu17111751"><i>Nutrients</i> (2025)</a>, and <a href="https://doi.org/10.1016/j.evalprogplan.2025.102612"><i>Evaluation and Program Planning</i> (2025)</a>. Presented at APHA 2021 and 2022, ASN 2025, and ICN 2025 in Paris.',
             '相關著作：<a href="publications.html#articles"><i>Ecology of Food and Nutrition</i> 兩篇（2020、2021）</a>、<a href="https://doi.org/10.3390/nu17111751"><i>Nutrients</i>（2025）</a>、<a href="https://doi.org/10.1016/j.evalprogplan.2025.102612"><i>Evaluation and Program Planning</i>（2025）</a>。曾在 APHA 2021 與 2022、ASN 2025、巴黎 ICN 2025 發表。'))}
    {entry(t("Fu Jen Catholic University · 2017", "輔仁大學 · 2017"),
           t("Taiwan–USA–India Multi-Country Collaboration Workshop", "台灣—美國—印度多國合作工作坊"),
           t("I managed the 2017 workshop, coordinating academic exchange, logistics, and communication across partner universities.", "我負責籌辦 2017 年的工作坊，協調各夥伴大學之間的學術交流、後勤與溝通。"))}
  </section>

  <section class="sec read" id="taiwan">
    <p class="kicker">{t("Taiwan", "台灣")}</p>
    <h2>{t("Indigenous food sovereignty, national nutrition policy, and bone health", "原住民族食物主權、國家營養政策與骨骼健康")}</h2>
    {entry(t("Oregon State University and Fu Jen Catholic University · 2024–present · postdoctoral scholar and Co-PI", "奧勒岡州立大學與輔仁大學 · 2024 至今 · 博士後研究員、共同主持人"),
           t("Indigenous food sovereignty and youth well-being", "原住民族食物主權與青少年身心健康"),
           t("With Atayal and Yami/Tao communities, I study how traditional food knowledge, cultural identity, and food security shape the nutrition and mental health of Indigenous adolescents.", "我和泰雅族、雅美（達悟）族社區合作，研究傳統飲食知識、文化認同與糧食安全，如何影響原住民族青少年的營養與心理健康。"),
           "".join([
             f'<li>{b}<b>{t("Virtual Elders × Indigenous Youth Co-Creation: Revitalizing Yami/Tao Food Intelligence and Food Sovereignty.", "虛擬耆老 × 原民青年共創：復振雅美/達悟族食物智慧與食物主權。")}</b> {t("National Science and Technology Council, 2026–2028, NT$2.6 million (about US$82,000). Co-PI.", "國家科學及技術委員會，2026–2028，新台幣 260 萬元（約 8.2 萬美元）。共同主持人。")}</li>',
             f'<li>{b}<b>{t("A Participatory Action Research Model to Strengthen Culturally Grounded Nutrition Literacy with Indigenous Youth.", "以參與式行動研究強化原住民族青年的文化扎根營養素養。")}</b> {t("National Health Research Institutes, 2026, NT$1.5 million (about US$47,000). Co-PI. A second-year proposal is under review.", "國家衛生研究院，2026，新台幣 150 萬元（約 4.7 萬美元）。共同主持人。第二年計畫審查中。")}</li>',
             f'<li>{t("Atayal food systems: how intergenerational knowledge redefines healthy eating, and whether a culturally responsive mixed-methods assessment works for rural adolescents.", "泰雅族飲食體系：世代傳承的知識如何重新定義「健康飲食」，以及具文化回應性的混合方法評估是否適用於偏鄉青少年。")}</li>',
             f'<li>{t("Developed 2 mixed-methods protocols, prepared 5 research ethics and regulatory applications, and led a systematic review of 70 studies on Indigenous food systems, nutrition, and health equity.", "撰寫 2 份混合方法研究計畫書、5 份研究倫理與法規申請，並帶領一項涵蓋 70 篇研究的系統性文獻回顧，主題是原住民族飲食體系、營養與健康平等。")}</li>']),
           t(f'Posters at ASN 2026 and OPHA 2026; contributing author on posters on Lanyu taro and on sports nutrition literacy (<a href="publications.html#talks">talks</a>). In 2023, <a href="{TITV}">Taiwan Indigenous Television (TITV)</a> covered our school visit with OSU.',
             f'海報發表於 ASN 2026 與 OPHA 2026；也是蘭嶼芋頭與運動營養素養海報的共同作者（<a href="publications.html#talks">演講與海報</a>）。2023 年，<a href="{TITV}">原住民族電視台（TITV）</a>報導了我們和 OSU 一起走訪部落小學的活動。'),
           )}
    {entry(t("Ministry of Health and Welfare and Fu Jen Catholic University · 2017 · PI: Dr. Ivy Guoo-Shyng Wang Hsu", "衛生福利部與輔仁大學 · 2017 · 計畫主持人：Ivy Guoo-Shyng Wang Hsu 教授"),
           t("National dietary guidelines", "國民飲食指標"),
           t("I helped revise Taiwan&#8217;s National Food Guidelines, Dietary Reference Intakes, and Food Exchange Lists, through data harmonization, nutrient composition analysis, and cross-validation of food items against international standards.", "我參與修訂台灣的國民飲食指標、國人膳食營養素參考攝取量和食物代換表，負責資料整合、營養成分分析，以及食物品項與國際標準的交叉驗證。"))}
    {entry(t("Fu Jen Catholic University and Taipei Medical University and Hospital · 2013–2018 · PIs: Dr. Chih-Hwa Chen, Dr. Ivy Guoo-Shyng Wang Hsu", "輔仁大學與臺北醫學大學附設醫院 · 2013–2018 · 計畫主持人：Chih-Hwa Chen 醫師、Ivy Guoo-Shyng Wang Hsu 教授"),
           t("Bone health, osteoporosis, and musculoskeletal repair", "骨骼健康、骨質疏鬆與肌肉骨骼修復"),
           t("Studies of how exercise and diet affect osteoporotic fracture risk in menopausal women (my M.S. thesis), plasma bone-related minerals in 113 fracture patients, and regenerative approaches to ligament and tendon repair.", "研究運動與飲食如何影響停經婦女的骨質疏鬆性骨折風險（我的碩士論文）、113 名骨折病人血漿中與骨骼相關的礦物質，以及韌帶與肌腱修復的再生醫學方法。"),
           "".join([
             f'<li>{t("Wearable devices monitored physical activity and sleep in menopausal women.", "用穿戴裝置監測停經婦女的身體活動與睡眠。")}</li>',
             f'<li>{t("Secured a government grant for the fracture-patient study and handled recruitment, IRB application, sample processing, and coordination between hospital and laboratory teams.", "爭取到政府補助進行骨折病人研究，負責受試者招募、IRB 申請、樣本處理，以及醫院與實驗室之間的協調。")}</li>',
             f'<li>{t("Related projects: osteoporosis prevention in high-risk urban populations; smartphone addiction, osteoporosis risk, and muscle strength; platelet-rich plasma with alginate-encapsulated synovial stem cells for ACL repair; nano-thin film conduits for tendon-to-bone healing.", "相關計畫：高風險都市族群的骨質疏鬆預防；手機成癮與骨鬆風險、肌力；富含血小板血漿與海藻酸鹽包覆滑膜幹細胞用於前十字韌帶修復；奈米薄膜導管促進肌腱與骨骼癒合。")}</li>']),
           t("Posters at Experimental Biology 2016 and 2017 and ASN 2018; oral presentation in Zurich, 2017; M.S. thesis, 2016.", "Experimental Biology 2016、2017 與 ASN 2018 海報；2017 年蘇黎世口頭報告；2016 年碩士論文。"))}
    {entry(t("Chung Shan Medical University · 2006–2007", "中山醫學大學 · 2006–2007"),
           t("Food, water, and environmental exposure", "食物、水與環境暴露"),
           t("As an undergraduate research assistant on the Central Taiwan Science Park project, I carried out sample analyses, dietary assessments, and data management on environmental exposure and nutritional outcomes.", "大學時，我擔任中部科學園區環境暴露研究計畫的研究助理，負責樣本分析、飲食評估與資料管理。"))}
  </section>

  <section class="sec read" id="pacific">
    <p class="kicker">{t("Pacific and Austronesian communities", "太平洋與南島民族")}</p>
    <h2>{t("Connecting Indigenous youth across the Pacific", "串連太平洋各地的原住民族青年")}</h2>
    {entry(t("Oregon State University and Fu Jen Catholic University · 2024–present", "奧勒岡州立大學與輔仁大學 · 2024 至今"),
           t("TAROS: A community-led AI framework", "TAROS：社區主導、結合 AI 的架構"),
           t("TAROS uses AI-supported knowledge systems to document and revitalize the culinary heritage of Pacific Austronesian communities, for cultural preservation, nutrition education, and hospitality training.", "TAROS 用 AI 輔助的知識系統，記錄並復振太平洋南島民族的飲食文化，用於文化保存、營養教育與餐旅訓練。"),
           "", t("Poster at ICHRIE 2026. Manuscript ready to submit to <i>Health Promotion Practice</i>.", "ICHRIE 2026 海報。論文已準備投稿 <i>Health Promotion Practice</i>。"))}
    {entry(t("Taiwan and United States · 2024–present", "台灣與美國 · 2024 至今"),
           t("Indigenous youth at the crossroads", "站在十字路口的原住民族青年"),
           t("A comparative study of mental health, cultural identity, and belonging among Tao adolescents in Taiwan and Pacific Islander youth in the U.S., alongside a systematic review of tribal food culture, culinary heritage, and nutrition initiatives for Austronesian children and adolescents.", "比較台灣達悟族青少年與美國太平洋島民青年的心理健康、文化認同與歸屬感，並系統性回顧南島民族的部落飲食文化、料理傳承，以及與兒童和青少年健康相關的營養計畫。"),
           "", t("Two manuscripts in preparation.", "兩篇論文撰寫中。"))}
  </section>

  <section class="sec read" id="usa">
    <p class="kicker">{t("United States", "美國")}</p>
    <h2>{t("Youth nutrition in Oregon and nutrition education in Texas", "奧勒岡的青少年營養與德州的營養教育")}</h2>
    {entry(t("The University of Texas at Austin · 2026–present", "德州大學奧斯汀分校 · 2026 至今"),
           t("Nutrition education at scale in Texas", "在德州推動大規模營養教育"),
           t("I am adapting NTR 306: Fundamentals of Nutrition for the OnRamps dual-enrollment program, which anticipates about 2,000 Texas high school students in 2027, and writing a scoping review of secondary nutrition education in Texas.", "我正在把 NTR 306: Fundamentals of Nutrition 改編給 OnRamps 雙學籍計畫，預計 2027 年約有 2,000 名德州高中生修讀，同時撰寫一篇德州中學營養教育的範疇回顧。"))}
    {entry(t("Oregon State University · winter 2016 · USDA Award No. 2013-67001-20418 · PI: Dr. Siew Sun Wong", "奧勒岡州立大學 · 2016 冬季 · 美國農業部計畫 2013-67001-20418 · 計畫主持人：Siew Sun Wong 博士"),
           t("WAVE ~ Ripples for Change: Obesity prevention in active youth", "WAVE ~ Ripples for Change：活躍青少年的肥胖預防"),
           t("As a research intern, I collected physical activity and dietary intake data in Oregon high schools and helped with surveys, anthropometric measurements, and quality checks of dietary recall data.", "擔任研究實習生，在奧勒岡的高中收集身體活動與飲食攝取資料，並協助問卷施測、體位測量，以及飲食回憶資料的品質檢核。"))}
  </section>

  <section class="sec reveal read" id="methods">
    <p class="kicker">{t("Methods", "研究方法")}</p>
    <h2>{t("Methods and technical expertise", "研究方法與技術專長")}</h2>
    <p class="muted">{t("A full list is on the", "完整清單在")} <a href="about.html">{t("About page", "關於頁面")}</a> {t("and in my", "與")} <a href="{"../" if LANG=="zh" else ""}files/CV_Yang.pdf">{t("CV", "履歷")}</a>.</p>
  </section>
  {contact_block()}
</div>'''

# =====================================================================
# 教學
# =====================================================================
def teaching():
    osu = [
      ("NUTR 104", "Orientation to the Nutrition Major", t("Instructor, 1 term", "授課教師，1 學期"), "40"),
      ("NUTR 216", "Foods in Non-Western Culture", t("Instructor, 2 terms", "授課教師，2 學期"), "80"),
      ("NUTR 225", "General Human Nutrition", t("GTA, 3 terms", "助教，3 學期"), "120"),
      ("NUTR 240", "Human Nutrition", t("Instructor, 4 terms; GTA, 3 terms", "授課教師 4 學期；助教 3 學期"), "160"),
      ("NUTR 241", "Application in Human Nutrition", t("Instructor, 1 term", "授課教師，1 學期"), "40"),
      ("HHS 231", "Lifetime Fitness for Health", t("Instructor, 9 terms; GTA, 12 terms", "授課教師 9 學期；助教 12 學期"), "5,000+"),
      ("HHS 440", "Global Nutrition", t("Instructor, 1 term; GTA, 1 term", "授課教師 1 學期；助教 1 學期"), "40"),
      ("H 100", "Introduction to Public Health", t("GTA, 1 term", "助教，1 學期"), "40"),
      ("H 230", "Racism and Health Equity", t("GTA, 1 term", "助教，1 學期"), "40"),
      ("H 319", "Introduction to Public Policy", t("GTA, 1 term", "助教，1 學期"), "40"),
      ("H 330", "Global Public Health", t("Instructor, 1 term", "授課教師，1 學期"), "40"),
      ("H 410", "Internship: Global Family Poverty and Health", t("Instructor, 1 term", "授課教師，1 學期"), "2"),
      ("H 469", "Internship: Health Promotion and Health Behavior", t("Instructor, 1 term", "授課教師，1 學期"), "2"),
      ("H 503", "Food Culture and Determinants of Health", t("Instructor, 1 term", "授課教師，1 學期"), "1"),
      ("H 499/599", "From Classroom to Community: Taiwan", t("Instructor, 1 term", "授課教師，1 學期"), "5"),
    ]
    tb = "".join(f"<tr><td>{c}</td><td>{n}</td><td>{r}</td><td>{s}</td></tr>" for c, n, r, s in osu)
    return f'''
<div class="wrap">
  <header class="page-head read">
    <p class="kicker">{t("Teaching", "教學")}</p>
    <h1>{t("Teaching", "教學")}</h1>
    <p class="lede">{t("Making nutrition science meaningful to learners, from high school classrooms to study abroad in Indigenous communities.", "讓營養科學對學習者有意義：從高中教室，到走進原住民族社區的海外學習。")}</p>
    <div class="stats">
      <div><b>15</b><span>{t("courses taught or supported at Oregon State", "門在奧勒岡州立大學授課或擔任助教的課程")}</span></div>
      <div><b>5,000+</b><span>{t("students in Lifetime Fitness for Health", "位 Lifetime Fitness for Health 修課學生")}</span></div>
      <div><b>~2,000</b><span>{t("Texas high school students anticipated in 2027", "位德州高中生（預計 2027）")}</span></div>
    </div>
  </header>

  <section class="sec reveal read">
    <p class="kicker">{t("The University of Texas at Austin · 2026–present", "德州大學奧斯汀分校 · 2026 至今")}</p>
    <h2>NTR 306: Fundamentals of Nutrition</h2>
    <p>{t("I design and adapt this course for the OnRamps dual-enrollment program as Course Builder for Nutrition.", "我以營養課程設計師的身分，為 OnRamps 雙學籍計畫設計並改編這門課。")}</p>
    <ul>
      <li>{t("Integrating evidence-based nutrition science, state and federal nutrition policy, and the Texas Essential Knowledge and Skills (TEKS) into a Canvas-based curriculum.", "在 Canvas 課程中整合實證營養科學、州與聯邦營養政策，以及德州課綱（TEKS）。")}</li>
      <li>{t("Working with faculty in the Department of Nutritional Sciences to align objectives, activities, and assessments with undergraduate standards.", "和營養科學系教授合作，讓課程目標、活動與評量符合大學部標準。")}</li>
      <li>{t("Writing lesson plans, discussion activities, instructor keys, and teacher feedback prompts; mapping formative assessments and exam questions to learning outcomes.", "撰寫教案、討論活動、教師解答與教師回饋提示，並把形成性評量與考題對應到學習成果。")}</li>
      <li>{t("Reviewing lecture materials with instructional designers and media staff, and adapting them for adolescent learners.", "與教學設計師及媒體人員一起審查講課教材，並改編成適合青少年的內容。")}</li>
    </ul>
  </section>

  <section class="sec reveal">
    <p class="kicker">{t("Oregon State University · 2018–2025", "奧勒岡州立大學 · 2018–2025")}</p>
    <h2>{t("Instructor and graduate teaching assistant", "授課教師與研究生助教")}</h2>
    <table class="tbl">
      <thead><tr><th>{t("Course", "課號")}</th><th>{t("Title", "課程名稱")}</th><th>{t("Role", "角色")}</th><th>{t("Students", "學生數")}</th></tr></thead>
      <tbody>{tb}</tbody>
    </table>
  </section>

  <section class="sec reveal read">
    <p class="kicker">{t("Leadership and mentoring", "領導與指導")}</p>
    <ul>
      <li>{t("<b>Lead Graduate Teaching Assistant</b> for large-enrollment courses (400+ students): coordinated course administration and mentored other GTAs in instructional practice and student engagement.", "<b>助教召集人</b>，負責 400 人以上大班課程的行政協調，並指導其他助教的教學方法與學生互動。")}</li>
      <li>{t("<b>Study abroad in Taiwan (2023):</b> co-led OSU&#8217;s faculty-led program, developing Indigenous community partnerships and experiential, interdisciplinary learning.", "<b>台灣海外學習（2023）：</b>共同帶領奧勒岡州立大學教師帶隊課程，和原住民族社區建立合作，帶領跨領域的體驗式學習。")}</li>
      <li>{t("Coordinated study abroad and exchange programs in Taiwan and India that connect public health education with emerging technologies, and mentored undergraduate and graduate students in nutrition and global health research.", "協調台灣與印度的海外學習與交換計畫，結合公共衛生教育與新興科技，並指導大學部與研究所學生進行營養與全球健康研究。")}</li>
    </ul>
  </section>

  <section class="sec reveal read">
    <p class="kicker">{t("Fu Jen Catholic University · 2014–2018", "輔仁大學 · 2014–2018")}</p>
    <h2>{t("Graduate teaching assistant", "研究生助教")}</h2>
    <p>{t("Human Nutrition (4 terms, 240 students) · Therapeutic Nutrition (4 terms, 240) · Ethical and Professional Issues (2 terms, 120) · Food Processing (2 terms, 120) · Nutrition and LOHAS (1 term, 60). Duties included grading, classroom coordination, office hours, and student Q&amp;A.",
          "人體營養學（4 學期，240 人）· 膳食療養學（4 學期，240 人）· 營養師專業倫理（2 學期，120 人）· 食品加工（2 學期，120 人）· 營養與樂活（1 學期，60 人）。工作包括批改作業、課堂協調、辦公室時間與答疑。")}</p>
  </section>
  {contact_block()}
</div>'''

# =====================================================================
# 著作與演講
# =====================================================================
def pubs_page():
    def li(n, authors, title, venue, year, url=""):
        tt = f'<a class="t" href="{url}">{title}</a>' if url else f'<span class="t">{title}</span>'
        return f'<li class="pub"><span class="n">[{n}]</span><div>{tt}<div class="a">{bold_me(authors)}</div><div class="v">{venue}, {year}</div></div></li>'
    a = "".join(li(n, au, ti, ve, y, u) for n, au, ti, ve, y, u in ARTICLES)
    th = "".join(li(n, au, ti, ve, y, u) for n, au, ti, ve, y, u in THESES)
    pr = "".join(f'<li class="pub"><span class="n">[{n}]</span><div><span class="t">{ti}</span><div class="a">{bold_me(au)}</div>' + (f'<div class="v"><i>{st}</i></div>' if st else f'<div class="v"><i>{t("In preparation", "撰寫中")}</i></div>') + '</div></li>' for n, au, ti, st in PREP_())
    tk = ""
    for n, au, ti, ve, pl, dt, ty, u in TALKS_():
        tt = f'<a class="t" href="{u}">{ti}</a>' if u else f'<span class="t">{ti}</span>'
        tk += f'<li class="pub"><span class="n">[{n}]</span><div>{tt}<div class="a">{bold_me(au)}</div><div class="v"><i>{TALKTYPE(ty)}</i> · {ve} · {pl} · {dt}</div></div></li>'
    return f'''
<div class="wrap">
  <header class="page-head read">
    <p class="kicker">{t("Publications · Talks", "著作 · 演講")}</p>
    <h1>{t("Publications and talks", "著作與演講")}</h1>
    <p class="lede">{t("Peer-reviewed articles, dissertation and thesis, manuscripts in preparation, and conference presentations. * marks the corresponding author for articles and manuscripts, and the presenting author for talks.", "同儕審查論文、博碩士論文、撰寫中的論文，以及研討會發表。論文與撰寫中論文的 * 代表通訊作者；演講與海報的 * 代表報告者。")}</p>
    <div class="filters" data-filters>
      <button data-key="all" class="on">{t("All", "全部")}</button>
      <button data-key="articles">{t("Articles", "期刊論文")} ({len(ARTICLES)})</button>
      <button data-key="theses">{t("Dissertation and thesis", "博碩士論文")} ({len(THESES)})</button>
      <button data-key="prep">{t("In preparation", "撰寫中")} ({len(PREP_())})</button>
      <button data-key="talks">{t("Talks and posters", "演講與海報")} ({len(TALKS_())})</button>
    </div>
  </header>

  <section class="grp" id="articles" data-group="articles"><h2>{t("Peer-reviewed journal articles", "同儕審查期刊論文")}</h2><ul class="pubs">{a}</ul></section>
  <section class="grp" id="theses" data-group="theses"><h2>{t("Dissertation and thesis", "博碩士論文")}</h2><ul class="pubs">{th}</ul></section>
  <section class="grp" id="prep" data-group="prep"><h2>{t("Manuscripts in preparation", "撰寫中的論文")}</h2><p class="muted">{t("Unpublished; not accepted or published.", "尚未被接受或發表。")}</p><ul class="pubs">{pr}</ul></section>
  <section class="grp" id="talks" data-group="talks"><h2>{t("Conference presentations", "研討會發表")}</h2><ul class="pubs">{tk}</ul></section>
  {contact_block()}
</div>'''

# =====================================================================
# 履歷摘要
# =====================================================================
def cv():
    pdf = ("../" if LANG == "zh" else "") + "files/CV_Yang.pdf"
    def rws(L): return "".join(f'<li class="row"><span class="when">{w}</span><div>{a}</div></li>' for w, a in L)
    funding = [
      ("2026–2028", t("<b>Co-PI</b>, <i>Virtual Elders × Indigenous Youth Co-Creation: Revitalizing Yami/Tao Food Intelligence and Food Sovereignty</i>. National Science and Technology Council, Taiwan. NT$2,600,000.", "<b>共同主持人</b>，「虛擬耆老 × 原民青年共創：復振雅美/達悟族食物智慧與食物主權」，國家科學及技術委員會，新台幣 2,600,000 元。")),
      ("2026", t("<b>Co-PI</b>, <i>A Participatory Action Research Model to Strengthen Culturally Grounded Nutrition Literacy with Indigenous Youth</i>. National Health Research Institutes, Taiwan. NT$1,500,000.", "<b>共同主持人</b>，「以參與式行動研究強化原住民族青年的文化扎根營養素養」，國家衛生研究院，新台幣 1,500,000 元。")),
    ]
    awards = [
      ("2023–2024", t("International Student Continuation Scholarship, Oregon State University", "奧勒岡州立大學國際學生續讀獎學金")),
      ("2023", t("Ruth Gill-Hammond Scholarship; Mabel A. Wood Scholarship; Warren &amp; Frederica Schad Scholarship Fund", "Ruth Gill-Hammond 獎學金；Mabel A. Wood 獎學金；Warren &amp; Frederica Schad 獎學金")),
      ("2021", t("Scholarly Presentation Award, Graduate School, Oregon State University", "奧勒岡州立大學研究所學術發表獎")),
      ("2018", t("Pilot Overseas Internship, Ministry of Education, Taiwan", "教育部學海築夢海外實習計畫")),
      ("2017", t("Funding for Graduate Students to Attend International Conferences, Ministry of Science and Technology, Taiwan", "科技部補助研究生出席國際學術會議")),
      ("2016–2017", t("One-Year Scholarship, Rotary Education Foundation", "扶輪教育基金會一年期獎學金")),
      ("2016", t("Pilot Overseas Internship, Ministry of Education, Taiwan", "教育部學海築夢海外實習計畫")),
    ]
    service = [
      ("2023–" + t("present", "至今"), t("Executive Director and Global Health Council Team Member, STUF United Fund, New York", "STUF United Fund（紐約）執行長、全球健康委員會成員")),
      ("2021–2022", t("Program Planning Committee, International Health Section, American Public Health Association", "美國公共衛生學會國際衛生組議程規劃委員")),
      ("2020–2021", t("Film Competition Reviewer, American Public Health Association", "美國公共衛生學會影片競賽評審")),
      ("2020–2021", t("Member (2020) and Chair (2021), CPHHS Student Evaluation, Promotion and Tenure Committee, Oregon State University", "奧勒岡州立大學 CPHHS 學生評鑑、升等與終身職委員會委員（2020）、主席（2021）")),
      ("2021", t("Conference Host, Oregon Public Health Association", "奧勒岡公共衛生學會年會主持人")),
    ]
    members = t("American Society for Nutrition · American Public Health Association · Association of Nutrition &amp; Foodservice Professionals · Consortium of Universities for Global Health (2018–2024) · Taiwan Nutritional Association (2014–2018)",
                "美國營養學會 · 美國公共衛生學會 · 美國營養與餐飲服務專業人員協會 · 全球健康大學聯盟（2018–2024）· 台灣營養學會（2014–2018）")
    return f'''
<div class="wrap">
  <header class="page-head read">
    <p class="kicker">{t("Curriculum vitae", "履歷")}</p>
    <h1>{t("CV in brief", "履歷摘要")}</h1>
    <p class="lede">{t("A short version of my academic CV. The full CV has teaching details, methods, and credentials.", "學術履歷的精簡版。完整履歷有更多教學、方法與證照細節。")}</p>
    <p style="margin-top:18px"><a class="btn" href="{pdf}">{t("Download full CV (PDF)", "下載完整履歷（PDF，英文）")}</a></p>
  </header>
  <section class="sec reveal"><p class="kicker">{t("Education", "學歷")}</p>
    <ul class="rows">{rws([("2024", t("<b>Ph.D. in Public Health</b> (Global Health), Oregon State University", "<b>公共衛生博士</b>（全球健康組），奧勒岡州立大學")), ("2016", t("<b>M.S. in Nutrition</b>, Fu Jen Catholic University, Taiwan", "<b>營養學碩士</b>，輔仁大學")), ("2008", t("<b>B.S. in Nutrition</b>, Chung Shan Medical University, Taiwan", "<b>營養學學士</b>，中山醫學大學"))])}</ul></section>
  <section class="sec reveal"><p class="kicker">{t("Positions", "經歷")}</p>
    <ul class="rows">{rws([("2026–" + t("present", "至今"), t("<b>Course Builder for Nutrition</b>, The University of Texas at Austin", "<b>營養課程設計師</b>，德州大學奧斯汀分校")), ("2026–" + t("present", "至今"), t("<b>Part-time Dietetic Intern</b>, KADDI (expected completion before May 2027)", "<b>兼職營養師實習生</b>，KADDI（預計 2027 年 5 月前完成）")), ("2024–2025", t("<b>Postdoctoral Scholar</b>, Oregon State University", "<b>博士後研究員</b>，奧勒岡州立大學")), ("2018–2024", t("<b>Doctoral Student, GTA, Instructor</b>, Oregon State University", "<b>博士生、助教、授課教師</b>，奧勒岡州立大學")), ("2014–2018", t("<b>Graduate Teaching and Research Assistant</b>, Fu Jen Catholic University", "<b>研究生教學與研究助理</b>，輔仁大學"))])}</ul>
    <p style="margin-top:12px"><a class="arrow" href="about.html">{t("All positions", "全部職務")}</a></p></section>
  <section class="sec reveal"><p class="kicker">{t("External research funding", "研究計畫補助")}</p><ul class="rows">{rws(funding)}</ul></section>
  <section class="sec reveal"><p class="kicker">{t("Awards and scholarships", "獎項與獎學金")}</p><ul class="rows">{rws(awards)}</ul></section>
  <section class="sec reveal"><p class="kicker">{t("Service", "服務")}</p><ul class="rows">{rws(service)}</ul></section>
  <section class="sec reveal read"><p class="kicker">{t("Professional memberships", "專業學會")}</p><p>{members}</p></section>
  <section class="sec reveal read"><p class="kicker">{t("Media", "媒體")}</p><p><a class="arrow" href="{TITV}">Taiwan Indigenous Television (TITV), {t("October 24, 2023: Oregon State University visits Faxiang Elementary School", "2023 年 10 月 24 日：奧勒岡州立大學走訪法象國小")}</a></p></section>
  {contact_block()}
</div>'''

# =====================================================================
for LANG in ("en",):
    write("index", t("Kristen Pin-Chun Yang, Ph.D.", "楊品君 Kristen Pin-Chun Yang, Ph.D."), t("Nutrition and global health researcher. Community-based nutrition research across India, Taiwan, the Pacific, and the United States; Course Builder for Nutrition at UT Austin.", "營養與全球健康研究者。研究橫跨印度、台灣、太平洋與美國；現任德州大學奧斯汀分校營養課程設計師。"), home())
    write("about", t("About", "關於"), t("Education, experience, skills, and credentials of Kristen Pin-Chun Yang.", "楊品君的學歷、經歷、專長與證照。"), about())
    write("research", t("Research", "研究"), t("Research in India, Taiwan, the Pacific, and the United States: child malnutrition, Indigenous food sovereignty, nutrition policy, and nutrition education.", "研究橫跨印度、台灣、太平洋與美國：兒童營養不良、原住民族食物主權、營養政策與營養教育。"), research())
    write("teaching", t("Teaching", "教學"), t("Teaching at UT Austin, Oregon State University, and Fu Jen Catholic University.", "德州大學奧斯汀分校、奧勒岡州立大學與輔仁大學的教學。"), teaching())
    write("publications", t("Publications and talks", "著作與演講"), t("Peer-reviewed articles, dissertation, manuscripts in preparation, and conference presentations.", "同儕審查論文、博士論文、撰寫中的論文與研討會發表。"), pubs_page())
    write("cv", t("CV", "履歷"), t("Curriculum vitae of Kristen Pin-Chun Yang.", "楊品君的履歷。"), cv())

# 靜態檔
os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
os.makedirs(os.path.join(OUT, "files"), exist_ok=True)
shutil.copy("/home/claude/gen3/site.css", OUT)
shutil.copy("/home/claude/gen3/site.js", OUT)
shutil.copy("/home/claude/gen3/map.js", OUT)
shutil.copy("/home/claude/newsite/images/profile.jpg", os.path.join(OUT, "images", "profile.jpg"))
open(os.path.join(OUT, "CNAME"), "w").write("kristenyang.com\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("ok")

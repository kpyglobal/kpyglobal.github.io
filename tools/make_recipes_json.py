# Retired. Edit draft/chef/recipes.json directly (the site is English-only).
raise SystemExit('Retired: edit draft/chef/recipes.json, do not rerun this helper.')

# One-time helper that wrote recipes.json. Edit recipes.json directly from now on.
import json
P = "https://www.facebook.com/photo/?fbid="
D = []
def add(**k): D.append(k)

# ---- Taiwanese ----
add(slug="lu-rou-fan", group="tw", icon="bowl", zh="滷肉飯", en="Braised pork rice",
    note="Taiwan's soul food that friends from abroad never forget, made with Costco pork belly.",
    source=P+"2181544702131082", status="full",
    ingredients=["五花肉","蔥","蒜","米酒","醬油","白胡椒粉","冰糖","黑糖","油蔥酥","水煮蛋","八角","白飯"],
    steps=["五花肉炒成金黃色。","另起一鍋爆香蔥蒜，加入炒好的豬肉。","加米酒、醬油、白胡椒粉、冰糖、黑糖和油蔥酥。","加水到跟食材差不多高，煮滾。","放入壓力鍋，和水煮蛋、八角一起煮。","盛白飯，淋上滷肉就可以開動。"])
add(slug="pork-thick-soup", group="tw", icon="soup", zh="赤肉羹", en="Pork stick soup",
    note="A Taiwanese street soup, made again at home in the US.",
    source=P+"2282339692051582", status="full",
    ingredients=["里肌肉","醬油","米酒","五香粉","蛋","太白粉","香菇","筍絲","木耳","紅白蘿蔔","高麗菜","柴魚片","胡椒粉","香菜"],
    steps=["里肌肉切條，用醬油、米酒、五香粉和蛋醃 10–15 分鐘。","香菇爆香，加水煮開。","肉條裹上太白粉，放進同一鍋水燙過，撈起泡冰水。","同一鍋加入筍絲、木耳、紅白蘿蔔、高麗菜和柴魚片，用胡椒粉、醬油調味熬煮。","灑上蛋花，把肉羹放回湯裡，起鍋放香菜。"])
add(slug="bamboo-shoot-braised-pork", group="tw", icon="plate", zh="古早味筍乾控肉", en="Braised pork with bamboo shoots",
    note="An old-style dish for Lunar New Year, the Year of the Pig.",
    source=P+"2255874094698142", status="none")
add(slug="mei-gan-kou-rou", group="tw", icon="plate", zh="梅干扣肉", en="Braised pork belly with pickled mustard greens",
    note="A Cantonese classic from Huizhou, made with Hakka pickled mustard greens before Lunar New Year.",
    source=P+"2447506385534911", status="full",
    ingredients=["梅干菜","五花肉","老抽","辣椒","蒜末","醬油","青江菜"],
    steps=["梅干菜泡水半天。","五花肉切片，用老抽醃半天，煎熟後一片片排入大碗。","梅干菜切碎，和辣椒、蒜末、醬油炒香，放入大碗。","蒸一個小時。","倒扣入盤，排上燙過的青江菜。"])
add(slug="taiwanese-popcorn-chicken", group="tw", icon="pan", zh="台式鹹酥雞", en="Taiwanese popcorn chicken",
    note="Made in an air fryer, with ingredients from 99 Ranch.",
    source=P+"2305957163023168", status="partial",
    ingredients=["花枝丸","豬血糕","豆乾","玉米","地瓜","白花菜","雞塊","噴式酪梨油","鹹酥雞椒鹽粉"],
    steps=["食材噴上酪梨油。","放進氣炸鍋，分批炸。","灑上鹹酥雞椒鹽粉。"],
    tips="她沒寫溫度和時間。")
add(slug="scallion-flatbread-egg", group="tw", icon="pie", zh="台灣味蔥燒餅夾蛋", en="Taiwanese scallion flatbread with egg",
    note="Made with Trader Joe's puff pastry, with egg and cheese in place of cream cheese.",
    source=P+"2176446952640857", status="full",
    ingredients=["起酥皮（Trader Joe's Puff Pastry）","蔥","起司粉","鹽","黑胡椒","白胡椒","蛋"],
    steps=["蔥切成蔥花。","蔥花、起司粉、鹽、黑白胡椒和蛋攪拌均勻。","平鋪在起酥皮上，摺三折後翻面。","表面塗上蛋液。","放進烤箱 400°F 烤 20 分鐘。"],
    tips="起酥皮不要退冰太久，不然會歪歪醜醜的。白胡椒灑太多，味道會很像胡椒餅。",
    nutrition="為了讓熱量低一點，把原本食譜的 cream cheese 換成蛋加起司粉。",
    tag="Lighter: egg instead of cream cheese")

# ---- World Kitchen ----
add(slug="japchae", group="world", cuisine=["Korea","韓國"], icon="pan", zh="韓式炒雜菜", en="Japchae",
    note="The story of the dish, plus a lighter recipe with lots of vegetables.", tag="Low calorie · veggie-rich",
    source=P+"2574362246182657", status="full",
    ingredients=["醬汁：水 5T、醬油 10T、糖 5T、蒜泥 1T、麻油 2T、白芝麻 1T","菠菜、櫛瓜、洋蔥（其他蔬菜隨意）","豬肉或牛肉","韓式冬粉或中式冬粉","油"],
    steps=["調好醬汁。","蔬菜切絲。","肉切絲，加 2T 醬汁醃 10 分鐘。","冬粉水煮 7 分鐘，撈起備用。","熱鍋加油炒熟肉，再加入蔬菜、冬粉，淋上醬汁拌炒。"],
    nutrition="熱量爆低又蔬菜滿滿的健康韓風料理。")
add(slug="tteokbokki", group="world", cuisine=["Korea","韓國"], icon="bowl", zh="辣炒年糕", en="Tteokbokki · 떡볶이",
    note="Red and spicy, for the Friday of the first week of school.",
    source=P+"2292398917712326", status="full",
    ingredients=["年糕","地瓜","洋蔥","杏鮑菇","紅蘿蔔","高麗菜或白菜","豬肉片","韓國麻油","醬油","韓國辣醬","韓國辣椒粉","番茄醬","青蔥"],
    steps=["地瓜、洋蔥、杏鮑菇、紅蘿蔔、高麗菜或白菜切片。","洋蔥用韓國麻油炒香，加豬肉片和醬油。","加入其他蔬菜和水，再加韓國辣醬、辣椒粉和番茄醬，調成適合的辣度。","放入燙過的年糕一起燉煮。","蔬菜熟透後加入蔥段，起鍋。"])
add(slug="cucumber-kimchi", group="world", cuisine=["Korea","韓國"], icon="jar", zh="韓國黃瓜泡菜", en="Cucumber kimchi",
    note="Fresh, sweet, sour and a little spicy, made at the end of summer.", tag="Probiotics",
    source=P+"2170856333199919", status="full",
    ingredients=["小黃瓜或大黃瓜","鹽","韓國辣椒粉","麻油","糖","蔥","薑","蒜"],
    steps=["黃瓜去籽，用鹽醃 15 分鐘。","用清水洗乾淨。","加韓國辣椒粉、麻油、糖、鹽和蔥薑蒜拌勻。"],
    nutrition="滿滿的乳酸菌，有益腸道健康。")
add(slug="doenjang-soup", group="world", cuisine=["Korea","韓國"], icon="soup", zh="高纖版韓國大醬湯", en="Doenjang soup, high-fiber version",
    note="A “Chef Yang 不負責之小食譜” recipe, ready in 30 minutes.", tag="High fiber",
    source=P+"2009019872716900", status="full",
    ingredients=["豬肉片","洋蔥","紅白蘿蔔","韓國麻油","米酒","韓國辣醬","韓國大醬","豆腐","菇類","蔥花","辣椒"],
    steps=["豬肉片、洋蔥和紅白蘿蔔片用韓國麻油炒一炒。","加水淹過食材，加一點米酒去腥，煮滾。","韓國辣醬和韓國大醬以 1:3 的比例，用少許熱湯調好。","放入豆腐、菇類和醬料。","試試味道，灑上蔥花和辣椒就可以吃了。"],
    tips="沒有韓國麻油，可用沙拉油再灑點香油。沒有韓國大醬，可用日本味噌。",
    nutrition="算一算，這碗湯的蔬菜高達 2.5 份。")
add(slug="sakura-sushi", group="world", cuisine=["Japan","日本"], icon="sushi", zh="櫻花壽司", en="Sakura sushi · 桜寿司",
    note="Pink and green rice colored with spinach juice and red yeast powder.", tag="Natural colors from spinach and red yeast",
    source=P+"2580856212199927", status="partial",
    ingredients=["菠菜汁","紅麴粉"],
    video=True)
add(slug="truffle-scallop-risotto", group="world", cuisine=["Italy","義大利"], icon="plate", zh="義式烤櫛瓜 + 黑松露干貝燉飯", en="Baked zucchini + truffle risotto with scallops",
    note="Made with fresh Oregon black truffle.",
    source=P+"2592662514352630", status="full",
    ingredients=["燉飯：大蒜、蘑菇、洋蔥、奶油、米、雞高湯、鮮奶油、鹽、黑胡椒、黑松露（或松露醬）、干貝","烤櫛瓜：番茄、黃櫛瓜、綠櫛瓜、鹽、胡椒、義式香料粉、橄欖油"],
    steps=["燉飯：大蒜、蘑菇、洋蔥切末，用奶油炒香。","加入米拌炒，分次加入雞高湯，煮到米熟透。","拌入鮮奶油，灑上鹽、黑胡椒和松露（或松露醬），盛盤。","另煎干貝、蘑菇片或其他海鮮，放在燉飯上。","烤櫛瓜：番茄和黃、綠櫛瓜切片擺入烤盤，灑上鹽、胡椒、義式香料粉和橄欖油。","烤箱攝氏 200 度烤 15–20 分鐘。"],
    tips="買不到新鮮松露，可以用松露醬代替。")
add(slug="frittata", group="world", cuisine=["Italy","義大利"], icon="pan", zh="義大利媽媽蛋餅", en="Frittata",
    note="A healthy, lazy week of breakfasts.", tag="Healthy breakfast",
    source=P+"2169163673369185", status="full",
    ingredients=["蛋","牛奶","冰箱的剩菜","起司粉"],
    steps=["蛋加牛奶拌勻。","加入冰箱的剩菜（可以先炒過）。","灑上起司粉。","放進烤箱，華氏約 220–250 度烤 30 分鐘。"],
    tips="一次做好一星期份，早上夾吐司或單吃都很方便。",
    nutrition="美味又健康的懶人早餐。")
add(slug="paella", group="world", cuisine=["Spain","西班牙"], icon="pan", zh="西班牙海鮮燉飯", en="Paella",
    note="Seafood rice with saffron, from the Mediterranean diet.", tag="Mediterranean diet",
    source=P+"2666499343635613", status="full",
    ingredients=["雞肉","蝦","干貝","蒜末","橄欖油","白酒","紅洋蔥","青椒、紅椒","義大利香料","番紅花","米","高湯","檸檬","巴西里或羅勒"],
    steps=["蒜末加橄欖油煎雞肉、蝦和干貝，淋點白酒，煎熟後備用。","炒紅洋蔥、青紅椒和義大利香料。","番紅花泡水，和米一起倒入拌勻。","分批加入高湯，燜 10 分鐘。","排上海鮮，補高湯燜熟。","擺上檸檬和巴西里或羅勒。"],
    tips="海鮮可換成淡菜或鮭魚。沒有番紅花可用薑黃粉，沒有紅洋蔥就用一般洋蔥，蔬菜可以隨意換。檸檬是必備的。",
    nutrition="研究指出番紅花具有抗憂鬱、血脂調整等功效，但孕婦、低血壓、心血管及精神疾病患者需避免服用高劑量錠劑（醫療相關行為請諮詢醫師或營養師）。")
add(slug="mango-pomelo-sago", group="world", cuisine=["Hong Kong","香港"], icon="glass", zh="楊枝甘露", en="Mango pomelo sago",
    note="A classic Hong Kong dessert, for when I miss Hong Kong street food.", tag="Vitamin C",
    source=P+"2665554713730076", status="full",
    ingredients=["西谷米 1 杯","糖、水（1:3）","芒果 2 顆","柚子 1 顆","牛奶 200 cc","椰漿 100 cc"],
    steps=["糖和水以 1:3 煮到糖融化。","西谷米泡冷水 10 分鐘，滾水小火煮 10 分鐘，關火燜 5 分鐘，再泡冷水冷卻。","芒果切丁，一半打成泥；柚子果肉撥成細絲。","糖水、西谷米、芒果泥、芒果丁、柚子肉、牛奶和椰漿全部拌勻。","放冰箱冷藏後就可以吃。"],
    tips="比例隨意。芒果太酸可改加煉乳。沒有柚子，可用葡萄柚代替。",
    nutrition="這道甜點維生素 C 爆表。想瘦身的朋友，可以用代糖或水果本身的甜味。")
add(slug="rose-apple-pie", group="world", cuisine=["Autumn table","秋之宴"], icon="pie", zh="玫瑰花蘋果派", en="Rose apple pie",
    note="An autumn feast, with apples from my professor's tree.",
    source=P+"2201547130130839", status="full",
    ingredients=["蘋果","糖","檸檬汁","酥皮","糖粉"],
    steps=["蘋果切片。","蘋果片加糖和檸檬汁煮過，放涼。","蘋果片和酥皮捲起來。","攝氏 200 度烤 30 分鐘。","灑上糖粉。"])
json.dump(D, open("recipes.json","w"), ensure_ascii=False, indent=1)
print(len(D))

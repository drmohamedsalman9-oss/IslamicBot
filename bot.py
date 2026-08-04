import sqlite3
import logging
from datetime import datetime, timedelta
from pathlib import Path

BOT_TOKEN = "8864423100:AAHCe7k8DveHKh_WrfYILzDwZ7ZMDh032gw"
ADMIN_ID = 8387759222
DB_PATH = Path(__file__).parent / "bot_data.db"

logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

BAD_WORDS = [
    "كس", "كسمك", "زب", "شرموط", "منيوك", "خول", "عرص", "متناك",
    "نيك", "قحبة", "fuck", "shit", "bitch",
]

# ========== أذكار ==========
ADHKAR = {
    "morning": (
        "🌅 <b>أذكار الصباح</b>\n\n"
        "1️⃣ آية الكرسي (مرة)\n2️⃣ الإخلاص+الفلق+الناس (٣)\n"
        "3️⃣ سيد الاستغفار\n4️⃣ أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ\n"
        "5️⃣ سُبْحَانَ اللَّهِ وَبِحَمْدِهِ (١٠٠)\n"
        "6️⃣ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ (١٠٠)\n"
        "7️⃣ اللَّهُمَّ بِكَ أَصْبَحْنَا\n8️⃣ أَعُوذُ بِكَلِمَاتِ اللَّهِ (٣)"
    ),
    "evening": (
        "🌙 <b>أذكار المساء</b>\n\n"
        "1️⃣ آية الكرسي (مرة)\n2️⃣ الإخلاص+الفلق+الناس (٣)\n"
        "3️⃣ سيد الاستغفار\n4️⃣ أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ\n"
        "5️⃣ سُبْحَانَ اللَّهِ وَبِحَمْدِهِ (١٠٠)\n"
        "6️⃣ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ (١٠٠)\n"
        "7️⃣ اللَّهُمَّ بِكَ أَمْسَيْنَا\n8️⃣ أَعُوذُ بِكَلِمَاتِ اللَّهِ (٣)"
    ),
    "sleep": "🌸 <b>أذكار النوم</b>\n\n• بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا\n• اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَادَكَ\n• سُبْحَانَ اللَّهِ (٣٣) الْحَمْدُ لِلَّهِ (٣٣) اللَّهُ أَكْبَرُ (٣٤)\n• آية الكرسي + المعوذات",
    "wake": "☀️ <b>أذكار الاستيقاظ</b>\n\nالْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا وَإِلَيْهِ النُّشُورُ.",
    "travel": "🚗 <b>أذكار السفر</b>\n\nاللَّهُ أَكْبَرُ ×٣\nسُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ وَإِنَّا إِلَىٰ رَبِّنَا لَمُنقَلِبُونَ.",
    "food": "🍽️ <b>أذكار الطعام</b>\n\nقبل: بِسْمِ اللَّهِ\nبعد: الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا وَجَعَلَنَا مُسْلِمِينَ",
    "masjid": "🕌 <b>أذكار المسجد</b>\n\nدخول: اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ\nخروج: اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ فَضْلِكَ",
    "duas": "🤲 <b>أدعية</b>\n\nرَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ.\n\nاللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَى وَالتُّقَى وَالْعَفَافَ وَالْغِنَى.",
    "wird": "📿 <b>الورد اليومي</b>\n\n• جزء من القرآن\n• أذكار الصباح/المساء\n• الصلاة على النبي ﷺ\n• الاستغفار (١٠٠)\n• التسبيح والتحميد والتكبير",
}

# ========== نصوص أقسام ==========
TEXTS = {
    "tafsir": "📑 <b>تفسير القرآن</b>\n\nمن التفاسير المعتمدة:\n• تفسير السعدي\n• تفسير ابن كثير\n• تفسير الطبري\n\nيمكن الرجوع لمواقع موثوقة مثل: quran.ksu.edu.sa",
    "asbab": "📚 <b>أسباب النزول</b>\n\nأشهر الكتب:\n• أسباب النزول للواحدي\n• لباب النقول للسيوطي\n\nتساعد على فهم سياق الآيات.",
    "irab": "📝 <b>إعراب القرآن</b>\n\nكتب مفيدة:\n• إعراب القرآن للنحاس\n• الجدول في إعراب القرآن\n• إعراب القرآن وبيانه لمحيي الدين درويش",
    "hifz": "🧠 <b>حفظ القرآن</b>\n\nنصائح:\n١ ابدأ بالفاتحة والقصار\n٢ ورد يومي ثابت\n٣ المراجعة أهم من الحفظ الجديد\n٤ القراءة على شيخ",
    "quran_test": "🎯 <b>اختبار الحفظ</b>\n\n• اقرأ ما حفظت غيبًا\n• اطلب من أحد سماعك\n• استخدم المسابقة الدينية للتدريب",
    "bukhari": "📚 <b>صحيح البخاري</b>\n\nأصح كتاب بعد كتاب الله.\nجمعه الإمام محمد بن إسماعيل البخاري.\nعدد أحاديثه بالمكرر نحو ٧٥٦٣.",
    "muslim": "📚 <b>صحيح مسلم</b>\n\nثاني أصح الكتب بعد البخاري.\nللإمام مسلم بن الحجاج النيسابوري.",
    "nawawi": (
        "📖 <b>الأربعون النووية</b>\n\n"
        "١. إنما الأعمال بالنيات\n"
        "٢. بني الإسلام على خمس\n"
        "٣. من أحدث في أمرنا هذا ما ليس منه فهو رد\n"
        "٤. إن أحدكم يجمع خلقه في بطن أمه...\n"
        "٥. من حسن إسلام المرء تركه ما لا يعنيه\n\n"
        "... وبقية الأربعين في كتب الحديث."
    ),
    "riyad": "📕 <b>رياض الصالحين</b>\n\nللإمام النووي.\nمن أعظم كتب الرقائق والآداب والعبادات.\nيحتوي أبوابًا في الإخلاص والصلاة والصوم والبر.",
    "hadith_search": "🔎 <b>البحث عن حديث</b>\n\nمواقع موثوقة:\n• dorar.net\n• sunnah.com\n• islamweb.net",
    "hadith_sharh": "📝 <b>شرح الأحاديث</b>\n\n• فتح الباري شرح صحيح البخاري\n• شرح النووي على مسلم\n• جامع العلوم والحكم لابن رجب",
    "adhan": "📢 <b>الأذان</b>\n\nاللَّهُ أَكْبَرُ\nأَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ\nأَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللَّهِ\nحَيَّ عَلَى الصَّلَاةِ\nحَيَّ عَلَى الْفَلَاحِ\nاللَّهُ أَكْبَرُ\nلَا إِلَٰهَ إِلَّا اللَّهُ",
    "hijri": "📅 <b>التقويم الهجري</b>\n\nالأشهر: محرم، صفر، ربيع الأول، ربيع الآخر، جمادى الأولى، جمادى الآخرة، رجب، شعبان، رمضان، شوال، ذو القعدة، ذو الحجة.",
    "ramadan": "🌙 <b>رمضان</b>\n\nشهر الصيام والقيام ونزول القرآن.\nمن صامه إيمانًا واحتسابًا غفر له ما تقدم من ذنبه.\nفيه ليلة القدر خير من ألف شهر.",
    "hajj": "🕋 <b>الحج والعمرة</b>\n\nالحج ركن من أركان الإسلام.\nأركان الحج: الإحرام، الوقوف بعرفة، طواف الإفاضة، السعي.\nالعمرة: إحرام، طواف، سعي، حلق/تقصير.",
    "zakat": "💰 <b>الزكاة</b>\n\nنصاب الذهب: ٨٥ جرام تقريبًا.\nالمقدار: ٢.٥٪ من المال البالغ النصاب وحال عليه الحول.\nزكاة الفطر: صاع من طعام قبل صلاة العيد.",
    "seerah": "🕋 <b>السيرة النبوية</b>\n\nمن مولده ﷺ إلى وفاته.\nكتب مستحسنة: الرحيق المختوم، فقه السيرة للغزالي، السيرة لابن هشام.",
    "prophets": "📚 <b>قصص الأنبياء</b>\n\nآدم، نوح، إبراهيم، موسى، عيسى، ومحمد عليهم السلام.\nوردت في القرآن وفي كتب القصص الموثوقة كقصص الأنبياء لابن كثير.",
    "sahaba": "👥 <b>قصص الصحابة</b>\n\nأبو بكر الصديق، عمر الفاروق، عثمان ذو النورين، علي بن أبي طالب، وباقي العشرة المبشرين وبقية الصحابة رضي الله عنهم.",
    "asma": (
        "🌟 <b>أسماء الله الحسنى</b>\n\n"
        "١ الرحمن ٢ الرحيم ٣ الملك ٤ القدوس ٥ السلام\n"
        "٦ المؤمن ٧ المهيمن ٨ العزيز ٩ الجبار ١٠ المتكبر\n"
        "١١ الخالق ١٢ البارئ ١٣ المصور ...\n\n"
        "قال ﷺ: «إن لله تسعة وتسعين اسمًا من أحصاها دخل الجنة»"
    ),
    "fadl": "⭐ <b>فضل الأعمال</b>\n\n• الصلاة على وقتها\n• بر الوالدين\n• الجهاد في سبيل الله\n• الصدقة\n• ذكر الله\n• طلب العلم",
    "today": "📅 <b>حدث في مثل هذا اليوم</b>\n\nتابع التقاويم الإسلامية وكتب التاريخ للمناسبات الهجرية.",
    "qa": "📝 <b>سؤال وجواب</b>\n\nمواقع موثوقة:\n• الإسلام سؤال وجواب (islamqa.info)\n• موقع الشيخ ابن باز\n• موقع الإمام ابن عثيمين",
    "fatwa": "📖 <b>الفتاوى</b>\n\nيُرجع فيها إلى العلماء المعتبرين واللجان المعتمدة.\nلا تأخذ الفتوى من غير أهل العلم.",
    "taharah": "⚖️ <b>أحكام الطهارة</b>\n\n• الوضوء: فروضه وسننه ونواقضه\n• الغسل: موجباته وصفته\n• التيمم عند فقد الماء\n• إزالة النجاسة",
    "adab": "🤝 <b>آداب المسلم</b>\n\n• إفشاء السلام\n• بر الوالدين\n• حسن الخلق\n• الصدق والأمانة\n• غض البصر\n• إماطة الأذى",
    "khatma": "❤️ <b>ختمة القرآن</b>\n\nحدد وردًا يوميًا (مثلاً جزء أو حزب).\n٣٠ يومًا ≈ ختمة.\nمع المراجعة والتدبر.",
    "adhkar_rem": "⏰ <b>تذكير الأذكار</b>\n\nاضبط منبهًا على هاتفك لأذكار الصباح والمساء.",
    "prayer_rem": "🔔 <b>تذكير الصلاة</b>\n\nاستخدم تطبيقات الأذان الموثوقة مع تنبيهات المواقيت.",
    "achieve": "📊 <b>إنجازاتي</b>\n\nستظهر هنا إحصائياتك (قراءة، تسبيح، مسابقة) عند التوسع لاحقًا.",
    "fav": "⭐ <b>المفضلة</b>\n\nاحفظ ما يعجبك من أذكار وأحاديث للمراجعة السريعة.",
    "notes": "📝 <b>ملاحظاتي</b>\n\nدوّن فوائدك وخواطرك في مكان آمن.",
    "share": "📤 <b>مشاركة ذكر</b>\n\nسُبْحَانَ اللَّهِ وَبِحَمْدِهِ سُبْحَانَ اللَّهِ الْعَظِيمِ\n\nانسخ وشارك.",
    "radio": "📢 <b>إذاعة إسلامية</b>\n\nابحث عن إذاعات القرآن والدروس عبر الإنترنت.",
    "quran_radio": "🎧 <b>إذاعة القرآن</b>\n\nhttps://mp3quran.net\nhttps://quran.com",
    "lectures": "🎙️ <b>محاضرات ودروس</b>\n\nدروس العلماء على يوتيوب والمنصات الموثوقة.",
    "videos": "📹 <b>مقاطع إسلامية</b>\n\nمحتوى قصير مفيد في العقيدة والفقه والرقائق.",
    "settings": "⚙️ <b>الإعدادات</b>\n\nقريبًا: تخصيص المدينة، الورد، الإشعارات.",
    "lang": "🌐 <b>تغيير اللغة</b>\n\nالعربية هي اللغة الحالية.",
    "dark": "🌙 <b>الوضع الليلي</b>\n\nيعتمد على إعدادات تطبيق تيليجرام.",
    "about": "ℹ️ <b>عن البوت</b>\n\nبوت إسلامي شامل للقرآن والسنة والأذكار والعبادات.\nنسأل الله أن ينفع به.",
    "help": "🆘 <b>المساعدة</b>\n\n• /start القائمة الرئيسية\n• /cancel إلغاء العملية الحالية\n• الأزرار للتنقل بين الأقسام\n• للإدارة: لوحة الإدارة من القائمة",
    "listen": "🎧 <b>استماع القرآن</b>\n\nhttps://mp3quran.net\nhttps://quran.com\nقراء متعددون وبروايات مختلفة.",
}

HADITHS = [
    "«إنما الأعمال بالنيات وإنما لكل امرئ ما نوى» (متفق عليه)",
    "«من حسن إسلام المرء تركه ما لا يعنيه» (ترمذي)",
    "«لا يؤمن أحدكم حتى يحب لأخيه ما يحب لنفسه» (متفق عليه)",
    "«المسلم من سلم المسلمون من لسانه ويده» (متفق عليه)",
    "«كلمتان خفيفتان على اللسان ثقيلتان في الميزان» (متفق عليه)",
    "«من صام رمضان إيمانًا واحتسابًا غفر له ما تقدم من ذنبه» (متفق عليه)",
]

SURAH_NAMES = [
    "الفاتحة", "البقرة", "آل عمران", "النساء", "المائدة", "الأنعام", "الأعراف",
    "الأنفال", "التوبة", "يونس", "هود", "يوسف", "الرعد", "إبراهيم", "الحجر",
    "النحل", "الإسراء", "الكهف", "مريم", "طه", "الأنبياء", "الحج", "المؤمنون",
    "النور", "الفرقان", "الشعراء", "النمل", "القصص", "العنكبوت", "الروم",
    "لقمان", "السجدة", "الأحزاب", "سبأ", "فاطر", "يس", "الصافات", "ص", "الزمر",
    "غافر", "فصلت", "الشورى", "الزخرف", "الدخان", "الجاثية", "الأحقاف", "محمد",
    "الفتح", "الحجرات", "ق", "الذاريات", "الطور", "النجم", "القمر", "الرحمن",
    "الواقعة", "الحديد", "المجادلة", "الحشر", "الممتحنة", "الصف", "الجمعة",
    "المنافقون", "التغابن", "الطلاق", "التحريم", "الملك", "القلم", "الحاقة",
    "المعارج", "نوح", "الجن", "المزمل", "المدثر", "القيامة", "الإنسان",
    "المرسلات", "النبأ", "النازعات", "عبس", "التكوير", "الانفطار", "المطففين",
    "الانشقاق", "البروج", "الطارق", "الأعلى", "الغاشية", "الفجر", "البلد",
    "الشمس", "الليل", "الضحى", "الشرح", "التين", "العلق", "القدر", "البينة",
    "الزلزلة", "العاديات", "القارعة", "التكاثر", "العصر", "الهمزة", "الفيل",
    "قريش", "الماعون", "الكوثر", "الكافرون", "النصر", "المسد", "الإخلاص",
    "الفلق", "الناس",
]

QUIZ = [
    {"q": "أول ركن في الإسلام؟", "o": ["الصلاة", "الشهادتان", "الزكاة", "الصيام"], "a": 1},
    {"q": "عدد أركان الإيمان؟", "o": ["٥", "٦", "٧", "٤"], "a": 1},
    {"q": "أقصر سورة؟", "o": ["العصر", "الكوثر", "الإخلاص", "الفلق"], "a": 1},
    {"q": "خاتم الأنبياء؟", "o": ["موسى", "عيسى", "محمد ﷺ", "إبراهيم"], "a": 2},
    {"q": "عدد سور القرآن؟", "o": ["١١٤", "١١٣", "١١٥", "١١٠"], "a": 0},
    {"q": "أطول سورة؟", "o": ["آل عمران", "النساء", "البقرة", "المائدة"], "a": 2},
    {"q": "أول الخلفاء؟", "o": ["عمر", "عثمان", "أبو بكر", "علي"], "a": 2},
    {"q": "الصلوات المفروضة؟", "o": ["٣", "٤", "٥", "٦"], "a": 2},
    {"q": "قلب القرآن؟", "o": ["الفاتحة", "يس", "الإخلاص", "البقرة"], "a": 1},
    {"q": "غار الوحي؟", "o": ["ثور", "حراء", "أحد", "بدر"], "a": 1},
    {"q": "ركن الحج الأعظم؟", "o": ["الطواف", "عرفة", "الجمرات", "السعي"], "a": 1},
    {"q": "أعظم آية؟", "o": ["آية الكرسي", "آخر البقرة", "الفاتحة", "الإخلاص"], "a": 0},
    {"q": "ثلث القرآن؟", "o": ["الفاتحة", "الإخلاص", "الفلق", "الناس"], "a": 1},
    {"q": "أبواب الجنة؟", "o": ["٧", "٨", "٩", "١٠"], "a": 1},
    {"q": "سيف الله المسلول؟", "o": ["علي", "خالد", "حمزة", "الزبير"], "a": 1},
    {"q": "أول من أسلم من الرجال؟", "o": ["عمر", "أبو بكر", "عثمان", "علي"], "a": 1},
    {"q": "أول آية نزلت؟", "o": ["الفاتحة", "اقرأ", "المدثر", "المزمل"], "a": 1},
    {"q": "سنة الهجرة؟", "o": ["٦٢٠", "٦٢٢", "٦٢٥", "٦١٠"], "a": 1},
    {"q": "غزوة استشهد فيها حمزة؟", "o": ["بدر", "أحد", "الخندق", "تبوك"], "a": 1},
    {"q": "أم النبي؟", "o": ["آمنة", "خديجة", "فاطمة", "عائشة"], "a": 0},
    {"q": "قبلة المسلمين الأولى؟", "o": ["الكعبة", "بيت المقدس", "المدينة", "الطائف"], "a": 1},
    {"q": "زوجته ﷺ الأولى؟", "o": ["عائشة", "حفصة", "خديجة", "أم سلمة"], "a": 2},
    {"q": "النبي الذي ابتلعه الحوت؟", "o": ["يونس", "إبراهيم", "موسى", "نوح"], "a": 0},
    {"q": "السورة بلا بسملة؟", "o": ["التوبة", "الأنفال", "النحل", "يونس"], "a": 0},
    {"q": "أول مؤذن؟", "o": ["بلال", "أبو محذورة", "ابن أم مكتوم", "عمر"], "a": 0},
]


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, full_name TEXT, username TEXT, joined_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS ratings (user_id INTEGER PRIMARY KEY, stars INTEGER, rated_at TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS banned_users (user_id INTEGER PRIMARY KEY, full_name TEXT, username TEXT, ban_reason TEXT, ban_date TEXT, banned_by INTEGER)")
    c.execute("CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY AUTOINCREMENT, action TEXT, details TEXT, created_at TEXT)")
    conn.commit()
    conn.close()


def db(sql, params=(), fetch=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(sql, params)
    r = c.fetchone() if fetch == "one" else (c.fetchall() if fetch == "all" else None)
    conn.commit()
    conn.close()
    return r


def register_user(user):
    if db("SELECT 1 FROM users WHERE user_id=?", (user.id,), "one") is None:
        db("INSERT INTO users VALUES (?,?,?,?)", (user.id, user.full_name or "", user.username or "", datetime.now().isoformat()))
    else:
        db("UPDATE users SET full_name=?, username=? WHERE user_id=?", (user.full_name or "", user.username or "", user.id))


def is_banned(uid):
    return db("SELECT 1 FROM banned_users WHERE user_id=?", (uid,), "one") is not None


def add_log(action, details):
    db("INSERT INTO logs (action,details,created_at) VALUES (?,?,?)", (action, details, datetime.now().isoformat()))


def ban_user(uid, name, uname, reason, by):
    db("INSERT OR REPLACE INTO banned_users VALUES (?,?,?,?,?,?)", (uid, name or "", uname or "", reason, datetime.now().isoformat(), by))
    add_log("حظر", f"user={uid} reason={reason}")


def unban_user(uid):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM banned_users WHERE user_id=?", (uid,))
    ok = c.rowcount > 0
    conn.commit()
    conn.close()
    if ok:
        add_log("فك حظر", f"user={uid}")
    return ok


def save_rating(uid, stars):
    now = datetime.now().isoformat()
    if db("SELECT 1 FROM ratings WHERE user_id=?", (uid,), "one"):
        db("UPDATE ratings SET stars=?, rated_at=? WHERE user_id=?", (stars, now, uid))
    else:
        db("INSERT INTO ratings VALUES (?,?,?)", (uid, stars, now))
    add_log("تقييم", f"user={uid} stars={stars}")


def get_users_stats():
    total = db("SELECT COUNT(*) FROM users", fetch="one")[0]
    now = datetime.now()
    today = now.replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
    week = (now - timedelta(days=7)).isoformat()
    month = (now - timedelta(days=30)).isoformat()
    t = db("SELECT COUNT(*) FROM users WHERE joined_at>=?", (today,), "one")[0]
    w = db("SELECT COUNT(*) FROM users WHERE joined_at>=?", (week,), "one")[0]
    m = db("SELECT COUNT(*) FROM users WHERE joined_at>=?", (month,), "one")[0]
    banned = db("SELECT COUNT(*) FROM banned_users", fetch="one")[0]
    raters = db("SELECT COUNT(*) FROM ratings", fetch="one")[0]
    return total, t, w, m, banned, raters


def get_ratings_stats():
    rows = db("SELECT stars, COUNT(*) FROM ratings GROUP BY stars", fetch="all") or []
    counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    s = n = 0
    for st, cnt in rows:
        counts[st] = cnt
        s += st * cnt
        n += cnt
    return counts, n, (round(s / n, 2) if n else 0)


def get_all_users():
    return db("SELECT user_id, full_name, username, joined_at FROM users ORDER BY joined_at DESC", fetch="all") or []


def get_banned_list():
    return db("SELECT user_id, full_name, username, ban_reason, ban_date, banned_by FROM banned_users ORDER BY ban_date DESC", fetch="all") or []


def get_logs(limit=20):
    return db("SELECT action, details, created_at FROM logs ORDER BY id DESC LIMIT ?", (limit,), "all") or []


def delete_user(uid):
    db("DELETE FROM users WHERE user_id=?", (uid,))
    db("DELETE FROM ratings WHERE user_id=?", (uid,))
    db("DELETE FROM banned_users WHERE user_id=?", (uid,))
    add_log("حذف", f"user={uid}")






import random
import httpx
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputFile
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, ContextTypes, filters,
)
from bot_data_and_db import (
    BOT_TOKEN, ADMIN_ID, DB_PATH, logger, BAD_WORDS, ADHKAR, TEXTS,
    HADITHS, SURAH_NAMES, QUIZ, init_db, register_user, is_banned,
    ban_user, unban_user, save_rating, add_log, get_users_stats,
    get_ratings_stats, get_all_users, get_banned_list, get_logs,
    delete_user, db,
)

async def edit_or_reply(update, text, reply_markup=None):
    q = update.callback_query
    if q:
        await q.answer()
        try:
            await q.edit_message_text(text=text, reply_markup=reply_markup, parse_mode="HTML")
        except Exception:
            await q.message.reply_text(text=text, reply_markup=reply_markup, parse_mode="HTML")
    else:
        await update.message.reply_text(text=text, reply_markup=reply_markup, parse_mode="HTML")

def main_menu(uid=None):
    rows = [
        [InlineKeyboardButton("📖 القرآن", callback_data="quran_menu"),
         InlineKeyboardButton("📜 السنة", callback_data="sunnah_menu")],
        [InlineKeyboardButton("🕌 العبادات", callback_data="ibadat_menu"),
         InlineKeyboardButton("🤲 الأذكار", callback_data="adhkar_menu")],
        [InlineKeyboardButton("📚 المعرفة", callback_data="knowledge_menu"),
         InlineKeyboardButton("🎁 إضافي", callback_data="extra_menu")],
        [InlineKeyboardButton("⚙️ النظام", callback_data="system_menu")],
    ]
    if uid == ADMIN_ID:
        rows.append([InlineKeyboardButton("🛡 لوحة الإدارة", callback_data="admin_panel")])
    return InlineKeyboardMarkup(rows)

def back_btn(t):
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع", callback_data=t)]])

async def get_prayer(city="Cairo", country="Egypt"):
    url = f"https://api.aladhan.com/v1/timingsByCity?city={city}&country={country}&method=5"
    try:
        async with httpx.AsyncClient(timeout=12) as client:
            r = await client.get(url)
            d = r.json()
            if d.get("code") == 200:
                t, dt = d["data"]["timings"], d["data"]["date"]
                return (f"🕌 <b>مواقيت الصلاة</b>\n📅 {dt['readable']} | {dt['hijri']['date']} هـ\n📍 {city}\n\n"
                        f"الفجر: <b>{t['Fajr']}</b>\nالشروق: {t['Sunrise']}\n"
                        f"الظهر: <b>{t['Dhuhr']}</b>\nالعصر: <b>{t['Asr']}</b>\n"
                        f"المغرب: <b>{t['Maghrib']}</b>\nالعشاء: <b>{t['Isha']}</b>")
    except Exception as e:
        logger.error(e)
    return "❌ تعذر جلب المواقيت."

async def get_surah(num, page=1, per=6):
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            r = await client.get(f"https://api.alquran.cloud/v1/surah/{num}")
            d = r.json()
            if d.get("code") != 200:
                return "❌ خطأ", 0
            ayahs = d["data"]["ayahs"]
            total = len(ayahs)
            pages = max(1, (total + per - 1) // per)
            s, e = (page - 1) * per, min(page * per, total)
            text = f"📖 <b>{SURAH_NAMES[num-1]}</b> ({page}/{pages})\n\n"
            for a in ayahs[s:e]:
                text += f"<b>{a['numberInSurah']}.</b> {a['text']}\n\n"
            return text, pages
    except Exception as e:
        logger.error(e)
    return "❌ خطأ", 0

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if is_banned(user.id):
        await update.message.reply_text("🚫 تم حظرك من استخدام هذا البوت.\nإذا كنت ترى أن هذا الحظر بالخطأ، تواصل مع الإدارة.")
        return
    register_user(user)
    await edit_or_reply(update, f"السلام عليكم <b>{user.first_name}</b> 🌙\n\nأهلاً بك في البوت الإسلامي المتكامل.", main_menu(user.id))

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["admin_action"] = None
    context.user_data["waiting_message"] = False
    context.user_data["waiting_quran_search"] = False
    await update.message.reply_text("❌ تم الإلغاء.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if is_banned(user.id):
        await update.message.reply_text("🚫 تم حظرك من استخدام هذا البوت.\nإذا كنت ترى أن هذا الحظر بالخطأ، تواصل مع الإدارة.")
        return
    text_raw = update.message.text or ""
    low = text_raw.lower()
    for w in BAD_WORDS:
        if w in low:
            try:
                await update.message.delete()
            except Exception:
                pass
            ban_user(user.id, user.full_name, user.username, "الإساءة أو استخدام ألفاظ غير لائقة", 0)
            try:
                await context.bot.send_message(user.id, "🚫 تم حظرك بسبب ألفاظ غير لائقة.")
            except Exception:
                pass
            try:
                await context.bot.send_message(ADMIN_ID, f"🚫 حظر تلقائي\n{user.full_name}\n<code>{user.id}</code>\n{text_raw[:150]}", parse_mode="HTML")
            except Exception:
                pass
            return
    action = context.user_data.get("admin_action")
    if action and user.id == ADMIN_ID:
        if action == "ban_id":
            try:
                tid = int(text_raw.strip())
            except ValueError:
                await update.message.reply_text("ID غير صحيح أو /cancel")
                return
            context.user_data["admin_ban_id"] = tid
            context.user_data["admin_action"] = "ban_reason"
            await update.message.reply_text("📝 أرسل سبب الحظر:")
            return
        if action == "ban_reason":
            tid = context.user_data.get("admin_ban_id")
            row = db("SELECT full_name, username FROM users WHERE user_id=?", (tid,), "one")
            fn, un = (row[0], row[1]) if row else (str(tid), "")
            ban_user(tid, fn, un, text_raw.strip(), ADMIN_ID)
            context.user_data["admin_action"] = None
            await update.message.reply_text(f"🚫 تم حظر <code>{tid}</code>", parse_mode="HTML")
            return
        if action == "unban_id":
            try:
                tid = int(text_raw.strip())
            except ValueError:
                await update.message.reply_text("ID غير صحيح")
                return
            context.user_data["admin_action"] = None
            msg = f"✅ تم فك الحظر عن <code>{tid}</code>" if unban_user(tid) else "غير محظور"
            await update.message.reply_text(msg, parse_mode="HTML")
            return
        if action == "delete_id":
            try:
                tid = int(text_raw.strip())
            except ValueError:
                await update.message.reply_text("ID غير صحيح")
                return
            context.user_data["admin_action"] = None
            if tid == ADMIN_ID:
                await update.message.reply_text("لا يمكن حذف الأدمن")
                return
            delete_user(tid)
            await update.message.reply_text(f"🗑 تم حذف <code>{tid}</code>", parse_mode="HTML")
            return
        if action == "broadcast":
            context.user_data["admin_action"] = None
            ok = fail = 0
            for uid, *_ in get_all_users():
                try:
                    await context.bot.send_message(uid, text_raw)
                    ok += 1
                except Exception:
                    fail += 1
            add_log("إذاعة", f"ok={ok} fail={fail}")
            await update.message.reply_text(f"📢 ✅ {ok} | ❌ {fail}")
            return
    if context.user_data.get("waiting_quran_search"):
        context.user_data["waiting_quran_search"] = False
        q = text_raw.strip()
        try:
            async with httpx.AsyncClient(timeout=15) as client:
                r = await client.get(f"https://api.alquran.cloud/v1/search/{q}/all/en")
                d = r.json()
            if d.get("code") != 200 or not d.get("data", {}).get("matches"):
                await update.message.reply_text("❌ لا نتائج")
                return
            out = f"🔎 <b>{q}</b>\n\n"
            for m in d["data"]["matches"][:5]:
                sn = m["surah"]["number"]
                out += f"<b>{SURAH_NAMES[sn-1]} {sn}:{m['numberInSurah']}</b>\n{m['text']}\n\n"
            await update.message.reply_text(out, parse_mode="HTML")
        except Exception as e:
            logger.error(e)
            await update.message.reply_text("❌ خطأ")
        return
    if context.user_data.get("waiting_message"):
        try:
            await context.bot.send_message(ADMIN_ID, f"📩 {user.full_name}\n<code>{user.id}</code>\n@{user.username or '-'}\n\n{text_raw}", parse_mode="HTML")
            await update.message.reply_text("✅ تم الإرسال للمطور")
            add_log("رسالة", f"from={user.id}")
        except Exception:
            await update.message.reply_text("❌ فشل")
        context.user_data["waiting_message"] = False
        return
    await update.message.reply_text("استخدم /start")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    user = update.effective_user
    if is_banned(user.id):
        await query.answer()
        try:
            await query.edit_message_text("🚫 تم حظرك من استخدام هذا البوت.\nإذا كنت ترى أن هذا الحظر بالخطأ، تواصل مع الإدارة.")
        except Exception:
            pass
        return
    register_user(user)

    # ===== إدارة =====
    if data == "admin_panel":
        if user.id != ADMIN_ID:
            await query.answer("❌ ليس لديك صلاحية لاستخدام هذه الصفحة.", show_alert=True)
            return
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("👥 إحصائيات", callback_data="adm_stats")],
            [InlineKeyboardButton("🚫 حظر", callback_data="adm_ban"),
             InlineKeyboardButton("✅ فك حظر", callback_data="adm_unban")],
            [InlineKeyboardButton("📛 المحظورون", callback_data="adm_banned_0")],
            [InlineKeyboardButton("⭐ التقييمات", callback_data="adm_ratings")],
            [InlineKeyboardButton("📋 المستخدمون", callback_data="adm_list_0")],
            [InlineKeyboardButton("📢 إذاعة", callback_data="adm_broadcast")],
            [InlineKeyboardButton("🗑 حذف مستخدم", callback_data="adm_delete")],
            [InlineKeyboardButton("📂 نسخة احتياطية", callback_data="adm_backup")],
            [InlineKeyboardButton("📜 السجل", callback_data="adm_logs")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "🛡 <b>لوحة الإدارة</b>", kb)
        return

    if data.startswith("adm_"):
        if user.id != ADMIN_ID:
            await query.answer("❌ ليس لديك صلاحية لاستخدام هذه الصفحة.", show_alert=True)
            return
        if data == "adm_stats":
            total, t, w, m, banned, raters = get_users_stats()
            _, _, avg = get_ratings_stats()
            text = f"👥 الإجمالي: <b>{total}</b>\nاليوم {t} | الأسبوع {w} | الشهر {m}\nمحظورون {banned} | مقيمون {raters}\nمتوسط {avg}/5"
            await edit_or_reply(update, text, back_btn("admin_panel"))
            return
        if data == "adm_ratings":
            counts, total, avg = get_ratings_stats()
            text = f"⭐ المقيمون: {total}\n1★ {counts[1]} | 2★ {counts[2]} | 3★ {counts[3]}\n4★ {counts[4]} | 5★ {counts[5]}\nالمتوسط: {avg}/5"
            await edit_or_reply(update, text, back_btn("admin_panel"))
            return
        if data == "adm_ban":
            context.user_data["admin_action"] = "ban_id"
            await edit_or_reply(update, "🚫 أرسل ID للحظر\n/cancel", back_btn("admin_panel"))
            return
        if data == "adm_unban":
            context.user_data["admin_action"] = "unban_id"
            await edit_or_reply(update, "✅ أرسل ID لفك الحظر\n/cancel", back_btn("admin_panel"))
            return
        if data == "adm_delete":
            context.user_data["admin_action"] = "delete_id"
            await edit_or_reply(update, "🗑 أرسل ID للحذف\n/cancel", back_btn("admin_panel"))
            return
        if data == "adm_broadcast":
            context.user_data["admin_action"] = "broadcast"
            await edit_or_reply(update, "📢 أرسل نص الإذاعة\n/cancel", back_btn("admin_panel"))
            return
        if data.startswith("adm_banned_"):
            page = int(data.split("_")[-1])
            rows = get_banned_list()
            per = 5
            if not rows:
                await edit_or_reply(update, "لا محظورين", back_btn("admin_panel"))
                return
            pages = max(1, (len(rows) + per - 1) // per)
            page = max(0, min(page, pages - 1))
            text = f"📛 المحظورون ({page+1}/{pages})\n\n"
            for uid, name, uname, reason, bdate, bby in rows[page*per:(page+1)*per]:
                try:
                    dt = datetime.fromisoformat(bdate).strftime("%Y-%m-%d %H:%M")
                except Exception:
                    dt = bdate
                text += f"🆔 <code>{uid}</code>\n👤 {name} @{uname or '-'}\n📝 {reason}\n📅 {dt}\n\n"
            nav = []
            if page > 0:
                nav.append(InlineKeyboardButton("⬅", callback_data=f"adm_banned_{page-1}"))
            if page < pages - 1:
                nav.append(InlineKeyboardButton("➡", callback_data=f"adm_banned_{page+1}"))
            kb = ([nav] if nav else []) + [[InlineKeyboardButton("🔙", callback_data="admin_panel")]]
            await edit_or_reply(update, text, InlineKeyboardMarkup(kb))
            return
        if data.startswith("adm_list_"):
            page = int(data.split("_")[-1])
            rows = get_all_users()
            per = 8
            if not rows:
                await edit_or_reply(update, "لا مستخدمين", back_btn("admin_panel"))
                return
            pages = max(1, (len(rows) + per - 1) // per)
            page = max(0, min(page, pages - 1))
            text = f"📋 المستخدمون ({page+1}/{pages})\n\n"
            for uid, name, uname, joined in rows[page*per:(page+1)*per]:
                try:
                    dt = datetime.fromisoformat(joined).strftime("%Y-%m-%d")
                except Exception:
                    dt = joined
                text += f"• {name}\n  @{uname or '-'} <code>{uid}</code> 📅 {dt}\n\n"
            nav = []
            if page > 0:
                nav.append(InlineKeyboardButton("⬅", callback_data=f"adm_list_{page-1}"))
            if page < pages - 1:
                nav.append(InlineKeyboardButton("➡", callback_data=f"adm_list_{page+1}"))
            kb = ([nav] if nav else []) + [[InlineKeyboardButton("🔙", callback_data="admin_panel")]]
            await edit_or_reply(update, text, InlineKeyboardMarkup(kb))
            return
        if data == "adm_backup":
            await query.answer()
            if DB_PATH.exists():
                try:
                    with open(DB_PATH, "rb") as f:
                        await context.bot.send_document(ADMIN_ID, InputFile(f, "bot_data.db"), caption="📂 نسخة احتياطية")
                    add_log("نسخة", "sent")
                    await edit_or_reply(update, "✅ تم الإرسال", back_btn("admin_panel"))
                except Exception as e:
                    await edit_or_reply(update, f"❌ {e}", back_btn("admin_panel"))
            else:
                await edit_or_reply(update, "لا ملف", back_btn("admin_panel"))
            return
        if data == "adm_logs":
            logs = get_logs(20)
            text = "📜 السجل\n\n" + ("\n".join(f"[{x[2][5:16]}] {x[0]}: {x[1]}" for x in logs) if logs else "فارغ")
            await edit_or_reply(update, text, back_btn("admin_panel"))
            return

    if data == "main_menu":
        await edit_or_reply(update, "🏠 الرئيسية", main_menu(user.id))
        return

    # ===== القرآن =====
    if data == "quran_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("📖 قراءة القرآن", callback_data="quran_read")],
            [InlineKeyboardButton("🎧 استماع القرآن", callback_data="quran_listen")],
            [InlineKeyboardButton("🔎 البحث في القرآن", callback_data="quran_search")],
            [InlineKeyboardButton("📑 تفسير القرآن", callback_data="txt_tafsir")],
            [InlineKeyboardButton("📚 أسباب النزول", callback_data="txt_asbab")],
            [InlineKeyboardButton("📝 إعراب القرآن", callback_data="txt_irab")],
            [InlineKeyboardButton("🧠 حفظ القرآن", callback_data="txt_hifz")],
            [InlineKeyboardButton("🎯 اختبار الحفظ", callback_data="txt_quran_test")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "📖 <b>القرآن الكريم</b>", kb)
        return
    if data == "quran_read":
        buttons = []
        for i in range(0, 12, 2):
            buttons.append([
                InlineKeyboardButton(f"{i+1}.{SURAH_NAMES[i]}", callback_data=f"surah_{i+1}_p1"),
                InlineKeyboardButton(f"{i+2}.{SURAH_NAMES[i+1]}", callback_data=f"surah_{i+2}_p1"),
            ])
        buttons.append([InlineKeyboardButton("🔙 رجوع", callback_data="quran_menu")])
        await edit_or_reply(update, "اختر السورة:", InlineKeyboardMarkup(buttons))
        return
    if data.startswith("surah_"):
        p = data.split("_")
        num, page = int(p[1]), int(p[3]) if len(p) > 3 else 1
        text, pages = await get_surah(num, page)
        nav = []
        if page > 1:
            nav.append(InlineKeyboardButton("⬅️", callback_data=f"surah_{num}_p{page-1}"))
        if page < pages:
            nav.append(InlineKeyboardButton("➡️", callback_data=f"surah_{num}_p{page+1}"))
        kb = ([nav] if nav else []) + [[InlineKeyboardButton("🔙", callback_data="quran_read")]]
        await edit_or_reply(update, text, InlineKeyboardMarkup(kb))
        return
    if data == "quran_search":
        context.user_data["waiting_quran_search"] = True
        await edit_or_reply(update, "🔎 أرسل كلمة البحث:", back_btn("quran_menu"))
        return
    if data == "quran_listen":
        await edit_or_reply(update, TEXTS["listen"], back_btn("quran_menu"))
        return

    # ===== السنة =====
    if data == "sunnah_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("📜 حديث عشوائي", callback_data="hadith_random")],
            [InlineKeyboardButton("📚 صحيح البخاري", callback_data="txt_bukhari")],
            [InlineKeyboardButton("📚 صحيح مسلم", callback_data="txt_muslim")],
            [InlineKeyboardButton("📖 الأربعون النووية", callback_data="txt_nawawi")],
            [InlineKeyboardButton("📕 رياض الصالحين", callback_data="txt_riyad")],
            [InlineKeyboardButton("🔎 البحث عن حديث", callback_data="txt_hadith_search")],
            [InlineKeyboardButton("📝 شرح الأحاديث", callback_data="txt_hadith_sharh")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "📜 <b>السنة النبوية</b>", kb)
        return
    if data == "hadith_random":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 حديث آخر", callback_data="hadith_random")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="sunnah_menu")],
        ])
        await edit_or_reply(update, f"📜 {random.choice(HADITHS)}", kb)
        return

    # ===== العبادات =====
    if data == "ibadat_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🕌 مواقيت الصلاة", callback_data="prayer")],
            [InlineKeyboardButton("📢 الأذان", callback_data="txt_adhan")],
            [InlineKeyboardButton("🧭 القبلة", callback_data="qibla")],
            [InlineKeyboardButton("📿 التسبيح الإلكتروني", callback_data="tasbih")],
            [InlineKeyboardButton("📅 التقويم الهجري", callback_data="txt_hijri")],
            [InlineKeyboardButton("🌙 رمضان", callback_data="txt_ramadan")],
            [InlineKeyboardButton("🕋 الحج والعمرة", callback_data="txt_hajj")],
            [InlineKeyboardButton("💰 الزكاة وحسابها", callback_data="txt_zakat")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "🕌 <b>العبادات</b>", kb)
        return
    if data == "prayer":
        text = await get_prayer()
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("القاهرة", callback_data="pt_Cairo_Egypt"),
             InlineKeyboardButton("مكة", callback_data="pt_Makkah_Saudi")],
            [InlineKeyboardButton("الرياض", callback_data="pt_Riyadh_Saudi"),
             InlineKeyboardButton("دبي", callback_data="pt_Dubai_UAE")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="ibadat_menu")],
        ])
        await edit_or_reply(update, text, kb)
        return
    if data.startswith("pt_"):
        p = data.split("_")
        text = await get_prayer(p[1], p[2] if len(p) > 2 else "Egypt")
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("القاهرة", callback_data="pt_Cairo_Egypt"),
             InlineKeyboardButton("مكة", callback_data="pt_Makkah_Saudi")],
            [InlineKeyboardButton("الرياض", callback_data="pt_Riyadh_Saudi"),
             InlineKeyboardButton("دبي", callback_data="pt_Dubai_UAE")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="ibadat_menu")],
        ])
        await edit_or_reply(update, text, kb)
        return
    if data in ("tasbih", "tasbih_plus", "tasbih_reset"):
        if data == "tasbih_plus":
            context.user_data["tasbih"] = context.user_data.get("tasbih", 0) + 1
        elif data == "tasbih_reset":
            context.user_data["tasbih"] = 0
        c = context.user_data.get("tasbih", 0)
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("➕ سَبِّح", callback_data="tasbih_plus"),
             InlineKeyboardButton("🔄 تصفير", callback_data="tasbih_reset")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="ibadat_menu")],
        ])
        await edit_or_reply(update, f"📿 <b>التسبيح</b>\n\nالعدد: <b>{c}</b>", kb)
        return
    if data == "qibla":
        await edit_or_reply(update, "🧭 <b>القبلة</b>\n\nhttps://qiblafinder.withgoogle.com", back_btn("ibadat_menu"))
        return

    # ===== الأذكار =====
    if data == "adhkar_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🌅 أذكار الصباح", callback_data="adh_morning")],
            [InlineKeyboardButton("🌙 أذكار المساء", callback_data="adh_evening")],
            [InlineKeyboardButton("🌸 أذكار النوم", callback_data="adh_sleep")],
            [InlineKeyboardButton("☀️ أذكار الاستيقاظ", callback_data="adh_wake")],
            [InlineKeyboardButton("🚗 أذكار السفر", callback_data="adh_travel")],
            [InlineKeyboardButton("🍽️ أذكار الطعام", callback_data="adh_food")],
            [InlineKeyboardButton("🕌 أذكار المسجد", callback_data="adh_masjid")],
            [InlineKeyboardButton("🤲 الأدعية", callback_data="adh_duas")],
            [InlineKeyboardButton("📿 وردي اليومي", callback_data="adh_wird")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "🤲 <b>الأذكار والدعاء</b>", kb)
        return
    if data.startswith("adh_"):
        key = data[4:]
        await edit_or_reply(update, ADHKAR.get(key, "—"), back_btn("adhkar_menu"))
        return

    # ===== المعرفة =====
    if data == "knowledge_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🕋 السيرة النبوية", callback_data="txt_seerah")],
            [InlineKeyboardButton("📚 قصص الأنبياء", callback_data="txt_prophets")],
            [InlineKeyboardButton("👥 قصص الصحابة", callback_data="txt_sahaba")],
            [InlineKeyboardButton("🌟 أسماء الله الحسنى", callback_data="txt_asma")],
            [InlineKeyboardButton("⭐ فضل الأعمال", callback_data="txt_fadl")],
            [InlineKeyboardButton("📅 حدث في مثل هذا اليوم", callback_data="txt_today")],
            [InlineKeyboardButton("📝 سؤال وجواب", callback_data="txt_qa")],
            [InlineKeyboardButton("🎯 مسابقة دينية", callback_data="quiz")],
            [InlineKeyboardButton("💡 معلومة إسلامية", callback_data="fact")],
            [InlineKeyboardButton("📖 فتاوى", callback_data="txt_fatwa")],
            [InlineKeyboardButton("⚖️ أحكام الطهارة", callback_data="txt_taharah")],
            [InlineKeyboardButton("🤝 آداب المسلم", callback_data="txt_adab")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "📚 <b>المعرفة الإسلامية</b>", kb)
        return
    if data == "quiz":
        context.user_data.update({"quiz_score": 0, "quiz_index": 0, "quiz_active": True})
        q = QUIZ[0]
        buttons = [[InlineKeyboardButton(o, callback_data=f"quiz_ans_{i}")] for i, o in enumerate(q["o"])]
        buttons.append([InlineKeyboardButton("🔙 إنهاء", callback_data="knowledge_menu")])
        await edit_or_reply(update, f"🎯 سؤال 1/{len(QUIZ)}\n\n{q['q']}", InlineKeyboardMarkup(buttons))
        return
    if data.startswith("quiz_ans_"):
        if not context.user_data.get("quiz_active"):
            await query.answer("انتهت", show_alert=True)
            return
        chosen = int(data.split("_")[2])
        idx = context.user_data.get("quiz_index", 0)
        q = QUIZ[idx]
        if chosen == q["a"]:
            context.user_data["quiz_score"] = context.user_data.get("quiz_score", 0) + 1
            await query.answer("✅")
        else:
            await query.answer(f"❌ {q['o'][q['a']]}", show_alert=True)
        nxt = idx + 1
        if nxt >= len(QUIZ):
            context.user_data["quiz_active"] = False
            score = context.user_data.get("quiz_score", 0)
            kb = InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 مرة أخرى", callback_data="quiz")],
                [InlineKeyboardButton("🔙 رجوع", callback_data="knowledge_menu")],
            ])
            await edit_or_reply(update, f"🏁 النتيجة: <b>{score}/{len(QUIZ)}</b>", kb)
            return
        context.user_data["quiz_index"] = nxt
        q = QUIZ[nxt]
        buttons = [[InlineKeyboardButton(o, callback_data=f"quiz_ans_{i}")] for i, o in enumerate(q["o"])]
        buttons.append([InlineKeyboardButton("🔙 إنهاء", callback_data="knowledge_menu")])
        await edit_or_reply(update, f"🎯 سؤال {nxt+1}/{len(QUIZ)}\n\n{q['q']}", InlineKeyboardMarkup(buttons))
        return
    if data == "fact":
        facts = ["أفضل الأعمال الصلاة على وقتها.", "الصدقة تطفئ غضب الرب.", "من صام رمضان إيمانًا واحتسابًا غفر له ما تقدم من ذنبه."]
        await edit_or_reply(update, f"💡 {random.choice(facts)}", back_btn("knowledge_menu"))
        return

    # ===== إضافي =====
    if data == "extra_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("❤️ ختمة القرآن", callback_data="txt_khatma")],
            [InlineKeyboardButton("⏰ تذكير بالأذكار", callback_data="txt_adhkar_rem")],
            [InlineKeyboardButton("🔔 تذكير بالصلاة", callback_data="txt_prayer_rem")],
            [InlineKeyboardButton("📊 إنجازاتي", callback_data="txt_achieve")],
            [InlineKeyboardButton("⭐ المفضلة", callback_data="txt_fav")],
            [InlineKeyboardButton("📝 ملاحظاتي", callback_data="txt_notes")],
            [InlineKeyboardButton("🎁 هدية اليوم", callback_data="gift")],
            [InlineKeyboardButton("📤 مشاركة ذكر", callback_data="txt_share")],
            [InlineKeyboardButton("📢 إذاعة إسلامية", callback_data="txt_radio")],
            [InlineKeyboardButton("🎧 إذاعة القرآن", callback_data="txt_quran_radio")],
            [InlineKeyboardButton("🎙️ محاضرات ودروس", callback_data="txt_lectures")],
            [InlineKeyboardButton("📹 مقاطع إسلامية", callback_data="txt_videos")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "🎁 <b>خدمات إضافية</b>", kb)
        return
    if data == "gift":
        gifts = ["تصدق ولو بالقليل", "اقرأ سورة الإخلاص ٣ مرات", "صلِّ على النبي ١٠ مرات", "استغفر الله ١٠٠ مرة"]
        await edit_or_reply(update, f"🎁 {random.choice(gifts)}", back_btn("extra_menu"))
        return

    # ===== النظام =====
    if data == "system_menu":
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("👤 حسابي", callback_data="account")],
            [InlineKeyboardButton("⚙️ الإعدادات", callback_data="txt_settings")],
            [InlineKeyboardButton("🌐 تغيير اللغة", callback_data="txt_lang")],
            [InlineKeyboardButton("🌙 الوضع الليلي", callback_data="txt_dark")],
            [InlineKeyboardButton("ℹ️ عن البوت", callback_data="txt_about")],
            [InlineKeyboardButton("⭐ تقييم البوت", callback_data="rate")],
            [InlineKeyboardButton("💬 اقتراحات", callback_data="suggest")],
            [InlineKeyboardButton("📞 تواصل مع المطور", callback_data="contact")],
            [InlineKeyboardButton("🆘 المساعدة", callback_data="txt_help")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="main_menu")],
        ])
        await edit_or_reply(update, "⚙️ <b>النظام</b>", kb)
        return
    if data == "rate":
        kb = InlineKeyboardMarkup(
            [[InlineKeyboardButton("⭐" * i, callback_data=f"rate_{i}")] for i in range(1, 6)]
            + [[InlineKeyboardButton("🔙 رجوع", callback_data="system_menu")]]
        )
        await edit_or_reply(update, "⭐ <b>قيّم البوت</b>\nاختر عدد النجوم:", kb)
        return
    if data.startswith("rate_"):
        stars = int(data.split("_")[1])
        save_rating(user.id, stars)
        try:
            await context.bot.send_message(ADMIN_ID, f"🌟 تقييم جديد\n👤 {user.full_name}\n🆔 <code>{user.id}</code>\n{'⭐'*stars} ({stars}/5)", parse_mode="HTML")
        except Exception:
            pass
        await edit_or_reply(update, "❤️ شكراً لك. تم تسجيل تقييمك.", back_btn("system_menu"))
        return
    if data in ("contact", "suggest"):
        context.user_data["waiting_message"] = True
        msg = "📞 اكتب رسالتك للمطور.\n/cancel للإلغاء" if data == "contact" else "💬 اكتب اقتراحك.\n/cancel للإلغاء"
        await edit_or_reply(update, msg, back_btn("system_menu"))
        return
    if data == "account":
        await edit_or_reply(update, f"👤 <b>حسابي</b>\n\n{user.full_name}\n<code>{user.id}</code>\n@{user.username or '-'}", back_btn("system_menu"))
        return

    # نصوص عامة من TEXTS
    if data.startswith("txt_"):
        key = data[4:]
        parent = "quran_menu"
        if key in ("bukhari", "muslim", "nawawi", "riyad", "hadith_search", "hadith_sharh"):
            parent = "sunnah_menu"
        elif key in ("adhan", "hijri", "ramadan", "hajj", "zakat"):
            parent = "ibadat_menu"
        elif key in ("seerah", "prophets", "sahaba", "asma", "fadl", "today", "qa", "fatwa", "taharah", "adab"):
            parent = "knowledge_menu"
        elif key in ("khatma", "adhkar_rem", "prayer_rem", "achieve", "fav", "notes", "share", "radio", "quran_radio", "lectures", "videos"):
            parent = "extra_menu"
        elif key in ("settings", "lang", "dark", "about", "help"):
            parent = "system_menu"
        await edit_or_reply(update, TEXTS.get(key, "—"), back_btn(parent))
        return

    await query.answer()

def main():
    init_db()
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", start))
    app.add_handler(CommandHandler("cancel", cancel))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("✅ البوت يعمل...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()


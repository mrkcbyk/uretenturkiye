"""
Üreten Türkiye: Gelenekten Geleceğe — Otomatik Ses Üretici (edge-tts)
Kullanım: python ses_uret.py
Seçili Ses: tr-TR-EmelNeural
Çıktı Klasörü: sesler/
"""

import asyncio
import os
import sys
import edge_tts

VOICE = "tr-TR-EmelNeural"
RATE = "-4%"   # 8-10 yaş grubu için anlaşılır, sıcak ve akıcı hız
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sesler")

# index.html içindeki tüm 74 ses anahtarı ve telaffuza uygun Türkçe metinler
SESLER = {
    # --- GİRİŞ & GENEL YÖNERGELER ---
    "giris_hosgeldin": "Ülkem Yanımda dersine hoş geldin! Bu hafta Tutum, Yatırım ve Türk Malları Haftası. Ülkemizin yedi bölgesindeki dünya lideri ürünlerimizi, köklü kültürel mirasımızı ve karada, havada, denizde, uzayda gurur duyduğumuz yerli ve milli teknolojilerimizi birlikte keşfedecek, kendi dijital sergi eserimizi boyayacağız!",
    "giris_ad": "Keşfe başlamak için adını yaz ve Keşfe Başla düğmesine dokun!",
    "info_tutum": "Tutum; suyumuzu, elektriğimizi, emeğimizi ve zamanımızı israf etmeden akıllıca kullanmaktır.",
    "info_yatirim": "Yatırım; geleceğimiz için fabrikalar, bilim merkezleri, uydular ve temiz enerji tesisleri kurmaktır.",
    "info_yerli": "Yerli ve Milli Üretim; fikri, tasarımı ve emeği Türkiye'ye ait ürünlerle dünyaya açılmaktır.",
    "b1_yonerge": "Birinci bölüm! Gerçekçi Türkiye haritamızda yedi bölgemiz ve parlayan değerlerimiz seni bekliyor. İstediğin şehre dokunup dünya lideri ürünlerimizi incele, sonra harita kâşifi görevindeki ipucuna göre doğru şehri haritada bul!",
    "b1_tamam": "Harika kâşif! Beş harita görevini de başarıyla tamamladın. Şimdi ikinci bölüme geçebilirsin!",
    "b2_yonerge": "İkinci bölüm! Önce üstteki üç kartı çevirerek yerli ve milli ne demek öğren. Ardından aşağıdaki köprü oyununda soldaki geleneksel mirasımızla sağdaki dünya liderliği başarısını eşleştirerek gelenekten geleceğe altın köprüler kur!",
    "b3_yonerge": "Üçüncü bölüm! Üç boyutlu milli teknoloji hangarına hoş geldin! Üstteki üç boyutlu modeli fareyle çevirerek inceleyebilirsin. Aşağıdaki gerçek fotoğraflı yerli teknoloji kartlarına dokunup neden önemli olduklarını dinle!",
    "b4_yonerge": "Dördüncü bölüm! Görev kontrol merkezindesin. Karşına gelen yerli ve milli aracın fotoğrafına bak. Bu araç karada mı, havada mı, denizde mi yoksa uzayda mı görev yapar? Doğru alana dokun veya fotoğrafı sürükle!",
    "b5_yonerge": "Beşinci bölüm! Dijital sergi boyama atölyesine hoş geldin! Soldan Togg, KAAN, İznik Çinisi veya Anadolu Bereket Sepeti çizimlerinden birini seç. Renk seçip parçalara dokunarak boya, istersen fırça ile kendi yıldızlarını çiz! Bitince eserini indirip sertifikana ekleyebilirsin.",
    "final_tebrik": "Tebrikler sevgili kâşif! Üreten Türkiye: Gelenekten Geleceğe yolculuğunu harika bir şekilde tamamladın. Ülkemizin hem köklü mirasını hem de parlak geleceğini dünyaya gururla tanıtan bir Ülkem Yanımda elçisisin!",

    # --- BÖLÜM 1: HARİTA GÖREVLERİ & 14 ŞEHİR/BÖLGE KARTI ---
    "gorev_m1": "Kuru incir üretimi ve ihracatında dünya birincisi olan şehrimiz Aydın'ı haritada bul ve tıkla!",
    "gorev_m2": "Fındık üretiminde ve iç fındık ihracatında dünya birincisi olan Karadeniz pinine, Ordu ve Giresun'a tıkla!",
    "gorev_m3": "Dünya rezervlerinin yaklaşık yüzde yetmiş üçüne sahip olduğumuz bor madenini, Marmara Bölgesindeki Balıkesir'de bul!",
    "gorev_m4": "Kuru kayısı ihracatında dünya birincisi olan Malatya'yı Doğu Anadolu'da bul ve tıkla!",
    "gorev_m5": "Dokuma halı ihracatında Çin'in altı katı satışla dünya birincisi olan Gaziantep'i haritada bul!",
    "harita_findik": "Ordu ve Giresun, Karadeniz Fındığı. Türkiye, fındık üretimi ve iç fındık ihracatında açık ara dünya birincisidir! Karadeniz'in yemyeşil yamaçlarında yetişen fındığımız, dünyanın dört bir yanındaki çikolata ve tatlılara lezzet katar.",
    "harita_cay": "Rize, Rize Çayı. Rize'nin bol yağışlı ve sisli dağlarında yetişen Türk çayı, sofralarımızın ve dost sohbetlerimizin vazgeçilmezidir. Doğal olarak kar altında dinlendiği için tertemiz yetişir!",
    "harita_dogalgaz": "Zonguldak Filyos, Karadeniz Doğalgazı. Fatih, Yavuz, Kanuni ve Abdülhamid Han adlı milli sondaj gemilerimiz Karadeniz'in derinliklerinde doğalgaz keşfetti ve Filyos'tan karaya ulaştırdı!",
    "harita_bor": "Balıkesir ve Bursa, Bor Madeni ve Bor Karbür. Türkiye, dünyadaki doğal bor rezervlerinin yaklaşık yüzde yetmiş üçüne sahip olarak üretim ve ihracatta dünya birincisidir! Bandırma Bor Karbür Tesisimizde bor, savunma sanayii için zırha dönüşüyor!",
    "harita_cini": "İznik Bursa, İznik Çinisi ve Ebru. Turkuaz ve lacivert lalelerle süslenen İznik çinileri, Osmanlı'dan günümüze camilerimizi ve saraylarımızı süsleyen eşsiz bir Türk sanat mirasıdır.",
    "harita_incir": "Aydın, Aydın Kuru İnciri. Aydın'ın güneşi ve bereketli rüzgârıyla olgunlaşan kuru incirde Türkiye hem üretimde hem de dünya ihracatında dünya birincisidir!",
    "harita_uzum": "Manisa ve İzmir, Çekirdeksiz Kuru Üzüm. Ege'nin altın sarısı sultani çekirdeksiz kuru üzümü, enerji deposu bir süper besindir. Türkiye çekirdeksiz kuru üzüm ihracatında dünya birincisidir!",
    "harita_mermer": "Afyon ve Denizli, Türk Mermeri, Feldspat ve Haşhaş. Afyonkarahisar ve Ege toprakları haşhaş tohumunda dünya birincisi, feldspat ve işlenmiş mermer traverten ihracatında dünyanın en büyük ilk iki üç tedarikçisi arasındadır!",
    "harita_bal": "Muğla ve Antalya, Anadolu Balı ve Ayva. Çam ve çiçek zengini ormanlarımız sayesinde Türkiye bal üretiminde Çin'in ardından dünya ikincisidir! Ayrıca ayva ve salatalık üretiminde de zirvede yer alırız.",
    "harita_keciboynuzu": "Mersin, Keçiboynuzu, yani Harnup. Akdeniz'in şifa kaynağı keçiboynuzu üretiminde Türkiye dünya birincisidir! Doğal pekmezi ve besleyici özü çocuklara güç verir.",
    "harita_bugday": "Konya ve Ankara, Buğday Unu, Bulgur ve Makarna. İç Anadolu Türkiye'nin tahıl ambarıdır! Ülkemiz buğday unu ve bulgur ihracatında dünya birincisi, makarna ihracatında ise İtalya'nın ardından dünya ikincisidir!",
    "harita_kiraz": "Akşehir ve Isparta, Kiraz ve Vişne. Türkiye, kiraz üretiminde dünya birincisi, vişne üretiminde ise dünya ikincisidir! Bereketli bahçelerimizden toplanan kirazlar pek çok ülkeye ulaşır.",
    "harita_kayisi": "Malatya, Malatya Kayısısı. Doğu Anadolu'nun güneşli incisi Malatya kayısısı ile Türkiye hem kayısı üretiminde hem de kuru kayısı ihracatında açık ara dünya birincisidir!",
    "harita_hali": "Gaziantep ve Şanlıurfa, Dokuma Halı ve Antep Fıstığı. Gaziantep başta olmak üzere Türkiye, sentetik elyaflı dokuma halı ihracatında en yakın rakibi Çin'in altı katından fazlasıyla dünya birincisidir! Antep fıstığında da dünya üretiminin yüzde yirmi yedi virgül yedisini karşılar!",

    # --- BÖLÜM 2: YERLİ & MİLLİ KARTLARI VE MİRAS KÖPRÜSÜ ---
    "kart_yerli": "Yerli üretim, kendi toprağımızda yetiştirilen veya ülkemizdeki fabrikalarda emeğimizle üretilen ürünlerdir. Fındığımız, kuru incirimiz ve halılarımız dünyaya buradan gider!",
    "kart_milli": "Milli teknoloji, sadece üretimi değil, fikri, yazılımı ve tüm tasarım hakları Türkiye'ye ait olan yüksek teknolojidir. Togg, KAAN ve Türksat 6A bunun en güzel örnekleridir!",
    "kart_gelenek": "Anadolu'nun bin yıllık dokumacılık, tarım ve sanat birikimini modern bilim ve mühendislikle birleştirince ortaya dünyaya örnek başarılar çıkar!",
    "kopru_hali": "Geleneksel halıcılık mirasımız modern fabrikalarla birleşti; Türkiye dokuma halı ihracatında açık ara dünya birincisi!",
    "kopru_bugday": "Anadolu'nun bereketli buğdayları sayesinde un ve bulgur ihracatında dünya birincisi, makarnada dünya ikincisiyiz!",
    "kopru_bor": "Dünya bor rezervlerinin yüzde yetmiş üçüne sahibiz. Bor Karbür tesisimizle madeni yüksek teknolojili zırha dönüştürüyoruz!",
    "kopru_tarim": "Türkiye tam yedi ana tarım ürününde dünya birincisi! Bahçelerimizden dünyaya sağlık ve lezzet gönderiyoruz.",
    "kopru_sanat": "Ebru ve İznik çinisi gibi geleneksel el sanatlarımız bugün modern Türk tasarımlarına ve mimarisine ilham veriyor!",

    # --- BÖLÜM 3: 3D TEKNOLOJİ HANGARI TANITIMLARI ---
    "tek_togg": "Togg T10X ve T10F. Türkiye'nin fikri ve sınai mülkiyet haklarına sahip olduğu doğuştan elektrikli akıllı otomobil projesidir. Neden önemli? Sıfır egzoz emisyonu ile doğayı korur; tasarımı, yazılımı ve markası tamamen Türkiye'ye aittir!",
    "tek_tren": "Milli Elektrikli Tren Seti. TÜRASAŞ tarafından ülkemizde üretilen, saatte yüz altmış ve iki yüz yirmi beş kilometre hıza ulaşabilen modern yerli trenlerdir. Neden önemli? Şehirler arası yolculukları hızlı, güvenli, sessiz ve tamamen yerli mühendislikle çevre dostu hâle getirir!",
    "tek_altay": "Altay Tankı. Modern teknolojiler ve yüksek koruma sistemleriyle geliştirilen yeni nesil milli ana muharebe tankımızdır. Neden önemli? Yüksek teknolojili yerli zırhı ve hassas kontrol sistemleriyle ülkemizin kara savunma gücünü temsil eder.",
    "tek_siper": "Siper, Hisar, Tayfun, Atmaca ve SOM. Ülkemizin gökyüzünü ve denizlerini koruyan uzun ve orta menzilli yerli hava savunma ve füze ailemizdir. Neden önemli? Türk mühendislerinin geliştirdiği hassas radarlar ve yazılımlarla vatan semalarını koruyan güçlü bir kalkan oluşturur.",
    "tek_bor_karbur": "Bor Karbür Tesisi. Dünyada yüzde yetmiş üç rezervle lider olduğumuz bor madenini yüksek katma değerli zırh malzemesine dönüştüren milli tesistir. Neden önemli? Ham madeni işleyerek elmastan sonra en sert malzemelerden biri olan bor karbür üretmemizi sağlar!",
    "tek_kaan": "KAAN Milli Muharip Uçak. TUSAŞ tarafından geliştirilen, beşinci nesil gelişmiş havacılık teknolojilerine sahip yerli ve milli uçağımızdır. Neden önemli? Dünyada beşinci nesil uçak üretebilen çok az ülke vardır! KAAN, Türk mühendisliğinin gökyüzündeki dev başarısıdır.",
    "tek_kizilelma": "Bayraktar Kızılelma. Türkiye'nin ilk jet motorlu insansız savaş uçağıdır; kısa pistli gemilere iniş ve kalkış yapabilme kabiliyetine sahiptir. Neden önemli? Yapay zekâ destekli uçuş bilgisayarlarıyla geleceğin havacılık teknolojilerine öncülük eder!",
    "tek_tb2": "Bayraktar TB2 ve Akıncı. Baykar tarafından geliştirilen ve dünyanın pek çok ülkesine ihraç edilen milli insansız hava araçlarımızdır. Neden önemli? Yüksek teknoloji ihracatımızla dünyaya Türk mühendisliğinin başarısını kanıtlamıştır!",
    "tek_anka3": "TUSAŞ ANKA-3. TUSAŞ tarafından geliştirilen, radara yakalanma olasılığı düşük özel delta uçan kanat tasarımlı insansız hava aracıdır. Neden önemli? Aerodinamik uçan kanat tasarımıyla çok ileri düzey havacılık mühendisliği başarısıdır.",
    "tek_hurjet": "TUSAŞ HÜRJET. Türkiye'nin ilk jet motorlu eğitim ve hafif taarruz uçağıdır; ses hızının üzerine çıkabilir. Neden önemli? Geleceğin Türk pilotları artık kendi ülkemizde tasarlanan modern milli jetlerle eğitim alacak!",
    "tek_atak": "ATAK ve GÖKBEY Helikopterleri. TUSAŞ üretimi T129 ATAK ve tamamen yerli tasarım T625 GÖKBEY genel maksat helikopterleridir. Neden önemli? GÖKBEY; ambulans, arama kurtarma ve ulaşım görevlerinde en zorlu dağ koşullarında bile uçabilir!",
    "tek_anadolu": "TCG Anadolu. Dünyanın ilk SİHA gemisi olarak nitelendirilen, yerli tersanelerimizde inşa edilen çok maksatlı dev gemimizdir. Neden önemli? Üzerinden insansız hava araçları kalkabilir ve afet durumlarında dev bir yüzer hastane görevi de görebilir!",
    "tek_sondaj": "Milli Sondaj Gemileri. Fatih, Yavuz, Kanuni ve Abdülhamid Han gemilerimiz denizlerin binlerce metre altında enerji arar. Neden önemli? Karadeniz'deki Sakarya Gaz Sahası'nı keşfederek evlerimize kendi milli doğalgazımızı ulaştırdılar!",
    "tek_uzay": "Türksat 6A, İMECE ve Göktürk. Türksat 6A tamamen yerli ve milli ilk haberleşme uydumuz; İMECE ve Göktürk ise uzaydan dünyayı izleyen yüksek çözünürlüklü keşif uydularımızdır. Neden önemli? Türkiye, kendi haberleşme uydusunu üretebilen dünyadaki sayılı ülkeler arasına girerek uzayda da söz sahibi oldu!",

    # --- BÖLÜM 4: KARADA, HAVADA, DENİZDE, UZAYDA GÖREV OYUNU ---
    "tekrar_dene": "Tekrar dene! Fotoğrafa dikkatlice bak, bu aracımız nerede hareket eder?",
    "soru_togg": "Togg T10X ve T10F. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_togg": "Harika! Togg T10X ve T10F, karada görev yapar. Togg, Türkiye'nin fikri ve sınai mülkiyetine sahip olduğu doğuştan elektrikli akıllı otomobilidir! Çevreci elektrik motoruyla yollarımızda sessizce ilerler.",
    "soru_kaan": "KAAN Milli Muharip Uçak. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_kaan": "Harika! KAAN Milli Muharip Uçak, havada görev yapar. KAAN, TUSAŞ'ın geliştirdiği beşinci nesil savaş uçağımızdır! Ülkemizi dünyada bu ileri havacılık teknolojisini üretebilen sayılı ülkeler arasına taşıdı.",
    "soru_anadolu": "TCG Anadolu. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_anadolu": "Harika! TCG Anadolu, denizde görev yapar. TCG Anadolu, dünyanın ilk SİHA gemisi olarak anılan milli gemimizdir! Denizlerde görev yapar, ayrıca afetlerde dev bir yüzer hastane olabilir.",
    "soru_turksat": "Türksat 6A. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_turksat": "Harika! Türksat 6A, uzayda görev yapar. Türksat 6A, tamamen yerli ve milli imkânlarla üretilen ilk haberleşme uydumuzdur! Uzayda otuz beş bin yedi yüz seksen altı kilometre yükseklikten televizyon ve iletişim sinyalleri taşır.",
    "soru_kizilelma": "Bayraktar Kızılelma. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_kizilelma": "Harika! Bayraktar Kızılelma, havada görev yapar. Bayraktar Kızılelma, Türkiye'nin ilk jet motorlu insansız savaş uçağıdır! Uçak gemilerine iniş ve kalkış yapabilme kabiliyetiyle havacılıkta çığır açmıştır.",
    "soru_tren": "Milli Elektrikli Tren Seti. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_tren": "Harika! Milli Elektrikli Tren Seti, karada görev yapar. TÜRASAŞ tarafından üretilen Milli Elektrikli Trenimiz saatte yüz altmış ve iki yüz yirmi beş kilometre hıza ulaşarak raylarda yerli ve konforlu ulaşım sağlar!",
    "soru_imece": "İMECE ve Göktürk Uyduları. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_imece": "Harika! İMECE ve Göktürk Uyduları, uzayda görev yapar. İMECE ve Göktürk uydularımız uzaydan çok yüksek çözünürlüklü görüntüler çekerek tarım, orman, afet takibi ve haritacılığa büyük destek verir!",
    "soru_sondaj": "Milli Sondaj Gemisi, Kanuni ve Abdülhamid Han. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_sondaj": "Harika! Milli Sondaj Gemisi, denizde görev yapar. Fatih, Yavuz, Kanuni ve Abdülhamid Han sondaj gemilerimiz Karadeniz'de kendi milli doğalgazımızı keşfedip ülkemizin enerji gücünü büyüttü!",
    "soru_atak": "ATAK ve GÖKBEY Helikopteri. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_atak": "Harika! ATAK ve GÖKBEY Helikopteri, havada görev yapar. TUSAŞ tarafından üretilen T129 ATAK ve T625 GÖKBEY helikopterlerimiz havacılıkta yüksek manevra gücü ve yerli mühendisliğin gururudur!",
    "soru_altay": "Altay Tankı. Bu yerli ve milli teknolojimiz karada mı, havada mı, denizde mi, yoksa uzayda mı görev yapar?",
    "bilgi_altay": "Harika! Altay Tankı, karada görev yapar. Altay, yeni nesil milli ana muharebe tankımızdır! Gelişmiş koruma sistemleri ve yerli mühendislik çözümleriyle karada üstün performans sunar.",
}


async def uret_tek(sem: asyncio.Semaphore, idx: int, total: int, key: str, text: str, force: bool):
    out_path = os.path.join(OUT_DIR, f"{key}.mp3")
    if not force and os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        print(f"[{idx:02d}/{total}] ATLANDI (mevcut): sesler/{key}.mp3")
        return True

    async with sem:
        for attempt in range(1, 4):
            try:
                comm = edge_tts.Communicate(text=text, voice=VOICE, rate=RATE)
                await comm.save(out_path)
                sz = os.path.getsize(out_path)
                print(f"[{idx:02d}/{total}] OLUSTURULDU: sesler/{key}.mp3 ({sz:,} bayt)")
                return True
            except Exception as e:
                if os.path.exists(out_path) and os.path.getsize(out_path) == 0:
                    try:
                        os.remove(out_path)
                    except OSError:
                        pass
                if attempt == 3:
                    print(f"[{idx:02d}/{total}] HATA ({key}): {e}")
                    return False
                await asyncio.sleep(1.2 * attempt)


async def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    force = "--force" in sys.argv
    total = len(SESLER)
    print(f"Ses: {VOICE} | Hiz: {RATE} | Toplam: {total} dosya")
    print(f"Hedef klasor: {OUT_DIR}\n")

    sem = asyncio.Semaphore(5)
    tasks = [
        uret_tek(sem, i, total, key, text, force)
        for i, (key, text) in enumerate(SESLER.items(), start=1)
    ]
    results = await asyncio.gather(*tasks)
    ok = sum(1 for r in results if r)
    print(f"\nTAMAMLANDI: {ok}/{total} ses dosyasi hazir!")


if __name__ == "__main__":
    asyncio.run(main())

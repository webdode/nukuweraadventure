#!/usr/bin/env python3
"""Generate /swing/, /cycling/, /trekking/ pages for Cave Tubing Ubud Bali."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://www.nukuwera.com"
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4c-1-1.6-1.5-3.3-1.5-5.2C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 7 2.9 1.9 1.9 2.9 4.3 2.9 7 0 5.4-4.4 9.7-9.9 9.7zm8.4-18.1C18.2 1.5 15.2.3 12 .3 5.5.3.2 5.6.2 12.1c0 2.1.5 4.1 1.6 5.9L.1 24l6.1-1.6c1.7.9 3.7 1.4 5.7 1.4 6.5 0 11.8-5.3 11.8-11.8 0-3.1-1.2-6.1-3.4-8.3z"/></svg>'
MAIL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>'

ICONS = {
    "view": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20l6-9 4 5 3-4 5 8z"/><circle cx="17" cy="6" r="2"/></svg>',
    "crew": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h3l2-3h6l2 3h3v13H4z"/><circle cx="12" cy="13" r="4"/></svg>',
    "combo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M2 18c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M12 2v6"/></svg>',
    "guide": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/></svg>',
    "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22V12"/><path d="M12 12C12 7 8 4 3 4c0 5 4 8 9 8z"/><path d="M12 12c0-5 4-8 9-8 0 5-4 8-9 8z"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7v10H3z"/><path d="M9 21v-6h6v6"/></svg>',
    "group": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20a6 6 0 0 1 12 0M14 20a4.5 4.5 0 0 1 7 0"/></svg>',
    "water": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2s6 7 6 12a6 6 0 0 1-12 0c0-5 6-12 6-12z"/></svg>',
    "walk": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="13" cy="4" r="2"/><path d="M10 22l2-7 3 3v6M8 12l3-4 4 2 2 4M10 8 7 13"/></svg>',
}

CARDS = {
    "tubing": dict(href="../#experience", img="cave-tubing-river-canyon-rapids.webp", w=480, h=640,
                   alt="Cave Tubing Ubud Bali through the jungle canyon river in Tegallalang",
                   price="🔒 Online Rate", t_key="act.tubing", t="Cave Tubing (15 Caves)",
                   d_key="act.tubingD", d="Float through 15 historic Japanese caves — lunch included.",
                   m_key="act.moreT", m="Explore Cave Tubing →"),
    "swing": dict(href="../swing/", img="swing-red-dress-ubud.webp", w=701, h=876,
                  alt="Jungle View Swing over the Tegallalang valley in Ubud Bali",
                  price="IDR 290K", t_key="act.swing", t="Jungle View Swing",
                  d_key="act.swingD", d="Dare your adrenaline on the high swing that overlooks the jungle valley.",
                  m_key="act.more", m="Explore Swing →"),
    "cycling": dict(href="../cycling/", img="cycling-tegallalang-village.webp", w=488, h=884,
                    alt="Group village cycling through Tegallalang rice fields with local guides",
                    price="IDR 650K", t_key="act.cycling", t="Village Cycling",
                    d_key="act.cyclingD", d="Ride with your group and our cycling guides through the beauty of Tegallalang village.",
                    m_key="act.more2", m="Explore Cycling →"),
    "trekking": dict(href="../trekking/", img="trekking-rice-terrace-walk.webp", w=524, h=692,
                     alt="Village trekking along rice terrace paths in Tegallalang Bali",
                     price="IDR 400K", t_key="act.trekking", t="Village Trekking",
                     d_key="act.trekkingD", d="Walk the rice field paths and enjoy the village's fresh air &amp; water.",
                     m_key="act.more3", m="Explore Trekking →"),
}

PAGES = [
    dict(
        slug="swing", nav="swing",
        price=290000, price_k="290K",
        price_dom=300000, price_dom_k="300K",
        combo_for=850000, combo_for_k="850K",
        combo_dom=550000, combo_dom_k="550K",
        combo_name="Swing + Cave Tubing", combo_name_id="Swing + Cave Tubing",
        cancel_note=False,
        name="Jungle View Swing", name_id="Jungle View Swing",
        title="Bali Jungle Swing Ubud — Cave Tubing Ubud Bali | Publish Rate",
        title_id="Bali Jungle Swing Ubud — Cave Tubing Ubud Bali | Publish Rate",
        desc="Dare your adrenaline on the Jungle View Swing in Tegallalang near Ubud — a high swing overlooking the lush jungle valley. Publish rate IDR 290K Foreigner / IDR 300K Domestic (KTP or KITAS required). Combo Swing + Cave Tubing available.",
        keywords="bali swing, jungle swing ubud, tegallalang swing, bali jungle swing price, cave tubing ubud bali swing, ubud swing valley view, ayunan bali tegallalang",
        og="swing-jungle-valley-bali.webp",
        hero_main=("swing-jungle-valley-bali.webp", 768, 960, "Guest in red flying dress on the Jungle View Swing above the Tegallalang valley"),
        hero_inset=("swing-mirror-pond-bali.webp", 360, 318, "Bali swing reflected in the infinity pond in Tegallalang Ubud"),
        en=dict(
            eyebrow="Bali Swing · Cave Tubing Ubud Bali",
            h1="<em>Jungle View Swing</em> — Tegallalang, Ubud",
            lead="Dare your adrenaline on the high swing that overlooks the valley. Fly above the tropical jungle of Tegallalang and capture the most iconic Bali photo of your trip.",
            h2="Fly high above the <span>Tegallalang jungle</span>",
            p1="Our Jungle View Swing sits on the edge of the green valley in Sapat, Tegallalang — the same peaceful spot as our famous cave tubing. Take a seat, feel the breeze and swing out over the treetops with an endless view of the Bali jungle.",
            p2="It's the perfect add-on before or after your 35-minute cave tubing adventure, and a favourite for couples, friends and solo travellers looking for that dreamy Bali swing photo.",
            f=[("view", "Valley View", "Swing out over the treetops of the jungle valley."),
               ("crew", "Assisted by Our Crew", "Our staff help you on and off the swing safely."),
               ("camera", "Iconic Photos", "One of the most photogenic spots in Tegallalang."),
               ("combo", "Swing + Tubing Combo", "IDR 850K Foreigner / IDR 550K Domestic (KTP/KITAS).")],
            gal_title="Moments on the <span>Jungle Swing</span>",
            faq=[("How much is the Jungle View Swing?", "The official publish rate is IDR 290.000 / person for Foreigner guests and IDR 300.000 / person for Domestic / Local guests (valid original KTP or KITAS required upon check-in). Combo Swing + Cave Tubing is IDR 850.000 Foreigner / IDR 550.000 Domestic."),
                 ("Can I combine the swing with cave tubing?", "Yes! The swing is in the same area as our cave tubing in Sapat, Tegallalang. Choose the Swing + Cave Tubing combo right in the booking form on this page."),
                 ("What is required for Domestic / Local rates?", "Guests booking Domestic / Local rates must show a valid original KTP or KITAS upon check-in at the venue.")],
        ),
        id=dict(
            eyebrow="Bali Swing · Cave Tubing Ubud Bali",
            h1="<em>Jungle View Swing</em> — Tegallalang, Ubud",
            lead="Uji adrenalinmu di ayunan tinggi yang menghadap lembah. Terbang di atas hutan tropis Tegallalang dan abadikan foto Bali paling ikonik dalam perjalananmu.",
            h2="Terbang tinggi di atas <span>hutan Tegallalang</span>",
            p1="Jungle View Swing kami berada di tepi lembah hijau di Sapat, Tegallalang — lokasi yang sama dengan cave tubing kami yang terkenal. Duduk, rasakan semilir angin, dan berayun melewati pucuk pepohonan dengan pemandangan hutan Bali tanpa batas.",
            p2="Cocok sebagai tambahan sebelum atau sesudah petualangan cave tubing 35 menit, dan jadi favorit pasangan, teman, maupun solo traveler yang ingin foto ayunan Bali impian.",
            f=[("Pemandangan Lembah", "Berayun di atas pucuk pepohonan lembah hutan."),
               ("Didampingi Kru Kami", "Staf kami membantu naik dan turun ayunan dengan aman."),
               ("Foto Ikonik", "Salah satu spot paling fotogenik di Tegallalang."),
               ("Combo Swing + Tubing", "IDR 850K Foreigner / IDR 550K Domestik (KTP/KITAS).")],
            gal_title="Momen di <span>Jungle Swing</span>",
            faq=[("Berapa harga Jungle View Swing?", "Harga publish resmi IDR 290.000 / orang untuk Foreigner dan IDR 300.000 / orang untuk Domestik / Lokal (wajib menunjukkan KTP atau KITAS asli saat check-in). Paket combo Swing + Cave Tubing IDR 850.000 Foreigner / IDR 550.000 Domestik."),
                 ("Bisakah digabung dengan cave tubing?", "Bisa! Ayunan berada di area yang sama dengan cave tubing kami di Sapat, Tegallalang. Pilih paket combo Swing + Cave Tubing langsung di formulir booking halaman ini."),
                 ("Apa syarat harga Domestik / Lokal?", "Tamu yang memesan harga Domestik / Lokal wajib menunjukkan KTP atau KITAS asli yang masih berlaku saat registrasi di lokasi.")],
        ),
        gallery=[("swing-jungle-valley-bali.webp", 768, 960, "Flying dress moment on the Jungle View Swing"),
                 ("swing-white-dress-tegallalang.webp", 360, 480, "White dress swing over the Tegallalang jungle"),
                 ("swing-sky-high-bali.webp", 360, 316, "Swinging high into the Bali sky"),
                 ("swing-mirror-pond-bali.webp", 360, 318, "Swing reflection in the infinity pond")],
        others=["tubing", "cycling", "trekking"],
    ),
    dict(
        slug="cycling", nav="cycling",
        price=650000, price_k="650K",
        price_dom=500000, price_dom_k="500K",
        combo_for=1200000, combo_for_k="1.200K",
        combo_dom=750000, combo_dom_k="750K",
        combo_name="Cycling + Cave Tubing", combo_name_id="Cycling + Cave Tubing",
        cancel_note=True,
        name="Village Cycling", name_id="Village Cycling (Bersepeda Desa)",
        title="Tegallalang Village Cycling Tour — Cave Tubing Ubud Bali | Publish Rate",
        title_id="Tur Bersepeda Desa Tegallalang — Cave Tubing Ubud Bali | Publish Rate",
        desc="Do a village cycling tour with your group in Tegallalang, Ubud. Publish rate IDR 650K Foreigner / IDR 500K Domestic (KTP or KITAS required). Combo Cycling + Cave Tubing available.",
        keywords="tegallalang cycling, ubud village cycling tour, bali cycling rice field, cave tubing ubud bali cycling, bersepeda tegallalang, ubud bike tour village",
        og="cycling-rice-field-palms.webp",
        hero_main=("cycling-tegallalang-village.webp", 488, 884, "Group cycling through Tegallalang rice fields with local cycling guides"),
        hero_inset=("cycling-rice-field-palms.webp", 1000, 1250, "Coconut palms and rice fields in Tegallalang village"),
        en=dict(
            eyebrow="Village Cycling · Cave Tubing Ubud Bali",
            h1="<em>Village Cycling</em> — Tegallalang, Ubud",
            lead="Do a village cycling with your group — our cycling guides will accompany you to show the beauty of Tegallalang village: rice fields, coconut palms and authentic Balinese daily life.",
            h2="Discover <span>Tegallalang village</span> by bike",
            p1="Leave the busy roads behind and pedal through quiet village lanes, rice fields and swaying coconut palms in Tegallalang. Our local cycling guides ride with your group the whole way and share stories about the village and Balinese traditions.",
            p2="A relaxed and fun way to see the real countryside of Ubud — great for friends, families and groups, and easy to combine with our 35-minute cave tubing on the same day.",
            f=[("guide", "Local Cycling Guides", "Our guides accompany your group all the way."),
               ("leaf", "Rice Fields &amp; Palms", "Scenic paths through Tegallalang's countryside."),
               ("home", "Village Life", "See authentic Balinese village life up close."),
               ("combo", "Cycling + Tubing Combo", "IDR 1.200K Foreigner / IDR 750K Domestic (KTP/KITAS).")],
            gal_title="Moments from <span>Village Cycling</span>",
            faq=[("How much is the village cycling tour?", "The official publish rate is IDR 650.000 / person for Foreigner guests and IDR 500.000 / person for Domestic / Local guests (valid original KTP or KITAS required upon check-in). Combo Cycling + Cave Tubing is IDR 1.200.000 Foreigner / IDR 750.000 Domestic."),
                 ("What is the cancellation policy for cycling?", "Please note that a cancellation fee will be charged if a Village Cycling booking is canceled on the day of the activity."),
                 ("What is required for Domestic / Local rates?", "Guests booking Domestic / Local rates must show a valid original KTP or KITAS upon check-in at the venue.")],
        ),
        id=dict(
            eyebrow="Village Cycling · Cave Tubing Ubud Bali",
            h1="<em>Bersepeda Desa</em> — Tegallalang, Ubud",
            lead="Bersepeda keliling desa bersama rombonganmu — pemandu sepeda kami akan menemani dan menunjukkan keindahan Desa Tegallalang: sawah, pohon kelapa, dan kehidupan sehari-hari khas Bali.",
            h2="Jelajahi <span>Desa Tegallalang</span> dengan sepeda",
            p1="Tinggalkan jalan raya yang ramai dan kayuh sepedamu melewati jalan desa yang tenang, hamparan sawah, dan pohon kelapa yang melambai di Tegallalang. Pemandu lokal kami bersepeda bersama rombonganmu sepanjang rute sambil bercerita tentang desa dan tradisi Bali.",
            p2="Cara santai dan seru menikmati pedesaan asli Ubud — cocok untuk teman, keluarga, dan rombongan, serta mudah digabung dengan cave tubing 35 menit di hari yang sama.",
            f=[("Pemandu Sepeda Lokal", "Pemandu kami menemani rombonganmu sepanjang rute."),
               ("Sawah & Pohon Kelapa", "Jalur indah melewati pedesaan Tegallalang."),
               ("Kehidupan Desa", "Lihat langsung kehidupan desa Bali yang autentik."),
               ("Combo Cycling + Tubing", "IDR 1.200K Foreigner / IDR 750K Domestik (KTP/KITAS).")],
            gal_title="Momen <span>Bersepeda Desa</span>",
            faq=[("Berapa harga tur bersepeda desa?", "Harga publish resmi IDR 650.000 / orang untuk Foreigner dan IDR 500.000 / orang untuk Domestik / Lokal (wajib menunjukkan KTP atau KITAS asli saat check-in). Paket combo Cycling + Cave Tubing IDR 1.200.000 Foreigner / IDR 750.000 Domestik."),
                 ("Bagaimana kebijakan pembatalan untuk cycling?", "Mohon diperhatikan bahwa pembatalan di hari yang sama (on the day) untuk booking Village Cycling akan dikenakan biaya pembatalan."),
                 ("Apa syarat harga Domestik / Lokal?", "Tamu yang memesan harga Domestik / Lokal wajib menunjukkan KTP atau KITAS asli yang masih berlaku saat registrasi di lokasi.")],
        ),
        gallery=[("cycling-tegallalang-village.webp", 488, 884, "Cycling with our guides through Tegallalang village"),
                 ("cycling-rice-field-palms.webp", 1000, 1250, "Rice fields and coconut palms along the cycling route"),
                 ("gallery-09-valley-view-resto.webp", 640, 640, "Pandawa Ubud Cafe — rest stop with valley view")],
        others=["tubing", "swing", "trekking"],
    ),
    dict(
        slug="trekking", nav="trekking",
        price=400000, price_k="400K",
        price_dom=300000, price_dom_k="300K",
        combo_for=900000, combo_for_k="900K",
        combo_dom=550000, combo_dom_k="550K",
        combo_name="Trekking + Cave Tubing", combo_name_id="Trekking + Cave Tubing",
        cancel_note=True,
        name="Village Trekking", name_id="Village Trekking (Jalan Kaki Desa)",
        title="Tegallalang Village Trekking — Cave Tubing Ubud Bali | Publish Rate",
        title_id="Trekking Desa Tegallalang — Cave Tubing Ubud Bali | Publish Rate",
        desc="Train your feet muscles with our village trekking in Tegallalang, Ubud — walk along rice field paths while enjoying fresh village air & water. Publish rate IDR 400K Foreigner / IDR 300K Domestic (KTP or KITAS required). Combo Trekking + Cave Tubing available.",
        keywords="tegallalang trekking, ubud rice field walk, bali village trekking, rice terrace trekking tegallalang, cave tubing ubud bali trekking, trekking sawah ubud",
        og="trekking-rice-terrace-walk.webp",
        hero_main=("trekking-rice-terrace-walk.webp", 524, 692, "Travelers trekking along the rice terrace path in Tegallalang village"),
        hero_inset=("trekking-village-garden-path.webp", 640, 640, "Garden path and bamboo hut in Tegallalang Ubud"),
        en=dict(
            eyebrow="Village Trekking · Cave Tubing Ubud Bali",
            h1="<em>Village Trekking</em> — Tegallalang Rice Fields",
            lead="Train your feet muscles with our village trekking activity, while enjoying the village's fresh air &amp; water along the green rice field paths of Tegallalang.",
            h2="Walk the <span>rice field trails</span> of Tegallalang",
            p1="Follow narrow paths between emerald rice fields, pass small irrigation streams and breathe in the fresh air of Tegallalang. We'll show you the quiet corners of the village that most visitors never see.",
            p2="A peaceful, active way to explore the countryside near Ubud — perfect before or after your 35-minute cave tubing adventure.",
            f=[("walk", "Rice Field Paths", "Walk between green rice fields and village gardens."),
               ("water", "Fresh Air &amp; Water", "Enjoy the village's clean air and natural water."),
               ("guide", "Local Insight", "Discover hidden corners of Tegallalang with us."),
               ("combo", "Trekking + Tubing Combo", "IDR 900K Foreigner / IDR 550K Domestic (KTP/KITAS).")],
            gal_title="Moments from <span>Village Trekking</span>",
            faq=[("How much is the village trekking?", "The official publish rate is IDR 400.000 / person for Foreigner guests and IDR 300.000 / person for Domestic / Local guests (valid original KTP or KITAS required upon check-in). Combo Trekking + Cave Tubing is IDR 900.000 Foreigner / IDR 550.000 Domestic."),
                 ("What is the cancellation policy for trekking?", "Please note that a cancellation fee will be charged if a Village Trekking booking is canceled on the day of the activity."),
                 ("What is required for Domestic / Local rates?", "Guests booking Domestic / Local rates must show a valid original KTP or KITAS upon check-in at the venue.")],
        ),
        id=dict(
            eyebrow="Village Trekking · Cave Tubing Ubud Bali",
            h1="<em>Trekking Desa</em> — Sawah Tegallalang",
            lead="Latih otot kakimu dengan aktivitas trekking desa kami, sambil menikmati udara & air desa yang segar di sepanjang pematang sawah hijau Tegallalang.",
            h2="Susuri <span>jalur sawah</span> Tegallalang",
            p1="Ikuti jalan setapak di antara hamparan sawah hijau, lewati aliran irigasi kecil, dan hirup udara segar Tegallalang. Kami akan menunjukkan sudut-sudut desa yang tenang yang jarang dikunjungi wisatawan.",
            p2="Cara yang damai dan aktif untuk menjelajahi pedesaan dekat Ubud — pas sebelum atau sesudah petualangan cave tubing 35 menit.",
            f=[("Jalur Sawah", "Berjalan di antara sawah hijau dan kebun desa."),
               ("Udara & Air Segar", "Nikmati udara bersih dan air alami desa."),
               ("Wawasan Lokal", "Temukan sudut tersembunyi Tegallalang bersama kami."),
               ("Combo Trekking + Tubing", "IDR 900K Foreigner / IDR 550K Domestik (KTP/KITAS).")],
            gal_title="Momen <span>Trekking Desa</span>",
            faq=[("Berapa harga trekking desa?", "Harga publish resmi IDR 400.000 / orang untuk Foreigner dan IDR 300.000 / orang untuk Domestik / Lokal (wajib menunjukkan KTP atau KITAS asli saat check-in). Paket combo Trekking + Cave Tubing IDR 900.000 Foreigner / IDR 550.000 Domestik."),
                 ("Bagaimana kebijakan pembatalan untuk trekking?", "Mohon diperhatikan bahwa pembatalan di hari yang sama (on the day) untuk booking Village Trekking akan dikenakan biaya pembatalan."),
                 ("Apa syarat harga Domestik / Lokal?", "Tamu yang memesan harga Domestik / Lokal wajib menunjukkan KTP atau KITAS asli yang masih berlaku saat registrasi di lokasi.")],
        ),
        gallery=[("trekking-rice-terrace-walk.webp", 524, 692, "Trekking along the rice terraces of Tegallalang"),
                 ("trekking-village-garden-path.webp", 640, 640, "Village garden path in Tegallalang Ubud"),
                 ("cycling-rice-field-palms.webp", 1000, 1250, "Coconut palms and rice fields in Tegallalang")],
        others=["tubing", "swing", "cycling"],
    ),
]


def header(active):
    def li(key, href, label, nav):
        cls = ' class="active"' if nav == active else ""
        return f'        <li><a href="{href}"{cls} data-i18n="{key}">{label}</a></li>'
    links = "\n".join([
        li("nav.tubing", "../", "Cave Tubing", "tubing"),
        li("nav.swing", "../swing/", "Swing", "swing"),
        li("nav.cycling", "../cycling/", "Cycling", "cycling"),
        li("nav.trekking", "../trekking/", "Trekking", "trekking"),
        li("nav.prices", "#booking", "Prices", "prices"),
        li("nav.gallery", "#gallery", "Gallery", "gallery"),
        li("nav.blog", "../blog/", "Blog", "blog"),
        '        <li><a href="#faq">FAQ</a></li>',
        '        <li class="nav-mobile-cta"><a href="#booking" class="btn btn-primary btn-block" data-i18n="nav.book">Book Now</a></li>',
    ])
    return f'''  <header class="site-header" id="header">
    <nav class="container nav" aria-label="Main navigation">
      <a href="../" class="brand" aria-label="Cave Tubing Ubud Bali home">
        <img src="../assets/img/logo.webp?v=2" alt="Cave Tubing Ubud Bali logo" width="46" height="46" />
        <span class="brand-text">
          <strong>Cave Tubing Ubud Bali</strong>
          <span>Sapat · Tegallalang</span>
        </span>
      </a>

      <ul class="nav-links" id="navLinks">
{links}
      </ul>

      <div class="nav-actions">
        <div class="lang-switch" role="group" aria-label="Language">
          <button type="button" data-lang="en" class="active" aria-pressed="true">EN</button>
          <button type="button" data-lang="id" aria-pressed="false">ID</button>
        </div>
        <a href="#booking" class="btn btn-primary" data-i18n="nav.book">Book Now</a>
        <button type="button" class="menu-toggle" id="menuToggle" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks">
          <svg class="ico-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
          <svg class="ico-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6l-12 12"/></svg>
        </button>
      </div>
    </nav>
  </header>'''


def footer():
    return f'''  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a href="../" class="brand">
            <img src="../assets/img/logo.webp?v=2" alt="Cave Tubing Ubud Bali logo" width="46" height="46" />
            <span class="brand-text"><strong>Cave Tubing Ubud Bali</strong><span>Sapat · Tegallalang</span></span>
          </a>
          <p data-i18n="ft.about">Cave tubing through 15 historic Japanese caves, jungle swing, village cycling &amp; trekking, plus Pandawa Ubud Cafe in Sapat, Tegallalang near Ubud.</p>
          <p data-i18n="ft.partner" style="font-size:.82rem;opacity:.8">Independent online booking &amp; tour partner for Cave Tubing and adventure activities in Sapat, Tegallalang, Ubud, Bali.</p>
        </div>
        <div>
          <h4 data-i18n="ft.explore">Activities</h4>
          <ul>
            <li><a href="../#experience" data-i18n="act.tubing">Cave Tubing (15 Caves)</a></li>
            <li><a href="../swing/" data-i18n="act.swing">Jungle View Swing</a></li>
            <li><a href="../cycling/" data-i18n="act.cycling">Village Cycling</a></li>
            <li><a href="../trekking/" data-i18n="act.trekking">Village Trekking</a></li>
          </ul>
        </div>
        <div>
          <h4 data-i18n="ft.info">Info</h4>
          <ul>
            <li><a href="../#packages" data-i18n="nav.prices">Prices</a></li>
            <li><a href="../blog/" data-i18n="nav.blog">Blog</a></li>
            <li><a href="../#location" data-i18n="nav.location">Location</a></li>
            <li><a href="#faq">FAQ</a></li>
            <li><a href="#booking" data-i18n="nav.book">Book Now</a></li>
          </ul>
        </div>
        <div>
          <h4 data-i18n="ft.contact">Contact</h4>
          <ul>
            <li><a href="https://wa.me/6285156611770" target="_blank" rel="noopener" class="js-wa">WhatsApp +62 851-5661-1770</a></li>
            <li><a href="mailto:gatotmananta@gmail.com">gatotmananta@gmail.com</a></li>
            <li><a href="https://goo.gl/maps/nNQYxbjagBYTRiNw6" target="_blank" rel="noopener">Jl. Raya Sapat, Tegallalang, Gianyar, Bali 80561</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© <span id="year">2026</span> Cave Tubing Ubud Bali. All rights reserved.</span>
        <span>Sapat · Tegallalang · Ubud · Bali · Web Design by <a href="https://www.dewasite.com/" target="_blank" rel="noopener nofollow">Dewasite</a></span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/6285156611770" class="wa-float js-wa" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    {WA_SVG}
  </a>'''


def card(key):
    c = CARDS[key]
    return f'''          <a class="act-card reveal" href="{c["href"]}">
            <div class="act-img">
              <img src="../assets/img/{c["img"]}" alt="{c["alt"]}" width="{c["w"]}" height="{c["h"]}" loading="lazy" />
              <span class="act-price">{c["price"]}<small data-i18n="per.person">/ person</small></span>
            </div>
            <div class="act-body">
              <h3 data-i18n="{c["t_key"]}">{c["t"]}</h3>
              <p data-i18n="{c["d_key"]}">{c["d"]}</p>
              <span class="act-link" data-i18n="{c["m_key"]}">{c["m"]}</span>
            </div>
          </a>'''


def strip_html(t):
    import re
    return re.sub(r"<[^>]+>", "", t).replace("&amp;", "&")


def build(pg):
    en, idd, slug = pg["en"], pg["id"], pg["slug"]
    url = f"{DOMAIN}/{slug}/"
    # i18n dictionary for this page
    page_id = {
        "pg.eyebrow": idd["eyebrow"], "pg.h1": idd["h1"], "pg.lead": idd["lead"],
        "pg.priceFor": "Foreigner (Publish Rate)", "pg.priceDom": "Domestik / Lokal (KTP / KITAS)",
        "pg.ktpNote": "⚠️ Khusus harga Domestik / Lokal, wajib menunjukkan KTP atau KITAS asli saat registrasi di lokasi.",
        "pg.cta1": "Booking via WhatsApp", "pg.cta2": "Lihat Cave Tubing",
        "pg.h2": idd["h2"], "pg.p1": idd["p1"], "pg.p2": idd["p2"],
        "bc.title": f"Booking {pg['name_id']}",
        "bc.note": "Harga publish per orang. Pilih Foreigner atau Domestik (wajib KTP / KITAS).",
        "bc.optSingle": pg["name_id"],
        "bc.optCombo": f"Combo: {pg['combo_name_id']}",
        "pg.galEyebrow": "Galeri", "pg.galTitle": idd["gal_title"], "pg.galSub": "Klik foto untuk memperbesar.",
        "oa.eyebrow": "Aktivitas Lainnya", "oa.title": "Lengkapi harimu di <span>Tegallalang Ubud</span>",
        "oa.sub": "Semua aktivitas berada di lembah hijau yang sama di Sapat, Tegallalang.",
        "faq.titleP": "Perlu <span>diketahui</span>",
        "crumb.home": "Beranda",
    }
    for i, (t, d) in enumerate(idd["f"], 1):
        page_id[f"pf{i}.t"] = t
        page_id[f"pf{i}.d"] = d
    for i, (q, a) in enumerate(idd["faq"], 1):
        page_id[f"pq{i}"] = q
        page_id[f"pa{i}"] = a

    features = "\n".join(
        f'''            <div class="feature">
              <div class="ico">{ICONS[ic]}</div>
              <div><h4 data-i18n="pf{i}.t">{t}</h4><p data-i18n="pf{i}.d">{d}</p></div>
            </div>''' for i, (ic, t, d) in enumerate(en["f"], 1))

    gallery = "\n".join(
        f'          <button class="g-item" type="button"><img src="../assets/img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy" /><span>{alt}</span></button>'
        for f, w, h, alt in pg["gallery"])

    faq_html = "\n".join(
        f'          <details class="faq-item reveal"{" open" if i == 1 else ""}><summary data-i18n="pq{i}">{q}</summary><p data-i18n="pa{i}">{a}</p></details>'
        for i, (q, a) in enumerate(en["faq"], 1))

    others = "\n".join(card(k) for k in pg["others"])
    hm, hi = pg["hero_main"], pg["hero_inset"]

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "TouristTrip",
                "@id": f"{url}#trip",
                "name": f"{pg['name']} — Cave Tubing Ubud Bali",
                "description": pg["desc"],
                "url": url,
                "image": [f"{DOMAIN}/assets/img/{hm[0]}", f"{DOMAIN}/assets/img/{hi[0]}"],
                "touristType": ["Couples", "Families", "Friends", "Groups"],
                "provider": {"@id": f"{DOMAIN}/#business"},
                "offers": [
                    {
                        "@type": "Offer", "name": f"{pg['name']} — Foreigner Publish Rate",
                        "price": str(pg["price"]), "priceCurrency": "IDR",
                        "availability": "https://schema.org/InStock", "url": f"{url}#booking",
                    },
                    {
                        "@type": "Offer", "name": f"{pg['name']} — Domestic / Local Publish Rate (KTP / KITAS Required)",
                        "price": str(pg["price_dom"]), "priceCurrency": "IDR",
                        "availability": "https://schema.org/InStock", "url": f"{url}#booking",
                    },
                    {
                        "@type": "Offer", "name": f"{pg['combo_name']} — Foreigner Publish Rate",
                        "price": str(pg["combo_for"]), "priceCurrency": "IDR",
                        "availability": "https://schema.org/InStock", "url": f"{url}#booking",
                    },
                    {
                        "@type": "Offer", "name": f"{pg['combo_name']} — Domestic / Local Publish Rate (KTP / KITAS Required)",
                        "price": str(pg["combo_dom"]), "priceCurrency": "IDR",
                        "availability": "https://schema.org/InStock", "url": f"{url}#booking",
                    },
                ],
            },
            {
                "@type": ["TouristAttraction", "LocalBusiness"],
                "@id": f"{DOMAIN}/#business",
                "name": "Cave Tubing Ubud Bali",
                "url": f"{DOMAIN}/",
                "telephone": "+62-851-5661-1770",
                "email": "gatotmananta@gmail.com",
                "image": f"{DOMAIN}/assets/img/cave-tubing-bali-hero.webp",
                "priceRange": "IDR 290,000 - IDR 1,200,000",
                "address": {"@type": "PostalAddress", "streetAddress": "Jl. Raya Sapat",
                            "addressLocality": "Tegallalang, Gianyar", "addressRegion": "Bali",
                            "postalCode": "80561", "addressCountry": "ID"},
                "sameAs": ["https://goo.gl/maps/nNQYxbjagBYTRiNw6"],
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": strip_html(a)}} for q, a in en["faq"]],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Cave Tubing Ubud Bali", "item": f"{DOMAIN}/"},
                    {"@type": "ListItem", "position": 2, "name": pg["name"], "item": url},
                ],
            },
        ],
    }

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{pg["title"]}</title>
  <meta name="description" content="{pg["desc"]}" />
  <meta name="keywords" content="{pg["keywords"]}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="application-name" content="Cave Tubing Ubud Bali" />
  <meta name="apple-mobile-web-app-title" content="Cave Tubing Ubud Bali" />
  <meta name="theme-color" content="#062a22" />
  <meta name="geo.region" content="ID-BA" />
  <meta name="geo.placename" content="Tegallalang, Ubud, Gianyar, Bali" />

  <link rel="canonical" href="{url}" />
  <link rel="alternate" hreflang="en" href="{url}" />
  <link rel="alternate" hreflang="id" href="{url}?lang=id" />
  <link rel="alternate" hreflang="x-default" href="{url}" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Cave Tubing Ubud Bali" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{pg["title"]}" />
  <meta property="og:description" content="{pg["desc"]}" />
  <meta property="og:image" content="{DOMAIN}/assets/img/{pg["og"]}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{pg["title"]}" />
  <meta name="twitter:description" content="{pg["desc"]}" />
  <meta name="twitter:image" content="{DOMAIN}/assets/img/{pg["og"]}" />

  <link rel="icon" href="/favicon.ico?v=2" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png?v=2" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png?v=2" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2" />
  <link rel="manifest" href="../site.webmanifest" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;700;800&display=swap" rel="stylesheet" />
  <link rel="preload" as="image" href="../assets/img/{hm[0]}" type="image/webp" />
  <link rel="stylesheet" href="../assets/css/style.css?v=8" />

  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
  <script>
    window.PAGE_TITLE_ID = {json.dumps(pg["title_id"], ensure_ascii=False)};
    window.PAGE_ID = {json.dumps(page_id, ensure_ascii=False)};
  </script>
</head>
<body>
  <a href="#main" class="skip-link" data-i18n="skip">Skip to content</a>

{header(pg["nav"])}

  <main id="main">
    <!-- ================= PAGE HERO ================= -->
    <section class="page-hero" id="top">
      <div class="container page-hero-grid">
        <div class="page-hero-text">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="../" data-i18n="crumb.home">Home</a><span>›</span><span>{pg["name"]}</span></nav>
          <span class="eyebrow" style="color:var(--river-400)" data-i18n="pg.eyebrow">{en["eyebrow"]}</span>
          <h1 data-i18n-html="pg.h1">{en["h1"]}</h1>
          <p class="lead" data-i18n="pg.lead">{en["lead"]}</p>
          <div class="page-price-group">
            <div class="page-price">
              <span data-i18n="pg.priceFor">Foreigner (Publish Rate)</span>
              <div class="val"><strong>IDR {pg["price_k"]}</strong><small data-i18n="per.person">/ person</small></div>
            </div>
            <div class="page-price domestic">
              <span data-i18n="pg.priceDom">Domestic / Local (KTP / KITAS)</span>
              <div class="val"><strong>IDR {pg["price_dom_k"]}</strong><small data-i18n="per.person">/ person</small></div>
            </div>
          </div>
          <p class="page-ktp-note" data-i18n="pg.ktpNote">⚠️ Domestic / Local rates require showing a valid original KTP or KITAS upon check-in.</p>
          <div class="hero-cta">
            <a href="#booking" class="btn btn-primary" data-i18n="pg.cta1">Book via WhatsApp</a>
            <a href="../#experience" class="btn btn-ghost" data-i18n="pg.cta2">See Cave Tubing</a>
          </div>
        </div>
        <div class="page-hero-media">
          <img class="main" src="../assets/img/{hm[0]}" alt="{hm[3]}" width="{hm[1]}" height="{hm[2]}" fetchpriority="high" />
          <img class="inset" src="../assets/img/{hi[0]}" alt="{hi[3]}" width="{hi[1]}" height="{hi[2]}" loading="lazy" />
        </div>
      </div>
    </section>

    <!-- ================= DETAILS + BOOKING ================= -->
    <section class="details" id="details">
      <div class="container detail-grid">
        <div class="detail-text reveal">
          <h2 data-i18n-html="pg.h2">{en["h2"]}</h2>
          <p data-i18n="pg.p1">{en["p1"]}</p>
          <p data-i18n="pg.p2">{en["p2"]}</p>
          <div class="features">
{features}
          </div>
        </div>

        <div id="booking">
        <form class="book-card reveal" id="activityForm"
          data-activity="{pg["name"]}" data-activity-id="{pg["name_id"]}"
          data-price-foreigner="{pg["price"]}" data-price-domestic="{pg["price_dom"]}"
          data-combo-foreigner="{pg["combo_for"]}" data-combo-domestic="{pg["combo_dom"]}" novalidate>
          <h3 data-i18n="bc.title">Book {pg["name"]}</h3>
          <div class="rate"><strong class="js-act-rate">IDR {pg["price_k"]}</strong><small data-i18n="per.person">/ person</small></div>
          <p class="rate-note" data-i18n="bc.note">Publish rate per person. Choose Foreigner or Domestic (KTP / KITAS required).</p>

          <div class="pay-methods" role="radiogroup" aria-label="Guest category">
            <div class="pay-method">
              <input type="radio" name="guestType" id="aGuestFor" value="foreigner" checked />
              <label for="aGuestFor"><strong data-i18n="form.guestFor">Foreigner</strong><span data-i18n="form.guestForD">International rate</span></label>
            </div>
            <div class="pay-method">
              <input type="radio" name="guestType" id="aGuestDom" value="domestic" />
              <label for="aGuestDom"><strong><span data-i18n="form.guestDom">Domestic</span> <span class="badge">KTP/KITAS</span></strong><span data-i18n="form.guestDomD">Show KTP or KITAS</span></label>
            </div>
          </div>
          <div class="ktp-inline js-ktp-inline" hidden data-i18n="form.ktpWarn">⚠️ Domestic / Local rates require showing a valid original KTP or KITAS upon check-in at the venue.</div>

          <div class="field">
            <label for="aPkg" data-i18n="form.package">Activity / Package</label>
            <select id="aPkg" name="pkg">
              <option value="single" data-i18n="bc.optSingle">{pg["name"]}</option>
              <option value="combo" data-i18n="bc.optCombo">Combo: {pg["combo_name"]}</option>
            </select>
          </div>

          <div class="field">
            <label for="aName" data-i18n="form.name">Full name</label>
            <input type="text" id="aName" name="name" required autocomplete="name" />
          </div>
          <div class="form-row">
            <div class="field">
              <label for="aDate" data-i18n="form.date">Date</label>
              <input type="date" id="aDate" name="date" required />
            </div>
            <div class="field">
              <label for="aTime" data-i18n="form.prefTime">Preferred time</label>
              <select id="aTime" name="time">
                <option value="morning" data-i18n="time.morning">Morning</option>
                <option value="midday" data-i18n="time.midday">Midday</option>
                <option value="afternoon" data-i18n="time.afternoon">Afternoon</option>
              </select>
            </div>
          </div>
          <div class="field">
            <label for="aCountry"><span data-i18n="form.country">Country</span> <small data-i18n="form.optional">(optional)</small></label>
            <input type="text" id="aCountry" name="country" autocomplete="country-name" />
          </div>
          <div class="qty-list">
            <div class="qty">
              <span class="q-lbl" data-i18n="form.pax">Number of people</span>
              <span class="ctrl"><button type="button" data-step="-1" aria-label="Decrease">−</button><output class="js-pax">2</output><button type="button" data-step="1" aria-label="Increase">+</button></span>
            </div>
          </div>
          <div class="field">
            <label for="aMsg"><span data-i18n="form.msg">Message</span> <small data-i18n="form.optional">(optional)</small></label>
            <textarea id="aMsg" name="message" rows="2"></textarea>
          </div>
          <div class="summary" aria-live="polite"></div>
          {'<p class="form-notes" style="padding:0;margin:0 0 12px" data-i18n="form.n3">A cancellation fee applies for same-day cancellations of Village Cycling or Village Trekking.</p>' if pg["cancel_note"] else ""}
          <div class="form-actions">
            <button type="submit" class="btn btn-wa btn-block">{WA_SVG}<span data-i18n="form.submit">Send Booking via WhatsApp</span></button>
            <button type="button" class="btn btn-mail btn-block" data-send-email>{MAIL_SVG}<span data-i18n="form.submitEmail">Send Booking via Email</span></button>
          </div>
          <p class="form-notes" style="text-align:center;padding:0;margin-top:10px" data-i18n="form.redirect">Choose WhatsApp or Email — your booking details will be pre-filled automatically.</p>
        </form>
        </div>
      </div>
    </section>

    <!-- ================= GALLERY ================= -->
    <section class="gallery" id="gallery">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow" data-i18n="pg.galEyebrow">Gallery</span>
          <h2 data-i18n-html="pg.galTitle">{en["gal_title"]}</h2>
          <p data-i18n="pg.galSub">Tap any photo to enlarge.</p>
        </div>
        <div class="mini-gallery" id="galleryGrid">
{gallery}
        </div>
      </div>
      <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer">
        <button class="lb-btn lb-close" type="button" aria-label="Close">×</button>
        <button class="lb-btn lb-prev" type="button" aria-label="Previous">‹</button>
        <figure>
          <img src="" alt="" id="lbImg" />
          <figcaption id="lbCap"></figcaption>
        </figure>
        <button class="lb-btn lb-next" type="button" aria-label="Next">›</button>
      </div>
    </section>

    <!-- ================= OTHER ACTIVITIES ================= -->
    <section class="other-acts" id="activities">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow" data-i18n="oa.eyebrow">More Activities</span>
          <h2 data-i18n-html="oa.title">Make a full day in <span>Tegallalang Ubud</span></h2>
          <p data-i18n="oa.sub">All activities are in the same green valley in Sapat, Tegallalang.</p>
        </div>
        <div class="act-grid">
{others}
        </div>
      </div>
    </section>

    <!-- ================= FAQ ================= -->
    <section class="faq" id="faq">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">FAQ</span>
          <h2 data-i18n-html="faq.titleP">Good to <span>know</span></h2>
        </div>
        <div class="faq-list">
{faq_html}
        </div>
      </div>
    </section>
  </main>

{footer()}

  <script src="../assets/js/main.js" defer></script>
</body>
</html>
'''
    out = ROOT / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(ROOT))


for pg in PAGES:
    build(pg)

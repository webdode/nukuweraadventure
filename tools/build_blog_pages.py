#!/usr/bin/env python3
"""Generate /blog/ hub and bilingual SEO articles for Cave Tubing Ubud Bali (www.nukuwera.com)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://www.nukuwera.com"
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4c-1-1.6-1.5-3.3-1.5-5.2C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 7 2.9 1.9 1.9 2.9 4.3 2.9 7 0 5.4-4.4 9.7-9.9 9.7zm8.4-18.1C18.2 1.5 15.2.3 12 .3 5.5.3.2 5.6.2 12.1c0 2.1.5 4.1 1.6 5.9L.1 24l6.1-1.6c1.7.9 3.7 1.4 5.7 1.4 6.5 0 11.8-5.3 11.8-11.8 0-3.1-1.2-6.1-3.4-8.3z"/></svg>'

BLOG_STYLE = """
  <style>
    .blog-wrap { padding: 64px 0 88px; background: var(--sand-50, #f7f9f7); }
    .blog-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 28px; }
    .blog-card { background: #fff; border-radius: 20px; overflow: hidden; box-shadow: 0 12px 32px rgba(6,42,34,.08); border: 1px solid rgba(6,42,34,.08); display: flex; flex-direction: column; text-decoration: none; color: inherit; transition: transform .25s ease, box-shadow .25s ease; }
    .blog-card:hover { transform: translateY(-4px); box-shadow: 0 18px 40px rgba(6,42,34,.13); }
    .blog-card-img { aspect-ratio: 16/10; overflow: hidden; background: #062a22; }
    .blog-card-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .blog-card-body { padding: 24px; display: flex; flex-direction: column; gap: 10px; flex: 1; }
    .blog-tag { display: inline-block; align-self: flex-start; font-size: .76rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: #0a5c48; background: rgba(16,185,129,.12); padding: 4px 11px; border-radius: 999px; }
    .blog-card h2 { font-size: 1.25rem; line-height: 1.35; margin: 0; color: #062a22; }
    .blog-card p { font-size: .95rem; line-height: 1.6; color: #3d524c; margin: 0; flex: 1; }
    .blog-read { font-weight: 700; font-size: .92rem; color: #0a5c48; margin-top: 6px; }
    .article-layout { display: grid; grid-template-columns: minmax(0, 1fr) 320px; gap: 36px; align-items: start; }
    .article-prose { background: #fff; border-radius: 22px; padding: 36px 40px; box-shadow: 0 12px 32px rgba(6,42,34,.07); border: 1px solid rgba(6,42,34,.08); }
    .article-prose h2 { font-size: 1.48rem; color: #062a22; margin: 32px 0 12px; line-height: 1.3; }
    .article-prose h2:first-child { margin-top: 0; }
    .article-prose p { font-size: 1.01rem; line-height: 1.75; color: #263c35; margin: 0 0 16px; }
    .article-prose ul { margin: 0 0 20px; padding-left: 20px; color: #263c35; line-height: 1.75; }
    .article-prose li { margin-bottom: 8px; }
    .article-box { background: linear-gradient(135deg, #062a22, #0d4a3c); color: #fff; border-radius: 18px; padding: 26px 28px; margin: 28px 0 8px; }
    .article-box h3 { color: #fff; margin: 0 0 8px; font-size: 1.25rem; }
    .article-box p { color: rgba(255,255,255,.88); margin: 0 0 16px; font-size: .95rem; }
    .side-box { background: #fff; border-radius: 20px; padding: 24px; box-shadow: 0 12px 30px rgba(6,42,34,.07); border: 1px solid rgba(6,42,34,.08); position: sticky; top: 96px; }
    .side-box h3 { margin: 0 0 10px; font-size: 1.15rem; color: #062a22; }
    .side-box p { font-size: .92rem; line-height: 1.6; color: #3d524c; margin: 0 0 14px; }
    .side-list { list-style: none; padding: 0; margin: 0 0 18px; border-top: 1px solid rgba(6,42,34,.08); }
    .side-list li { display: flex; justify-content: space-between; gap: 10px; padding: 10px 0; border-bottom: 1px solid rgba(6,42,34,.08); font-size: .88rem; color: #263c35; }
    @media (max-width: 920px) {
      .article-layout { grid-template-columns: 1fr; }
      .article-prose { padding: 24px 20px; }
      .side-box { position: static; }
    }
  </style>"""


def strip_html(t):
    return re.sub(r"<[^>]+>", "", t).replace("&amp;", "&")


def header(prefix):
    return f'''  <header class="site-header" id="header">
    <nav class="container nav" aria-label="Main navigation">
      <a href="{prefix}" class="brand" aria-label="Cave Tubing Ubud Bali home">
        <img src="{prefix}assets/img/logo.webp?v=2" alt="Cave Tubing Ubud Bali logo" width="46" height="46" />
        <span class="brand-text">
          <strong>Cave Tubing Ubud Bali</strong>
          <span>Sapat · Tegallalang</span>
        </span>
      </a>

      <ul class="nav-links" id="navLinks">
        <li><a href="{prefix}" data-i18n="nav.tubing">Cave Tubing</a></li>
        <li><a href="{prefix}swing/" data-i18n="nav.swing">Swing</a></li>
        <li><a href="{prefix}cycling/" data-i18n="nav.cycling">Cycling</a></li>
        <li><a href="{prefix}trekking/" data-i18n="nav.trekking">Trekking</a></li>
        <li><a href="{prefix}#packages" data-i18n="nav.prices">Prices</a></li>
        <li><a href="{prefix}blog/" class="active" data-i18n="nav.blog">Blog</a></li>
        <li><a href="{prefix}#faq">FAQ</a></li>
        <li class="nav-mobile-cta"><a href="{prefix}#booking" class="btn btn-primary btn-block" data-i18n="nav.book">Book Now</a></li>
      </ul>

      <div class="nav-actions">
        <div class="lang-switch" role="group" aria-label="Language">
          <button type="button" data-lang="en" class="active" aria-pressed="true">EN</button>
          <button type="button" data-lang="id" aria-pressed="false">ID</button>
        </div>
        <a href="{prefix}#booking" class="btn btn-primary" data-i18n="nav.book">Book Now</a>
        <button type="button" class="menu-toggle" id="menuToggle" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks">
          <svg class="ico-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
          <svg class="ico-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6l-12 12"/></svg>
        </button>
      </div>
    </nav>
  </header>'''


def footer(prefix):
    return f'''  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a href="{prefix}" class="brand">
            <img src="{prefix}assets/img/logo.webp?v=2" alt="Cave Tubing Ubud Bali logo" width="46" height="46" />
            <span class="brand-text"><strong>Cave Tubing Ubud Bali</strong><span>Sapat · Tegallalang</span></span>
          </a>
          <p data-i18n="ft.about">Cave tubing through 15 historic Japanese caves, jungle swing, village cycling &amp; trekking, plus Pandawa Ubud Cafe in Sapat, Tegallalang near Ubud.</p>
          <p data-i18n="ft.partner" style="font-size:.82rem;opacity:.8">Independent online booking &amp; tour partner for Cave Tubing and adventure activities in Sapat, Tegallalang, Ubud, Bali.</p>
        </div>
        <div>
          <h4 data-i18n="ft.explore">Activities</h4>
          <ul>
            <li><a href="{prefix}#experience" data-i18n="act.tubing">Cave Tubing (15 Caves)</a></li>
            <li><a href="{prefix}swing/" data-i18n="act.swing">Jungle View Swing</a></li>
            <li><a href="{prefix}cycling/" data-i18n="act.cycling">Village Cycling</a></li>
            <li><a href="{prefix}trekking/" data-i18n="act.trekking">Village Trekking</a></li>
          </ul>
        </div>
        <div>
          <h4 data-i18n="ft.info">Info</h4>
          <ul>
            <li><a href="{prefix}#packages" data-i18n="nav.prices">Prices</a></li>
            <li><a href="{prefix}blog/" data-i18n="nav.blog">Blog</a></li>
            <li><a href="{prefix}#location" data-i18n="nav.location">Location</a></li>
            <li><a href="{prefix}#booking" data-i18n="nav.book">Book Now</a></li>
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
        <span>© <span id="year">2027</span> Cave Tubing Ubud Bali. All rights reserved.</span>
        <span>Sapat · Tegallalang · Ubud · Bali · Web Design by <a href="https://www.dewasite.com/" target="_blank" rel="noopener nofollow">Dewasite</a></span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/6285156611770" class="wa-float js-wa" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    {WA_SVG}
  </a>'''


ARTICLES = [
    dict(
        slug="cave-tubing-ubud-15-japanese-caves-guide",
        date="2027-01-02",
        img="ubud-cave-tubing-canyon.webp",
        img_w=1200, img_h=800,
        img_alt="Guests floating on orange tubes through the 15 historic Japanese caves in Sapat, Tegallalang near Ubud",
        inset="gallery-01-japanese-cave-tubing.webp",
        inset_w=800, inset_h=600,
        inset_alt="Vine-draped jungle cave entrance along the Nukuwera cave tubing route in Ubud",
        title="Cave Tubing Ubud Bali: 15 Japanese Caves Guide (Tegallalang)",
        title_id="Panduan Cave Tubing Ubud Bali: Susur 15 Goa Jepang Tegallalang",
        desc="Complete visitor guide to Cave Tubing Ubud Bali in Sapat, Tegallalang: 35-minute float through 15 historic Japanese caves, daily 10:00–17:00 trips, inclusions, lunch & how to unlock special online rates.",
        keywords="cave tubing ubud bali, nukuwera cave tubing guide, 15 japanese caves tubing bali, lazy cave river tubing tegallalang, cave tubing bali price, wisata cave tubing goa jepang ubud",
        tag_en="Visitor Guide · 15 Caves",
        tag_id="Panduan Wisata · 15 Goa",
        card_title_en="Cave Tubing Ubud Bali: Complete Visitor Guide to the 15 Historic Japanese Caves",
        card_title_id="Panduan Lengkap Cave Tubing Ubud Bali: Menyusuri 15 Goa Bersejarah Jepang di Tegallalang",
        card_desc_en="Everything you need to know before you go: the 35-minute jungle cave route in Sapat Tegallalang, daily schedules, lunch & locker inclusions, what to pack, and how to unlock our special online rate.",
        card_desc_id="Semua info penting sebelum berangkat: rute sungai 35 menit melewati 15 goa Jepang di Sapat Tegallalang, jam buka, fasilitas makan siang & loker, barang bawaan, serta cara membuka harga spesial online.",
        en=dict(
            eyebrow="Complete Visitor Guide · Sapat, Tegallalang",
            h1="<em>Cave Tubing Ubud Bali:</em> Inside the 15 Historic Japanese Caves",
            lead="Just 25 minutes north of central Ubud in Sapat, Tegallalang, a calm spring-fed river winds through lush jungle cliffs and 15 hand-carved tunnels from the Japanese colonial era. Here is your complete guide to planning the trip.",
            sections=[
                ("What Makes the 15 Japanese Caves Route Unique?",
                 "<p>Unlike high-intensity white-water rafting on wide rivers, <strong>Cave Tubing Ubud Bali</strong> (located along the Nukuwera jungle valley in Sapat, Tegallalang) offers an intimate <strong>1.5 km lazy-river cave float</strong> lasting around <strong>35 minutes on the water</strong>.</p>"
                 "<p>As your tube glides down the gentle current, sunlit tropical canyon walls alternate with <strong>15 historic tunnels and caverns</strong> originally chiselled into the volcanic rock during the World War II Japanese era. Experienced river guides float alongside your group from start to finish, lighting darker cave stretches and helping capture photos and videos.</p>"),
                ("Daily Trip Schedule, Location &amp; Check-In Tips",
                 "<p>Cave tubing sessions operate <strong>every day from 10:00 AM to 5:00 PM WITA</strong> at our base in <strong>Jl. Raya Sapat, Tegallalang, Gianyar, Bali</strong> — roughly 20–25 minutes from central Ubud and 10 minutes from the Tegallalang Rice Terraces.</p>"
                 "<ul>"
                 "<li><strong>Arrive 15 minutes early:</strong> Gives you plenty of time to check in, store valuables in your locker, put on your helmet and life jacket, and listen to the safety briefing.</li>"
                 "<li><strong>Shuttle included:</strong> Our local jungle shuttle takes you smoothly to the river launch point, avoiding long steep canyon stairs.</li>"
                 "<li><strong>Showers &amp; lunch after your float:</strong> Rinse off with complimentary soap and shampoo in our changing rooms, then relax over a warm Indonesian lunch (Fried Rice or Fried Noodle) overlooking the green valley at Pandawa Ubud Cafe.</li>"
                 "</ul>"),
                ("Publish Rates vs. Special Online Booking Rate",
                 "<p>Every cave tubing ticket includes your tube, helmet, life jacket, professional guides, shuttle, locker, shower with shampoo &amp; soap, insurance, and lunch:</p>"
                 "<ul>"
                 "<li><strong>Foreigner Publish Rate (Pay at Venue):</strong> IDR 600,000 / person</li>"
                 "<li><strong>Domestic / Local Publish Rate (KTP or KITAS Required):</strong> IDR 300,000 / person <em>(must show original valid KTP or KITAS at check-in)</em></li>"
                 "<li><strong>Special Online Booking Rate:</strong> Guests who reserve ahead online via our website booking form or WhatsApp unlock an exclusive discounted online rate (ensure online payment is completed prior to arrival).</li>"
                 "</ul>"),
                ("What to Bring &amp; Combine in One Day",
                 "<p>Pack quick-dry clothes or swimwear, a dry change of clothes, secure water sandals or sneakers, sunscreen, and <strong>your own bath towel</strong> (soap, shampoo, and lockers are provided). Because our Jungle View Swing, Tegallalang Village Cycling, and Rice Terrace Trekking share the exact same valley base, you can easily pair morning cycling or trekking with an afternoon cave float.</p>"),
            ],
            cta_h="Ready to Float Through All 15 Caves?",
            cta_p="Reserve online in under a minute to unlock our special online booking rate — lunch, gear, guides, and locker included.",
            cta_btn="Unlock Special Online Rate",
            faq=[
                ("How long is the cave tubing ride on the water?", "The river float takes approximately 35 minutes passing through 15 historic Japanese colonial caves and lush jungle canyon stretches."),
                ("Do I need to bring my own towel?", "Yes, please bring your own bath towel and a dry change of clothes. Lockers, changing rooms, showers, soap, shampoo, safety gear, and lunch are all included."),
                ("How do I get the special online discount?", "Simply select 'Book Online' in the booking form on our homepage and send your reservation via WhatsApp or Email before arriving at the venue."),
            ],
        ),
        id=dict(
            eyebrow="Panduan Lengkap · Sapat, Tegallalang",
            h1="<em>Cave Tubing Ubud Bali:</em> Menyusuri 15 Goa Bersejarah Jepang",
            lead="Hanya 25 menit di utara pusat Ubud — tepatnya di Desa Sapat, Tegallalang — aliran sungai jernih membelah tebing hutan tropis dan 15 terowongan pahatan tangan peninggalan era Jepang. Simak panduan lengkap sebelum berkunjung.",
            sections=[
                ("Apa Keunikan Rute Cave Tubing 15 Goa Jepang?",
                 "<p>Berbeda dari arung jeram ekstrem di sungai besar, <strong>Cave Tubing Ubud Bali</strong> (di lembah Sapat, Tegallalang) menghadirkan petualangan <strong>lazy cave river tubing sepanjang ~1,5 km</strong> dengan durasi sekitar <strong>35 menit di atas air</strong>.</p>"
                 "<p>Ban tubing akan membawa Anda menyusuri ngarai hijau terbuka yang bergantian dengan <strong>15 goa dan terowongan bersejarah</strong> peninggalan masa kolonial Jepang. Pemandu sungai profesional mendampingi rombongan sepanjang rute dari awal hingga finis sehingga aman sekaligus seru untuk berfoto.</p>"),
                ("Jadwal Harian, Lokasi &amp; Tips Check-In",
                 "<p>Trip cave tubing buka <strong>setiap hari pukul 10.00 – 17.00 WITA</strong> di base kami di <strong>Jl. Raya Sapat, Tegallalang, Gianyar, Bali</strong> (~20–25 menit dari pusat Ubud dan ~10 menit dari Sawah Terasering Tegallalang).</p>"
                 "<ul>"
                 "<li><strong>Datang 15 menit lebih awal:</strong> Untuk registrasi santai, menyimpan barang di loker, memakai helm &amp; pelampung, serta briefing keselamatan singkat.</li>"
                 "<li><strong>Termasuk shuttle lokal:</strong> Kendaraan shuttle kami mengantar ke titik start sungai tanpa perlu menuruni ratusan anak tangga curam.</li>"
                 "<li><strong>Kamar bilas &amp; makan siang:</strong> Tersedia ruang ganti, shower lengkap dengan sabun &amp; sampo gratis, lalu ditutup makan siang hangat (Nasi Goreng atau Mie Goreng) dengan pemandangan lembah hijau Pandawa Ubud Cafe.</li>"
                 "</ul>"),
                ("Publish Rate vs. Harga Spesial Booking Online",
                 "<p>Setiap tiket sudah termasuk ban tubing, helm, pelampung, pemandu, shuttle, loker, kamar bilas + sabun &amp; sampo, asuransi, dan makan siang:</p>"
                 "<ul>"
                 "<li><strong>Publish Rate Foreigner (Bayar di Tempat):</strong> IDR 600.000 / orang</li>"
                 "<li><strong>Publish Rate Domestik / Lokal (Wajib KTP / KITAS):</strong> IDR 300.000 / orang <em>(wajib menunjukkan KTP atau KITAS asli saat check-in)</em></li>"
                 "<li><strong>Harga Spesial Booking Online:</strong> Pesan lebih dulu lewat formulir booking online website atau WhatsApp untuk membuka diskon khusus online (pembayaran online diselesaikan sebelum tiba di lokasi).</li>"
                 "</ul>"),
                ("Barang yang Perlu Dibawa &amp; Ide Paket Combo",
                 "<p>Siapkan pakaian renang atau kaos cepat kering, baju ganti kering, sandal gunung/sepatu air, sunscreen, serta <strong>handuk mandi pribadi</strong> (sabun, sampo, dan loker sudah disediakan). Anda juga bisa menggabungkan Cave Tubing dengan <strong>Jungle View Swing</strong>, <strong>Village Cycling</strong>, atau <strong>Village Trekking</strong> di lokasi lembah yang sama.</p>"),
            ],
            cta_h="Siap Menyusuri 15 Goa Bersejarah di Ubud?",
            cta_p="Booking online kurang dari 1 menit untuk membuka harga spesial online — sudah termasuk makan siang, perlengkapan, pemandu & loker.",
            cta_btn="Buka Harga Spesial Online",
            faq=[
                ("Berapa lama durasi cave tubing di sungai?", "Durasi mengapung di sungai sekitar 35 menit melewati 15 goa bersejarah era Jepang dan ngarai hutan hijau."),
                ("Apakah handuk disediakan?", "Tamu diharapkan membawa handuk mandi pribadi dan baju ganti kering. Loker, kamar bilas, sabun, sampo, helm, pelampung, dan makan siang sudah termasuk."),
                ("Bagaimana cara mendapatkan harga spesial online?", "Pilih opsi 'Booking Online' pada formulir reservasi di halaman utama website kami lalu kirimkan via WhatsApp atau Email sebelum datang ke lokasi."),
            ],
        ),
    ),
    dict(
        slug="cave-tubing-rainy-season-kids-family-guide-ubud",
        date="2027-01-02",
        img="nukuwera-river-tubing-family.webp",
        img_w=1000, img_h=750,
        img_alt="Happy family with kids enjoying gentle knee-deep cave river tubing in Ubud Bali",
        inset="kid-cave-tubing-ubud.webp",
        inset_w=600, inset_h=750,
        inset_alt="Child wearing helmet and life jacket smiling on an orange river tube in Tegallalang Ubud",
        title="Cave Tubing Ubud with Kids & Rainy Season Safety Guide (Ages 3+)",
        title_id="Cave Tubing Ubud untuk Anak (3+ Thn) & Panduan Aman Musim Hujan",
        desc="Is cave tubing in Ubud safe for kids and during Bali's rainy season? Learn how dam keepers keep water steadily knee-deep even in heavy rain, age 3+ tube rules & family tips.",
        keywords="cave tubing bali with kids, cave tubing ubud rainy season, family river tubing bali ages 3+, is cave tubing safe non swimmers, cave tubing vs rafting bali families",
        tag_en="Family & Safety Guide",
        tag_id="Panduan Keluarga & Keamanan",
        card_title_en="Cave Tubing Ubud with Kids & in Rainy Season: Why Water Stays Safely Knee-Deep",
        card_title_id="Cave Tubing Ubud Bersama Anak & Saat Musim Hujan: Kenapa Air Tetap Stabil Selutut?",
        card_desc_en="Travelling to Bali with young children, non-swimmers, or during rainy months? Discover how dedicated dam keepers regulate water depth and how kids aged 3+ ride safely.",
        card_desc_id="Liburan ke Bali membawa anak kecil, pemula yang tidak bisa berenang, atau saat musim hujan? Ketahui sistem penjaga bendungan yang menjaga air tetap selutut dan aturan aman usia 3+ tahun.",
        en=dict(
            eyebrow="Family & Weather Safety · Ages 3+",
            h1="<em>Cave Tubing Ubud</em> for Families, Kids &amp; Rainy Season",
            lead="Two questions parents and travellers ask most before booking river activities in Bali are: 'Is it safe for young kids or non-swimmers?' and 'What happens if it rains heavily in Ubud?' Here is why cave tubing in Sapat, Tegallalang is Bali's most dependable family water adventure.",
            sections=[
                ("Why Heavy Rain Does Not Flood the Cave Tubing Channel",
                 "<p>Large open white-water rivers collect runoff from entire mountain watersheds, causing water levels to surge after storms. Our cave tubing stream in Sapat, Tegallalang works differently: it runs along a <strong>regulated heritage water channel managed by dedicated dam keepers</strong>.</p>"
                 "<p>Whenever heavy tropical rain falls, the dam keepers actively open and adjust the water gates to divert excess flow. As a result, <strong>water depth stays consistently around adult knee-deep</strong> year-round — giving you a refreshing, scenic jungle adventure even during Bali's wet season.</p>"),
                ("Age Rules: Single Tubes for Kids 3+ &amp; Tandem for Toddlers",
                 "<p>Because the current is gentle and free from steep vertical drops, families with young children and seniors can enjoy the full 35-minute float together:</p>"
                 "<ul>"
                 "<li><strong>Ages 3 years and up:</strong> Eligible to ride their own individual tube (1 tube per person), wearing a properly fitted child helmet and life vest while guides link or escort tubes through each cave.</li>"
                 "<li><strong>Under 3 years old:</strong> Ride safely <strong>tandem on the same tube with a parent</strong> at a relaxed pace.</li>"
                 "<li><strong>Swimming not required:</strong> With knee-deep water, buoyant tubes, life jackets, and hands-on guides right beside you, non-swimmers feel comfortable from the first minute.</li>"
                 "</ul>"),
                ("Cave Tubing vs. White-Water Rafting for Families in Ubud",
                 "<p>Standard Ayung or Telaga Waja rafting trips typically require children to be 7+ years old, last 2 hours on turbulent Class II–IV rapids, and involve climbing 300–500 steep canyon steps. By contrast, <strong>Cave Tubing Ubud Bali</strong> features shuttle access without exhausting stairs, calm Class I–II ripples through 15 historic caves, and a 35-minute water duration that keeps young kids smiling rather than tired.</p>"),
                ("Parent Checklist for an Easy Trip",
                 "<p>Choose a morning slot (10:00 or 11:00 WITA) for cooler air and soft jungle light, pack rashguards or quick-dry t-shirts, strapped sandals, a dry outfit for everyone, and <strong>personal bath towels</strong>. Warm Nasi Goreng or Mie Goreng lunch, soap, shampoo, and lockers are waiting at the finish.</p>"),
            ],
            cta_h="Plan a Stress-Free Family Adventure in Ubud",
            cta_p="Daily departures 10:00–17:00 WITA. Book online now to unlock our special online family rate with lunch & full safety gear included.",
            cta_btn="Book Family Cave Tubing Online",
            faq=[
                ("What is the minimum age for Cave Tubing Ubud Bali?", "Children aged 3 and older can ride their own single tube with a child life jacket and helmet, while children under 3 ride tandem with a parent."),
                ("Can we still go cave tubing if it rains in Ubud?", "Yes! Dedicated dam keepers actively regulate the water dam so the stream stays consistently around adult knee-deep even during heavy rain."),
                ("Do participants need to know how to swim?", "No swimming skills are needed. The water is knee-deep, every guest wears a life jacket and helmet, and river guides escort your group throughout the 35-minute float."),
            ],
        ),
        id=dict(
            eyebrow="Keamanan Keluarga & Cuaca · Usia 3+ Tahun",
            h1="<em>Cave Tubing Ubud</em> untuk Keluarga, Anak &amp; Musim Hujan",
            lead="Dua pertanyaan paling sering diajukan keluarga sebelum memesan wisata air di Bali adalah: 'Apakah aman untuk anak kecil atau yang tidak bisa berenang?' dan 'Bagaimana kalau turun hujan deras di Ubud?' Ini alasan cave tubing di Sapat, Tegallalang menjadi pilihan keluarga paling aman.",
            sections=[
                ("Mengapa Air Sungai Tetap Stabil Selutut Meski Hujan Deras?",
                 "<p>Sungai arung jeram terbuka menampung debit air dari seluruh lereng gunung sehingga arusnya bisa membesar saat hujan. Berbeda dengan itu, jalur <strong>Cave Tubing Ubud Bali</strong> di Sapat, Tegallalang mengalir melalui <strong>saluran sungai bersejarah yang diatur langsung oleh penjaga bendungan (dam keeper)</strong>.</p>"
                 "<p>Saat hujan deras turun, penjaga bendungan aktif membuka dan mengatur pintu air untuk membuang kelebihan debit. Hasilnya, <strong>ketinggian air selalu stabil setinggi lutut orang dewasa</strong> sepanjang tahun — tetap aman dan seru dimainkan baik di musim kemarau maupun musim hujan.</p>"),
                ("Aturan Usia: Usia 3+ Tahun Bisa Single Tube, Balita Tandem",
                 "<p>Karena arusnya tenang tanpa jeram curam berbahaya, anak-anak hingga lansia bisa menikmati perjalanan 35 menit menyusuri 15 goa bersama-sama:</p>"
                 "<ul>"
                 "<li><strong>Usia 3 tahun ke atas:</strong> Sudah boleh naik ban sendiri (1 ban 1 orang) lengkap dengan pelampung &amp; helm ukuran anak serta dikawal pemandu.</li>"
                 "<li><strong>Di bawah 3 tahun:</strong> Naik secara <strong>tandem (berdua satu ban bersama orang tua)</strong> dengan aman dan santai.</li>"
                 "<li><strong>Tidak perlu bisa berenang:</strong> Kedalaman air hanya selutut, memakai pelampung standar, dan pemandu siap mendampingi tepat di samping rombongan.</li>"
                 "</ul>"),
                ("Perbandingan Cave Tubing vs. Rafting untuk Keluarga di Ubud",
                 "<p>Arung jeram (rafting) umumnya mensyaratkan usia minimal 7 tahun, berdurasi ~2 jam di jeram besar, serta harus meniti ratusan anak tangga tebing yang melelahkan. Sebaliknya, <strong>Cave Tubing Ubud Bali</strong> menyediakan shuttle tanpa tangga curam panjang, arus santai melewati 15 goa bersejarah, dan durasi pas 35 menit sehingga anak-anak tetap ceria sampai waktu makan siang.</p>"),
                ("Checklist Praktis untuk Orang Tua",
                 "<p>Pilih sesi pagi (10.00 atau 11.00 WITA) saat udara masih sejuk, siapkan kaos cepat kering, sandal bertali/sepatu air, baju ganti kering, serta <strong>handuk mandi masing-masing</strong>. Sabun, sampo, loker, dan makan siang Nasi Goreng / Mie Goreng hangat sudah tersedia seusai trip.</p>"),
            ],
            cta_h="Siapkan Liburan Keluarga Seru & Aman di Ubud",
            cta_p="Trip berangkat setiap hari pukul 10.00–17.00 WITA. Booking online sekarang untuk membuka harga spesial online termasuk makan siang & perlengkapan lengkap.",
            cta_btn="Booking Cave Tubing Keluarga",
            faq=[
                ("Berapa batas usia minimal ikut Cave Tubing Ubud Bali?", "Anak usia 3 tahun ke atas sudah bisa naik ban sendiri (single tube), sedangkan anak di bawah 3 tahun naik tandem bersama orang tua."),
                ("Apakah tetap aman saat musim hujan di Ubud?", "Ya, sangat aman! Penjaga bendungan aktif mengatur pintu air sehingga tinggi air selalu stabil setinggi lutut orang dewasa meski hujan deras."),
                ("Apakah peserta harus bisa berenang?", "Tidak perlu bisa berenang karena air stabil selutut, setiap peserta memakai pelampung & helm, dan pemandu selalu mengawal di sepanjang rute 35 menit."),
            ],
        ),
    ),
]


def build_index():
    url = f"{DOMAIN}/blog/"
    page_id = {
        "crumb.home": "Beranda",
        "bl.eyebrow": "Blog & Panduan Wisata · Tegallalang Ubud",
        "bl.h1": "Panduan <em>Cave Tubing Ubud Bali</em> &amp; Tips Liburan",
        "bl.lead": "Tips lokal mengenai rute 15 goa bersejarah Jepang di Sapat Tegallalang, panduan keamanan keluarga & musim hujan, serta ide kombinasi aktivitas sehari di Ubud.",
        "bl.cta": "Booking Cave Tubing Online",
        "bl.read": "Baca Panduan Lengkap →",
    }
    cards_html = []
    for i, a in enumerate(ARTICLES, 1):
        page_id[f"bc{i}.tag"] = a["tag_id"]
        page_id[f"bc{i}.t"] = a["card_title_id"]
        page_id[f"bc{i}.d"] = a["card_desc_id"]
        cards_html.append(f'''          <a class="blog-card reveal" href="{a["slug"]}/">
            <div class="blog-card-img">
              <img src="../assets/img/{a["img"]}" alt="{a["img_alt"]}" width="{a["img_w"]}" height="{a["img_h"]}" loading="lazy" />
            </div>
            <div class="blog-card-body">
              <span class="blog-tag" data-i18n="bc{i}.tag">{a["tag_en"]}</span>
              <h2 data-i18n="bc{i}.t">{a["card_title_en"]}</h2>
              <p data-i18n="bc{i}.d">{a["card_desc_en"]}</p>
              <span class="blog-read" data-i18n="bl.read">Read Full Guide →</span>
            </div>
          </a>''')

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Blog",
                "@id": f"{url}#blog",
                "name": "Cave Tubing Ubud Bali Travel Blog & Visitor Guides",
                "description": "Official visitor guides for Cave Tubing Ubud Bali in Sapat, Tegallalang: 15 historic Japanese caves, family & rainy season safety tips, and Ubud adventure itineraries.",
                "url": url,
                "publisher": {"@id": f"{DOMAIN}/#business"},
                "blogPost": [
                    {"@type": "BlogPosting", "headline": a["card_title_en"], "url": f"{url}{a['slug']}/", "datePublished": a["date"]}
                    for a in ARTICLES
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Cave Tubing Ubud Bali", "item": f"{DOMAIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Blog", "item": url},
                ],
            },
        ],
    }

    title_en = "Cave Tubing Ubud Bali Blog & Visitor Guides | 15 Japanese Caves"
    title_id = "Blog & Panduan Cave Tubing Ubud Bali | 15 Goa Jepang Tegallalang"
    desc = "Official travel guides for Cave Tubing Ubud Bali in Sapat, Tegallalang: inside the 15 historic Japanese caves, family & rainy season safety (ages 3+), prices & tips."

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title_en}</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#062a22" />
  <link rel="canonical" href="{url}" />
  <link rel="alternate" hreflang="en" href="{url}" />
  <link rel="alternate" hreflang="id" href="{url}?lang=id" />
  <link rel="alternate" hreflang="x-default" href="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Cave Tubing Ubud Bali" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{title_en}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{DOMAIN}/assets/img/ubud-cave-tubing-canyon.webp" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="/favicon.ico?v=2" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png?v=2" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png?v=2" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2" />
  <link rel="manifest" href="../site.webmanifest" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../assets/css/style.css?v=8" />
{BLOG_STYLE}
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
  <script>
    window.PAGE_TITLE_ID = {json.dumps(title_id, ensure_ascii=False)};
    window.PAGE_ID = {json.dumps(page_id, ensure_ascii=False)};
  </script>
</head>
<body>
  <a href="#main" class="skip-link" data-i18n="skip">Skip to content</a>
{header("../")}
  <main id="main">
    <section class="page-hero" id="top">
      <div class="container">
        <div class="page-hero-text" style="max-width:760px">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="../" data-i18n="crumb.home">Home</a><span>›</span><span>Blog</span></nav>
          <span class="eyebrow" style="color:var(--river-400)" data-i18n="bl.eyebrow">Travel Blog &amp; Guides · Tegallalang Ubud</span>
          <h1 data-i18n-html="bl.h1"><em>Cave Tubing Ubud Bali</em> Guides &amp; Travel Tips</h1>
          <p class="lead" data-i18n="bl.lead">Local insights on floating through the 15 historic Japanese caves in Sapat, Tegallalang, family &amp; rainy-season safety tips, and full-day Ubud adventure ideas.</p>
          <div class="hero-cta">
            <a href="../#booking" class="btn btn-primary" data-i18n="bl.cta">Book Cave Tubing Online</a>
          </div>
        </div>
      </div>
    </section>

    <section class="blog-wrap">
      <div class="container">
        <div class="blog-grid">
{chr(10).join(cards_html)}
        </div>
      </div>
    </section>
  </main>
{footer("../")}
  <script src="../assets/js/main.js" defer></script>
</body>
</html>
'''
    out = ROOT / "blog" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(ROOT))


def build_article(art):
    slug = art["slug"]
    url = f"{DOMAIN}/blog/{slug}/"
    en, idd = art["en"], art["id"]
    page_id = {
        "crumb.home": "Beranda",
        "ar.eyebrow": idd["eyebrow"],
        "ar.h1": idd["h1"],
        "ar.lead": idd["lead"],
        "ar.cta1": "Buka Harga Spesial Online",
        "ar.cta2": "Semua Artikel Blog",
        "ar.boxH": idd["cta_h"],
        "ar.boxP": idd["cta_p"],
        "ar.boxBtn": idd["cta_btn"],
        "sb.title": "Ringkasan Cave Tubing",
        "sb.desc": "Sapat, Tegallalang (~25 menit dari pusat Ubud) · Buka setiap hari.",
        "sb.l1": "Rute Goa", "sb.v1": "15 Goa Jepang",
        "sb.l2": "Durasi Air", "sb.v2": "~35 Menit",
        "sb.l3": "Kedalaman", "sb.v3": "Stabil Selutut",
        "sb.l4": "Usia Anak", "sb.v4": "3+ Thn (Single)",
        "sb.l5": "Makan Siang", "sb.v5": "Termasuk",
        "sb.btn": "Booking Online Sekarang",
        "faq.titleP": "Pertanyaan <span>Umum</span>",
    }
    sec_html = []
    for i, ((eh, eb), (ih, ib)) in enumerate(zip(en["sections"], idd["sections"]), 1):
        page_id[f"s{i}.h"] = ih
        page_id[f"s{i}.b"] = ib
        sec_html.append(f'            <h2 data-i18n-html="s{i}.h">{eh}</h2>\n            <div data-i18n-html="s{i}.b">{eb}</div>')

    faq_html = []
    for i, ((eq, ea), (iq, ia)) in enumerate(zip(en["faq"], idd["faq"]), 1):
        page_id[f"fq{i}"] = iq
        page_id[f"fa{i}"] = ia
        faq_html.append(f'          <details class="faq-item reveal"{" open" if i == 1 else ""}><summary data-i18n="fq{i}">{eq}</summary><p data-i18n="fa{i}">{ea}</p></details>')

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BlogPosting",
                "@id": f"{url}#article",
                "headline": art["card_title_en"],
                "description": art["desc"],
                "image": f"{DOMAIN}/assets/img/{art['img']}",
                "datePublished": art["date"],
                "dateModified": art["date"],
                "inLanguage": ["en", "id"],
                "author": {"@type": "Organization", "name": "Cave Tubing Ubud Bali", "url": f"{DOMAIN}/"},
                "publisher": {"@id": f"{DOMAIN}/#business"},
                "mainEntityOfPage": url,
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_html(a)}}
                    for q, a in en["faq"]
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Cave Tubing Ubud Bali", "item": f"{DOMAIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{DOMAIN}/blog/"},
                    {"@type": "ListItem", "position": 3, "name": art["title"], "item": url},
                ],
            },
        ],
    }

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{art["title"]}</title>
  <meta name="description" content="{art["desc"]}" />
  <meta name="keywords" content="{art["keywords"]}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#062a22" />
  <link rel="canonical" href="{url}" />
  <link rel="alternate" hreflang="en" href="{url}" />
  <link rel="alternate" hreflang="id" href="{url}?lang=id" />
  <link rel="alternate" hreflang="x-default" href="{url}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Cave Tubing Ubud Bali" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{art["title"]}" />
  <meta property="og:description" content="{art["desc"]}" />
  <meta property="og:image" content="{DOMAIN}/assets/img/{art["img"]}" />
  <meta property="article:published_time" content="{art["date"]}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="/favicon.ico?v=2" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png?v=2" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png?v=2" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2" />
  <link rel="manifest" href="../../site.webmanifest" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/style.css?v=8" />
{BLOG_STYLE}
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
  <script>
    window.PAGE_TITLE_ID = {json.dumps(art["title_id"], ensure_ascii=False)};
    window.PAGE_ID = {json.dumps(page_id, ensure_ascii=False)};
  </script>
</head>
<body>
  <a href="#main" class="skip-link" data-i18n="skip">Skip to content</a>
{header("../../")}
  <main id="main">
    <section class="page-hero" id="top">
      <div class="container page-hero-grid">
        <div class="page-hero-text">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="../../" data-i18n="crumb.home">Home</a><span>›</span><a href="../">Blog</a><span>›</span><span>Guide</span></nav>
          <span class="eyebrow" style="color:var(--river-400)" data-i18n="ar.eyebrow">{en["eyebrow"]}</span>
          <h1 data-i18n-html="ar.h1">{en["h1"]}</h1>
          <p class="lead" data-i18n="ar.lead">{en["lead"]}</p>
          <div class="hero-cta">
            <a href="../../#booking" class="btn btn-primary" data-i18n="ar.cta1">Unlock Special Online Rate</a>
            <a href="../" class="btn btn-ghost" data-i18n="ar.cta2">All Blog Guides</a>
          </div>
        </div>
        <div class="page-hero-media">
          <img class="main" src="../../assets/img/{art["img"]}" alt="{art["img_alt"]}" width="{art["img_w"]}" height="{art["img_h"]}" fetchpriority="high" />
          <img class="inset" src="../../assets/img/{art["inset"]}" alt="{art["inset_alt"]}" width="{art["inset_w"]}" height="{art["inset_h"]}" loading="lazy" />
        </div>
      </div>
    </section>

    <section class="blog-wrap">
      <div class="container article-layout">
        <article class="article-prose">
{chr(10).join(sec_html)}
          <div class="article-box">
            <h3 data-i18n="ar.boxH">{en["cta_h"]}</h3>
            <p data-i18n="ar.boxP">{en["cta_p"]}</p>
            <a href="../../#booking" class="btn btn-primary" data-i18n="ar.boxBtn">{en["cta_btn"]}</a>
          </div>
        </article>

        <aside class="side-box">
          <h3 data-i18n="sb.title">Cave Tubing Quick Facts</h3>
          <p data-i18n="sb.desc">Sapat, Tegallalang (~25 min north of central Ubud) · Open daily.</p>
          <ul class="side-list">
            <li><span data-i18n="sb.l1">Cave Route</span><strong data-i18n="sb.v1">15 Japanese Caves</strong></li>
            <li><span data-i18n="sb.l2">Water Time</span><strong data-i18n="sb.v2">~35 Minutes</strong></li>
            <li><span data-i18n="sb.l3">Water Depth</span><strong data-i18n="sb.v3">Steady Knee-Deep</strong></li>
            <li><span data-i18n="sb.l4">Kids Policy</span><strong data-i18n="sb.v4">Ages 3+ (Single)</strong></li>
            <li><span data-i18n="sb.l5">Lunch &amp; Gear</span><strong data-i18n="sb.v5">Included</strong></li>
          </ul>
          <a href="../../#booking" class="btn btn-primary btn-block" data-i18n="sb.btn">Book Online Now</a>
        </aside>
      </div>
    </section>

    <section class="faq" id="faq">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">FAQ</span>
          <h2 data-i18n-html="faq.titleP">Frequently <span>Asked</span></h2>
        </div>
        <div class="faq-list">
{chr(10).join(faq_html)}
        </div>
      </div>
    </section>
  </main>
{footer("../../")}
  <script src="../../assets/js/main.js" defer></script>
</body>
</html>
'''
    out = ROOT / "blog" / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    build_index()
    for article in ARTICLES:
        build_article(article)

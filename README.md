# Cave Tubing Ubud Bali — www.nukuwera.com

Website resmi bertema **Cave Tubing Ubud Bali**, berlokasi di Sapat, Tegallalang, dekat Ubud, Bali.

- **Domain utama (Canonical SEO):** `https://www.nukuwera.com/`
- **Semua foto & logo** menggunakan format **WebP** optimal dengan emblem orisinal bebas copyright.
- **Harga Publish Rate resmi (per orang):**

| Aktivitas / Paket | Halaman | Foreigner (Publish Rate) | Domestik / Lokal (KTP / KITAS) |
|---|---|---|---|
| Cave Tubing (15 Goa) — Booking Online | `/` | 🔒 Harga Spesial Online | 🔒 Harga Spesial Online |
| Cave Tubing (15 Goa) | `/` | IDR 600.000 | IDR 300.000 |
| Village Cycling | `/cycling/` | IDR 650.000 | IDR 500.000 |
| Jungle View Swing | `/swing/` | IDR 290.000 | IDR 300.000 |
| Village Trekking | `/trekking/` | IDR 400.000 | IDR 300.000 |
| Swing + Cave Tubing | `/` | IDR 850.000 | IDR 550.000 |
| Cycling + Cave Tubing | `/` | IDR 1.200.000 | IDR 750.000 |
| Trekking + Cave Tubing | `/` | IDR 900.000 | IDR 550.000 |

- Inklusi Cave Tubing: durasi di air 35 menit, usia 3 tahun ke atas sudah bisa main sendiri (single tube) & di bawah 3 tahun tandem bersama orang tua, debit air selalu stabil selutut orang dewasa walau hujan deras (diatur penjaga dam air), makan siang di akhir trip (Nasi Goreng atau Mie Goreng), perlengkapan keselamatan standar, loker, ruang ganti, shower, shampo & sabun, pemandu profesional, dan cover asuransi. (Bath towel / handuk mandi tamu bawa sendiri.)
- Khusus harga Domestik / Lokal wajib menunjukkan KTP atau KITAS asli saat check-in.
- Pembatalan di hari yang sama untuk Village Cycling & Village Trekking dikenakan biaya pembatalan.
- Halaman Swing/Cycling/Trekking dibuat oleh `tools/build_activity_pages.py` (edit teks/harga di sana lalu jalankan `python3 tools/build_activity_pages.py`).

- **Kontak resmi:**
  - WhatsApp: `+62 851-5661-1770`
  - Email: `gatotmananta@gmail.com`
  - Google Maps: `https://goo.gl/maps/nNQYxbjagBYTRiNw6`

## Optimasi SEO — Tren Cave Tubing Bali (Terpusat di `www.nukuwera.com`)

1. **Konsolidasi Canonical ke `www`:** Semua tag `canonical`, `hreflang` (EN & ID), Open Graph, Twitter Card, JSON-LD, `robots.txt`, dan `sitemap.xml` mengarah ke `https://www.nukuwera.com/`.
2. **Redirect 301 Non-WWW → WWW + Anti-Duplikat `.pages.dev`:**
   - [functions/_middleware.js](functions/_middleware.js) otomatis melakukan redirect **HTTP 301** dari `nukuwera.com` (HTTP/HTTPS) ke `https://www.nukuwera.com` (path & query string tetap terjaga), sekaligus memberi header `X-Robots-Tag: noindex, nofollow` pada URL `*.pages.dev` agar Google hanya mengindeks domain `www.nukuwera.com`.
3. **Structured Data (JSON-LD `@graph`):** `WebSite`, `TouristAttraction` / `SportsActivityLocation` / `LocalBusiness`, `OfferCatalog`, `FAQPage`, dan `BreadcrumbList`.
4. **Editorial SEO & Perbandingan:** Bagian *Ubud Cave Tubing Guide* lengkap dengan kisah 15 goa kolonial Jepang, tabel perbandingan *Cave Tubing vs. Rafting*, serta aktivitas combo (Jungle Swing, Cycling/Trekking, Pandawa Ubud Cafe).
5. **Image SEO & Core Web Vitals:** 100% WebP, nama file deskriptif, `width`/`height` eksplisit, dan `<image:image>` pada `sitemap.xml`.

## Struktur File

```
index.html
robots.txt
sitemap.xml
site.webmanifest
_headers
functions/_middleware.js # Redirect 301 non-www -> www & noindex *.pages.dev
assets/css/style.css
assets/js/main.js
assets/img/*.webp        # Foto & logo WebP optimal
tools/convert_to_webp.py
```

## Panduan Hosting: Dewaweb + GitHub + Cloudflare Pages (Redirect Non-WWW → WWW)

### 1. Push ke GitHub
```bash
cd nukuwera-tubing
git init && git add . && git commit -m "Website Cave Tubing Ubud Bali"
git branch -M main
git remote add origin https://github.com/USERNAME/nukuwera-tubing.git
git push -u origin main
```

### 2. Deploy di Cloudflare Pages
1. Buka Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
2. Pilih repository GitHub Anda.
3. Pengaturan build:
   - Framework preset: **None**
   - Build command: *(kosongkan)*
   - Build output directory: `/`
4. Klik **Save and Deploy**.

### 3. Sambungkan Domain Dewaweb ke Cloudflare
1. Di Cloudflare Dashboard → klik **Add a domain** → masukkan `nukuwera.com` → pilih paket **Free**.
2. Cloudflare akan menampilkan 2 **Nameserver** (contoh: `ada.ns.cloudflare.com` & `bob.ns.cloudflare.com`).
3. Login ke **Client Area Dewaweb** → **Domains** → pilih `nukuwera.com` → **Nameservers** → pilih **Use custom nameservers** → masukkan 2 nameserver Cloudflare tadi → **Change Nameservers**.
4. Tunggu propagasi (biasanya 15 menit – 2 jam) sampai status domain di Cloudflare menjadi **Active**.

### 4. Pasang Custom Domain & Redirect 301 Non-WWW → WWW
Pilih **salah satu** (Cara 1 adalah standar resmi Cloudflare dan paling cepat di Edge):

#### Cara 1 (Direkomendasikan): Custom Domain `www` + Cloudflare Redirect Rule
1. Di Cloudflare Pages → buka project Anda → tab **Custom domains** → **Set up a custom domain** → masukkan `www.nukuwera.com` → **Activate domain** (Cloudflare otomatis membuat CNAME `www`).
2. Buka menu domain `nukuwera.com` → **DNS** → **Records** → tambah record dummy untuk non-www:
   - Type: `A`
   - Name: `@`
   - IPv4 address: `192.0.2.1`
   - Proxy status: **Proxied (awan oranye)** → **Save**.
3. Buka **Rules** → **Overview** (atau **Redirect Rules**) → **Create rule**:
   - Rule name: `Redirect non-www to www`
   - When incoming requests match: **Custom filter expression** → Field: `Hostname` | Operator: `equals` | Value: `nukuwera.com`
   - URL redirect: Type **Dynamic** → Expression:
     `concat("https://www.nukuwera.com", http.request.uri.path)`
   - Status code: **301**
   - Centang **Preserve query string** → **Deploy**.
4. Di menu **SSL/TLS** → **Edge Certificates** → aktifkan **Always Use HTTPS**.

#### Cara 2 (Alternatif via Custom Domain ganda + `_middleware.js`)
Jika Anda menghubungkan **kedua** domain (`www.nukuwera.com` **dan** `nukuwera.com`) di tab **Custom domains** Cloudflare Pages, file `functions/_middleware.js` yang sudah ada di repo ini otomatis menangani redirect **301** dari `nukuwera.com` ke `https://www.nukuwera.com`!

### 5. Verifikasi Redirect & Google Search Console
- Cek di terminal:
  ```bash
  curl -I https://nukuwera.com
  ```
  Pastikan muncul `301` dan `location: https://www.nukuwera.com/`.
- Daftarkan properti **`https://www.nukuwera.com/`** di **Google Search Console**, lalu kirim sitemap:
  `https://www.nukuwera.com/sitemap.xml`

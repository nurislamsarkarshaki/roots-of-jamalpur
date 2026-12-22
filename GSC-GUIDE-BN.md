# Google Search Console — Roots of Jamalpur (বাংলা গাইড)

**সাইট:** https://roots-of-jamalpur.pages.dev
**সাইটম্যাপ:** https://roots-of-jamalpur.pages.dev/sitemap.xml (২১৯টি URL)
**তারিখ:** ১৪ ডিসেম্বর ২০২৬

---

## ১. কেন Search Console দরকার?

Search Console (GSC) হলো Google-এর ফ্রি টুল — এতে সাইট যুক্ত করলে Google জানতে পারে
সাইটটি আছে, কোন পেজ সূচিবদ্ধ (indexed) হয়েছে, কোনো সমস্যা আছে কি না, এবং মানুষ
কোন শব্দ লিখে সাইটটি খুঁজে পাচ্ছে। **সাইট যুক্ত না করলে Google ধীরে ধীরে নিজে
খুঁজে পাবে, কিন্তু তাতে অনেক বেশি সময় লাগবে।**

---

## ২. যাচাইকরণ (Verification) — সাকির নিজের Google অ্যাকাউন্টেই করতে হবে

GSC-তে সাইটের মালিকানা প্রমাণ করতে হলে **সাকির নিজের Google অ্যাকাউন্টে**
(যেটা দিয়ে YouTube চ্যানেল খোলা — nurislamsarkarshaki9@gmail.com) লগইন করে
যাচাই করতে হবে। এটা Muse-এর পক্ষে করা সম্ভব নয় — Google অ্যাকাউন্টের
পাসওয়ার্ড Muse জানে না, জানতেও চায় না।

### ধাপ ১ — Property তৈরি
1. https://search.google.com/search-console খুলুন (নিজের Google অ্যাকাউন্টে লগইন করা থাকতে হবে)।
2. বাম উপরে **"Add property"** / **"প্রপার্টি যোগ করুন"**-এ ক্লিক করুন।
3. **"URL prefix"** বেছে নিন (ডোমেইন প্রপার্টি নয় — আমাদের ডোমেইন কেনা নেই)।
4. ঠিক এই URL-টি লিখুন (শেষে স্ল্যাশ ছাড়া):
   `https://roots-of-jamalpur.pages.dev`
5. **Continue** চাপুন।

### ধাপ ২ — মালিকানা যাচাই (দুটি উপায়, যেকোনো একটিই যথেষ্ট)

**উপায় ক — HTML ফাইল (সহজ)**
1. Google একটি ফাইলের নাম দেবে, যেমন `google1234abcd5678.html`।
2. সেই ফাইলের নামটি Muse-কে পাঠিয়ে দিন — Muse ফাইলটি বানিয়ে সাইটে বসিয়ে
   নতুন করে ডেপ্লয় করবে (৫–১০ মিনিটের কাজ)।
3. তারপর GSC-তে **"Verify"** চাপুন।

**উপায় খ — Meta tag (আরও সহজ)**
1. Google একটি কোড দেবে, যেমন `google-site-verification=AbCdEfGh123456`।
2. শুধু কোডের মানটি (AbCdEfGh123456 অংশটুকু) Muse-কে পাঠিয়ে দিন।
3. Muse সাইটের সেটিংসে কোডটি বসিয়ে নতুন করে ডেপ্লয় করবে — সাইটে
   এই ব্যবস্থা আগে থেকেই তৈরি আছে (`ROJ_CONFIG.searchConsoleVerification`)।
4. তারপর GSC-তে **"Verify"** চাপুন।

> ⚠️ **সতর্কতা:** Google-এর দেওয়া ফাইল বা কোড ছাড়া অন্য কোনো কোড/টোকেন
> সাইটে বসানো হয়নি। যাচাই না হওয়া পর্যন্ত কেউ "সাইট Google-এ যুক্ত হয়েছে"
> বলে দাবি করলে বিশ্বাস করবেন না।

---

## ৩. সাইটম্যাপ জমা দেওয়া (যাচাই শেষ হলে)

1. GSC-তে বাম মেনু থেকে **"Sitemaps"** খুলুন।
2. "Add a new sitemap"-এ শুধু এইটুকু লিখুন:
   `sitemap.xml`
3. **Submit** চাপুন। (সম্পূর্ণ ঠিকানা: https://roots-of-jamalpur.pages.dev/sitemap.xml)

---

## ৪. URL Inspection — সবচেয়ে গুরুত্বপূর্ণ পেজগুলো আগে (অগ্রাধিকার তালিকা)

GSC-তে উপরের সার্চ বারে URL লিখে **Enter** চাপুন, তারপর **"Request indexing"**
করুন। এই ক্রমে করুন:

**প্রথম দিন:**
1. https://roots-of-jamalpur.pages.dev/
2. https://roots-of-jamalpur.pages.dev/bn/
3. https://roots-of-jamalpur.pages.dev/en/

**পরের দিনগুলো (৭টি উপজেলা):**
4. https://roots-of-jamalpur.pages.dev/bn/upazila/jamalpur-sadar/
5. https://roots-of-jamalpur.pages.dev/bn/upazila/melandaha/
6. https://roots-of-jamalpur.pages.dev/bn/upazila/islampur/
7. https://roots-of-jamalpur.pages.dev/bn/upazila/dewanganj/
8. https://roots-of-jamalpur.pages.dev/bn/upazila/bakshiganj/
9. https://roots-of-jamalpur.pages.dev/bn/upazila/madarganj/
10. https://roots-of-jamalpur.pages.dev/bn/upazila/sarishabari/

**তারপর (বড় ক্যাটাগরি):**
11. https://roots-of-jamalpur.pages.dev/bn/category/news/
12. https://roots-of-jamalpur.pages.dev/bn/category/history/
13. https://roots-of-jamalpur.pages.dev/bn/category/tourism/
14. https://roots-of-jamalpur.pages.dev/bn/category/food/
15. https://roots-of-jamalpur.pages.dev/bn/category/jobs/
16. https://roots-of-jamalpur.pages.dev/bn/category/market/
17. https://roots-of-jamalpur.pages.dev/bn/category/places/
18. https://roots-of-jamalpur.pages.dev/bn/story/nakshi-kantha/
19. https://roots-of-jamalpur.pages.dev/bn/story/name-of-jamalpur/
20. https://roots-of-jamalpur.pages.dev/bn/story/rail-and-river/

> বাকি ১৯৯টি URL সাইটম্যাপ থেকেই Google খুঁজে নেবে — একে একে সব জমা
> দেওয়ার দরকার নেই। প্রতিদিন ১০টির বেশি "Request indexing" না করাই ভালো।

---

## ৫. সৎ সময়সূচি (কোনো মিথ্যা প্রতিশ্রুতি নয়)

| বিষয় | সময় |
|---|---|
| যাচাই (Verification) | যেদিন করবেন, সেদিনই |
| সাইটম্যাপ পড়া শুরু | ১–৩ দিন |
| প্রথম পেজ Google-এ দেখা যাওয়া | ৩–১৪ দিন |
| বেশিরভাগ পেজ সূচিবদ্ধ হওয়া | ২–৬ সপ্তাহ |
| "জামালপুর" জাতীয় শব্দে ভালো র‍্যাঙ্ক | ২–৬ মাস (নতুন কনটেন্ট + নিয়মিত আপডেট লাগবে) |

**SEO প্রস্তুতি র‍্যাঙ্ক পাওয়ার সম্ভাবনা বাড়ায়, কিন্তু র‍্যাঙ্ক দেওয়ার
সিদ্ধান্ত Google-এর।** কেউ "প্রথম পেজে/এক নম্বরে এনে দেবো" বললে সেটা
মিথ্যা প্রতিশ্রুতি — এমন সার্ভিসের জন্য টাকা দেবেন না।

---

## ৬. যাচাইয়ের পর নিয়মিত যা দেখবেন (সপ্তাহে একবার)

- **Pages** → কতটি পেজ Indexed, কতটি "Not indexed" (কারণসহ দেখায়)।
- **Performance** → কোন শব্দে মানুষ সাইট খুঁজে পাচ্ছে, কত ক্লিক আসছে।
- **Core Web Vitals** → মোবাইলে সাইটের গতি ঠিক আছে কি না।
- নতুন ভিডিও/খবর/চাকরির পোস্ট দিলে সাইটম্যাপ নিজে থেকেই আপডেট হয় না —
  বড় আপডেটের পর Muse-কে বলুন, সাইটম্যাপ আবার তৈরি করে দেবে।

---

## ৭. সাকির কাছ থেকে যা লাগবে (শুধু এটুকুই)

1. **নিজের Google অ্যাকাউন্টে লগইন করে** উপরের ধাপ ১–২ করা (Property তৈরি +
   যাচাই) — অথবা Google-এর দেওয়া **ফাইলের নাম / meta-tag কোডটি** Muse-কে
   পাঠিয়ে দেওয়া। এটাই একমাত্র কাজ যা সাকিকেই করতে হবে।
2. সাইটম্যাপ জমা দেওয়া (ধাপ ৩) — এটাও সাকি নিজে করবেন, অথবা Muse-কে
   বললে ধাপে ধাপে দেখিয়ে দেওয়া হবে।

এর বাইরে আর কিছু লাগবে না — কোনো টাকা, ডোমেইন বা পেইড সার্ভিস নয়।

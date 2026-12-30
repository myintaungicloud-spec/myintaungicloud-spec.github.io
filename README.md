# Books for you — Website v0.2

မြန်မာစာအုပ်၊ သတင်းစာ၊ ဂျာနယ်၊ မဂ္ဂဇင်းတွေ စုထားတဲ့ website ပါ။
MMBookshelf ပုံစံ — စာအုပ်အမည်/စာရေးသူ/အမျိုးအစားနဲ့ ရှာတာ၊ စာရေးသူစာရင်း၊
အမျိုးအစားစာရင်း၊ အကြိုက်ဆုံးသိမ်းတာ၊ Download လုပ်ထားတဲ့စာရင်း၊
သူငယ်ချင်းကို Share လုပ်တာတွေ ပါပါတယ်။ စာအုပ်ထောင်ချီ ထည့်ထားလည်း
တစ်ခါပြရင် အအုပ် ၆၀ စီ ပြပေးလို့ page မလေးပါဘူး။

- Telegram Channel: https://t.me/sirbooksforyou
- Telegram Bot: @Booksforyou_epub_bot

## ဖိုင်များ

| ဖိုင် | အသုံးဝင်ပုံ |
|---|---|
| `index.html` | ပင်မ website |
| `admin.html` | စာအုပ်အသစ် တစ်အုပ်ချင်း ထည့်ရန် form |
| `catalog.json` | စာအုပ်စာရင်း အားလုံး (ဒီဖိုင်ကို ပြင်ရင် site ပြောင်းတယ်) |
| `covers/` | မျက်နှာဖုံးပုံတွေ တင်ထားရန် folder |
| `tools/add_books.py` | CSV ကနေ စာအုပ်အများကြီး တစ်ခါတည်း ထည့်ရန် |
| `tools/books_template.csv` | CSV နမူနာပုံစံ |
| `manifest.json` / `sw.js` | ဖုန်း home screen မှာ app လို သွင်းရန်နဲ့ offline သုံးရန် |
| `Books-for-you-app-v0.1.apk` | Android App download |

## စာအုပ်အသစ် ထည့်နည်း

### နည်း ၁ — တစ်အုပ်ချင်း (admin.html)

1. Website ရဲ့ `admin.html` ကို ဖွင့်ပါ (ဥပမာ `https://…/admin.html`)။
2. စာအုပ်အမည်၊ စာရေးသူ စတာတွေ ဖြည့်ပြီး **Entry ထုတ်ရန်** နှိပ်ပါ။
3. ရလာတဲ့ JSON ကို **Copy** လုပ်ပြီး `catalog.json` ရဲ့ `"books": [ … ]`
   စာရင်းထဲမှာ ကော်မာ (,) ခံပြီး ကပ်ထည့်ပါ။
4. GitHub မှာ Commit / Push လုပ်လိုက်ရင် website မှာ တန်းပေါ်လာပါမယ်။

### နည်း ၂ — အများကြီး တစ်ခါတည်း (CSV)

1. `tools/books_template.csv` ကို copy ကူးပြီး Excel / Google Sheets မှာ
   စာအုပ်တွေ တစ်တန်းစီ ဖြည့်ပါ။
2. အောက်က command ကို run ပါ:

   ```
   python3 tools/add_books.py books.csv --catalog catalog.json
   ```

3. `catalog.json` ထဲကို အသစ်တွေ ပေါင်းထည့်ပေးပါမယ်။ id ထပ်နေတဲ့
   စာအုပ်တွေကို အလိုအလျောက် ကျော်သွားပါတယ် (duplicate မဖြစ်ပါ)။
4. Commit / Push လုပ်ပါ။

### catalog.json field များ

| Field | ရှင်းလင်းချက် |
|---|---|
| `id` | စာအုပ်ရဲ့ သီးသန့်အမှတ် (အင်္ဂလိပ်စာလုံးနဲ့ `-` သာ၊ ထပ်လို့ မရ) |
| `title` | စာအုပ်အမည် |
| `author` | စာရေးသူ |
| `category` | အမျိုးအစား (ဘာသာပြန် / ဝတ္ထု / သမိုင်း / သုတ / ကလေး စသည်) |
| `type` | စာအုပ် / သတင်းစာ / ဂျာနယ် / မဂ္ဂဇင်း |
| `format` | EPUB / PDF |
| `cover_url` | မျက်နှာဖုံးပုံ link (`covers/ပုံ.jpg` သို့မဟုတ် https link၊ အလွတ်ရတယ်) |
| `download_url` | ဖိုင် တိုက်ရိုက် download link (အလွတ်ထားရင် Telegram သုံးတယ်) |
| `telegram_url` | Telegram bot/channel link |
| `description` | အကျဉ်းချုပ် (အလွတ်ရတယ်) |
| `downloads` | download အကြိမ်ရေ (လူကြိုက်များသော အစီအစဉ်အတွက်) |
| `added_at` | တင်တဲ့နေ့ `YYYY-MM-DD` |

ဥပမာ entry တစ်ခု:

```json
{
  "id": "thukha-myo-taw",
  "title": "သုခမြို့တော်",
  "author": "မြသန်းတင့်",
  "category": "ဘာသာပြန်",
  "type": "စာအုပ်",
  "format": "EPUB",
  "cover_url": "covers/thukha-myo-taw.jpg",
  "download_url": "",
  "telegram_url": "https://t.me/Booksforyou_epub_bot",
  "description": "",
  "downloads": 0,
  "added_at": "2026-12-29"
}
```

## စာအုပ်ထောင်ချီ အတွက် အကြံပြုချက်

GitHub Pages က static website ပဲ ဖြစ်လို့ စာအုပ်ဖိုင်တွေကိုယ်တိုင်
(EPUB/PDF) ကို repo ထဲ အများကြီး မတင်သင့်ပါဘူး — repo လေးပြီး
limit ထိနိုင်ပါတယ်။ အကောင်းဆုံး နည်းက:

- **မျက်နှာဖုံးပုံများ** → repo ရဲ့ `covers/` folder ထဲ တင်ပါ (ပုံသေးသေး
  JPG, တစ်ပုံ 100–200 KB လောက် ဆိုရင် ထောင်ချီ ရပါတယ်)။
- **စာအုပ်ဖိုင်များ (EPUB/PDF)** → Telegram bot/channel မှာ တင်ပြီး
  `telegram_url` ချိတ်ပါ၊ ဒါမှမဟုတ် တခြား file storage မှာ တင်ပြီး
  `download_url` မှာ link ထည့်ပါ။
- **စာရင်း** → `catalog.json` တစ်ခုတည်းနဲ့ ထောင်ချီ ကိုင်တွယ်နိုင်ပါတယ်။
  Website က တစ်ခါပြရင် အအုပ် ၆၀ စီ ပြပြီး "နောက်ထပ် ပြရန်" ခလုတ်နဲ့
  ဆက်ပြပေးလို့ မလေးပါဘူး။

## Website တင်နည်း (Deploy)

### GitHub Pages (free)

1. GitHub မှာ repo အသစ် ဖွင့်ပြီး ဒီ folder ထဲက ဖိုင်တွေ အားလုံး တင်ပါ
   (push လုပ်ပါ)။
2. Repo ရဲ့ **Settings → Pages** ကို သွားပါ။
3. **Source** မှာ `Deploy from a branch`၊ Branch မှာ `main` နဲ့ `/ (root)`
   ရွေးပြီး **Save** နှိပ်ပါ။
4. ခဏနေရင် `https://<username>.github.io/<repo>/` ဆိုတဲ့ link နဲ့
   website တက်လာပါမယ်။
5. နောက်ပိုင်း စာအုပ်အသစ် ထည့်တိုင်း `catalog.json` ပြင်ပြီး push
   လုပ်ရုံပါပဲ — site အလိုအလျောက် update ဖြစ်ပါတယ်။

### Cloudflare Pages (free)

1. Cloudflare dashboard မှာ **Workers & Pages → Create → Pages** ကို ရွေးပါ။
2. GitHub repo နဲ့ ချိတ်တာ (push တိုင်း အလိုအလျောက် deploy) ဒါမှမဟုတ်
   zip ဖိုင်ကို တိုက်ရိုက် upload လုပ်တာ နှစ်မျိုးလုံး ရပါတယ်။
3. Build command အလွတ်ထားပြီး output folder ကို root (`/`) ထားပါ။
4. `https://<project>.pages.dev` link နဲ့ တက်လာပါမယ်။
   (`_headers` ဖိုင်က APK download အတွက် ပါပြီးသားပါ။)

## Version

- v0.2 (2026-12-30): MMBookshelf ပုံစံ — type filter (စာအုပ်/သတင်းစာ/
  ဂျာနယ်/မဂ္ဂဇင်း)၊ စာရေးသူစာရင်း၊ အမျိုးအစားစာရင်း၊ အကြိုက်ဆုံး၊
  Download လုပ်ထားသောစာရင်း၊ Share link (`?book=<id>`)၊
  အအုပ် ၆၀ စီ load-more၊ admin.html၊ CSV bulk-add tool။
- v0.1: ပထမဆုံး website (ရှာဖွေမှု၊ အမျိုးအစား၊ အကြိုက်ဆုံး၊ APK banner)။

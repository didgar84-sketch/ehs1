#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
translate.py
تبدیل متن‌های انگلیسی داخل HTML به فارسی، بدون حذف هیچ بخش دیگری.

روش استفاده:
    python translate.py index.en.html index.html

پیش‌فرض‌ها:
    ورودی:  index.en.html
    خروجی:  index.html
"""
from __future__ import annotations
import sys
from pathlib import Path

REPLACEMENTS: list[tuple[str, str]] = [
    # SEO / Head
    ("The Ritz London | Luxury 5-Star Hotel in Mayfair", "هتل ریتز لندن | هتل لوکس ۵ ستاره در می‌فیر"),
    ("Discover the elegance of The Ritz London, a 5-star luxury hotel with British charm, Michelin starred dining, and personalised service.",
     "ظرافت و شکوه هتل ریتز لندن را کشف کنید؛ هتلی لوکس و پنج‌ستاره با جذابیت بریتانیایی، رستوران‌داری ستاره‌دار میشلن و خدمات شخصی‌سازی‌شده."),

    # Menu / Nav items
    ("Book a Suite", "رزرو سوئیت"),
    ("Book a Room", "رزرو اتاق"),
    ("DINE WITH US", "در کنار ما غذا بخورید"),
    ("Dine with us", "در کنار ما غذا بخورید"),
    ("ABOUT THE RITZ", "درباره ریتز"),
    ("About the Ritz", "درباره ریتز"),
    ("Find an Offer", "یافتن پیشنهاد"),
    ("CONTACT US", "تماس با ما"),
    ("FIND US", "مکان‌یابی"),
    ("GALLERY", "گالری"),
    ("CAREERS", "فرصت‌های شغلی"),
    ("GIFT VOUCHERS", "کارت‌های هدیه"),
    ("RITZ GIFTS", "هدایای ریتز"),
    ("MEDIA CENTRE", "مرکز رسانه"),
    ("Overview", "نمای کلی"),
    ("History", "تاریخچه"),
    ("Junior Suite", "سوئیت جونیور"),
    ("Junior Suites", "سوئیت‌های جونیور"),
    ("Deluxe Suites", "سوئیت‌های دلوکس"),
    ("Suites Offers", "پیشنهادهای سوئیت"),
    ("Rooms Offers", "پیشنهادهای اتاق"),
    ("Dining Offers", "پیشنهادهای غذاخوری"),
    ("Suites and Room Offers", "پیشنهادهای سوئیت و اتاق"),
    ("Superior King", "کینگ سوپریور"),
    ("Deluxe King", "کینگ دلوکس"),
    ("Afternoon Tea", "چای عصرانه"),
    ("The Ritz Restaurant", "رستوران ریتز"),
    ("The Ritz Room", "اتاق ریتز"),
    ("The Rivoli Bar", "بار ریولی"),
    ("The Caviar &amp; Champagne Experience", "تجربه خاویار و شامپاین"),
    ("Cigar Shop at The Ritz", "فروشگاه سیگار ریتز"),
    ("Special treats for children", "پذیرایی ویژه برای کودکان"),
    ("The Ritz Chauffeur Service", "سرویس راننده اختصاصی ریتز"),
    ("The Ritz Butler Service", "سرویس پیشخدمت اختصاصی ریتز"),
    ("The Ritz Journal", "ژورنال ریتز"),
    ("Green policy", "سیاست‌های سبز"),
    ("FAQ", "سؤالات متداول"),
    ("Accessibility", "دسترس‌پذیری"),
    ("Policies and statements", "سیاست‌ها و بیانیه‌ها"),
    ("T&#038;Cs", "شرایط و ضوابط"),
    ("Leader&#8217;s Club login", "ورود به باشگاه لیدرز"),

    # Common buttons / labels
    ("READ MORE", "بیشتر بخوانید"),
    ("Find Out More", "اطلاعات بیشتر"),
    ("FIND OUT MORE", "اطلاعات بیشتر"),
    ("Book now", "رزرو کنید"),
    ("book now", "رزرو کنید"),
    ("Open menu", "باز کردن منو"),
    ("Sign up", "ثبت‌نام"),
    ("Email Address", "آدرس ایمیل"),
    ("Your Email address", "آدرس ایمیل شما"),
    ("Submit", "ارسال"),
    ("Day", "روز"),
    ("Month", "ماه"),
    ("Year", "سال"),
    ("Please verify you are over 18 years of age:", "لطفاً تأیید کنید که بالای ۱۸ سال سن دارید:"),

    # Footer / misc
    ("United Kingdom", "بریتانیا"),
    ("We've got plenty of news,<br> be the first to read all about it", "خبرهای زیادی داریم،<br> اولین نفری باشید که همه را می‌خواند"),
    ("Powered by Curator.io", "با پشتیبانی Curator.io"),
    ("Instagram", "اینستاگرام"),
]

# Longer body copy (high-impact)
LONG_REPLACEMENTS: list[tuple[str, str]] = [
    ("We offer several spacious hotel suites in London, featuring elegant bedrooms and adjoining living and dining areas.",
     "چندین سوئیت جادار در لندن ارائه می‌دهیم؛ با اتاق‌خواب‌های شیک و فضاهای نشیمن و ناهارخوریِ متصل."),
    ("Our beautifully adorned Junior Mayfair suites are situated in the vibrant centre of London’s Piccadilly, showcasing cosy fireplaces and spacious, comfortable sofas.",
     "سوئیت‌های جونیورِ می‌فیرِ ما با دکوراسیونی زیبا در قلب پرجنب‌وجوش پیکادیلیِ لندن قرار دارند و با شومینه‌های دنج و کاناپه‌های بزرگ و راحت، فضایی گرم و دل‌نشین می‌سازند."),
    ("Experience the pinnacle of luxury with our stunning Deluxe Suites, where a royal yet calming atmosphere embraces you.",
     "اوج لوکس‌بودن را در سوئیت‌های دلوکسِ خیره‌کننده‌مان تجربه کنید؛ جایی که فضایی شاهانه اما آرامش‌بخش شما را در بر می‌گیرد."),
    ("Our luxury hotel offers exclusive suites designed for comfort and indulgence. These suites feature spacious accommodations and personalised service.",
     "هتل لوکس ما سوئیت‌های ویژه‌ای را برای آسایش و لذت طراحی کرده است؛ با فضای اقامتیِ جادار و خدمات شخصی‌سازی‌شده."),
    ("For more than a century, we have been delivering exceptional personalised service to our guests, whether they choose our family rooms or one of our luxurious Signature Suites.",
     "بیش از یک قرن است که خدمات شخصی‌سازی‌شده و کم‌نظیر به میهمانان‌مان ارائه می‌کنیم؛ چه اتاق‌های خانوادگی را انتخاب کنند و چه یکی از سوئیت‌های امضای لوکس ما را."),
    ("Experience luxury in our five-star hotel rooms, perfect for a city break in Mayfair, a romantic getaway, or business trips. Enjoy a true haven that goes beyond an ordinary hotel stay in London.",
     "لوکس‌بودن را در اتاق‌های هتل پنج‌ستاره ما تجربه کنید؛ ایده‌آل برای یک سفر کوتاه در می‌فیر، یک فرار عاشقانه، یا سفرهای کاری. از پناهگاهی واقعی لذت ببرید که فراتر از یک اقامت معمولی در لندن است."),
    ("The generously sized Superior King Room features comfortable living spaces and exquisite marble bathrooms.",
     "اتاق کینگ سوپریور با ابعادی سخاوتمندانه، فضای نشیمن راحت و حمام‌های مرمریِ بسیار چشم‌نواز دارد."),
    ("Our luxurious Deluxe King Rooms provide stunning views of the vibrant Piccadilly, giving you the ultimate London experience.",
     "اتاق‌های لوکس کینگ دلوکسِ ما چشم‌اندازهای خیره‌کننده‌ای از پیکادیلیِ پرجنب‌وجوش ارائه می‌دهند تا تجربه‌ای تمام‌عیار از لندن داشته باشید."),
    ("Our luxury hotel offers an exclusive selection of rooms designed for comfort and indulgence. These rooms feature spacious accommodations and personalised service.",
     "هتل لوکس ما مجموعه‌ای منتخب از اتاق‌ها را برای آسایش و لذت طراحی کرده است؛ با فضای اقامتیِ جادار و خدمات شخصی‌سازی‌شده."),
    ("Experience fine dining at The Ritz, featuring a Two Michelin Star restaurant, traditional Afternoon Tea, and exquisite signature cocktails.",
     "غذاخوریِ سطح‌بالا را در ریتز تجربه کنید؛ با رستورانی دو ستاره میشلن، چای عصرانه سنتی و کوکتل‌های امضای دل‌انگیز."),
    ("Indulge in an exceptional dining experience at The Ritz, home to a Two Michelin Star restaurant, delightful Afternoon Tea, and handcrafted signature cocktails.",
     "از تجربه‌ای استثنایی از غذاخوری در ریتز لذت ببرید؛ خانه‌ی رستورانی دو ستاره میشلن، چای عصرانه دلپذیر و کوکتل‌های امضای دست‌ساز."),
    ("Indulge in delicately cut sandwiches and beautifully presented pastries, perfectly complemented by our premium tea and Champagne.",
     "از ساندویچ‌های ظریف و شیرینی‌های چشم‌نواز لذت ببرید؛ در کنار چای ممتاز و شامپاینِ منتخب ما."),
    ("Experience culinary excellence in an exquisite setting. Savour the finest flavours to guarantee an unforgettable Two Michelin-starred dining experience.",
     "در فضایی باشکوه، اوج هنر آشپزی را تجربه کنید. بهترین طعم‌ها را بچشید تا یک تجربه‌ی فراموش‌نشدنیِ غذاخوریِ دو ستاره میشلن رقم بخورد."),
    ("Enjoy intimate gatherings with a customised menu featuring seasonal ingredients in an exceptional semi-private dining setting.",
     "در فضایی نیمه‌خصوصی و ویژه، دورهمی‌های صمیمی را با منویی سفارشی و متکی بر مواد اولیه فصلی تجربه کنید."),
    ("Experience refined elegance with our exceptional seasonal cocktails and light menus, perfect for every discerning palate.",
     "ظرافتِ پالوده را با کوکتل‌های فصلیِ ویژه و منوهای سبک ما تجربه کنید؛ مناسب برای هر سلیقه‌ی دقیق."),
    ("An exquisite experience awaits as we guide you through a sensory adventure featuring our selection of renowned Champagnes and exquisite caviar.",
     "تجربه‌ای بی‌نظیر در انتظار شماست؛ همراه‌تان می‌شویم در سفری حسی با گزیده‌ای از شامپاین‌های نامدار و خاویارِ ممتاز."),
    ("The Ritz London Cigars Shop &amp; Sampling Lounge provides an ideal environment to sample a cigar indoors selected from our prestigious collection.",
     "فروشگاه سیگار و سالن تستِ سیگارِ ریتز لندن، فضایی ایده‌آل فراهم می‌کند تا در محیطی سرپوشیده، سیگاری منتخب از مجموعه‌ی معتبر ما را امتحان کنید."),
    ("Indulge in our renowned Afternoon Tea or enjoy Two Michelin-starred cuisine at The Ritz Restaurant, both of which offer stunning dining environments.",
     "از چای عصرانه‌ی مشهور ما لذت ببرید یا در رستوران ریتز، طعم غذاهای دو ستاره میشلن را تجربه کنید؛ هر دو با فضایی چشم‌نواز برای صرف غذا."),
    ("Experience our luxurious five-star hotel in Piccadilly, where you can immerse yourself in hundreds of years of history and the finest British traditions.",
     "هتل لوکس پنج‌ستاره‌ی ما در پیکادیلی را تجربه کنید؛ جایی که می‌توانید در تاریخ چندصدساله و بهترین سنت‌های بریتانیایی غرق شوید."),
    ("The Ritz, opened in 1906 by renowned hotelier César Ritz, quickly became one of the world’s most luxurious hotels.",
     "ریتز که در سال ۱۹۰۶ به‌دست هتل‌دار نامدار، سزار ریتز، افتتاح شد، خیلی زود به یکی از لوکس‌ترین هتل‌های جهان تبدیل شد."),
    ("Experience five-star luxury at London’s premier hotel, where we treat our younger guests like royalty and ensure every moment is fun.",
     "لوکس‌بودن پنج‌ستاره را در یکی از برترین هتل‌های لندن تجربه کنید؛ جایی که میهمانان کوچک‌تر را مانند خاندان سلطنتی پذیرایی می‌کنیم و هر لحظه را برایشان سرگرم‌کننده می‌سازیم."),
    ("Experience luxury with our Ritz Rolls-Royce Phantom chauffeur service, where elegance, exceptional service, and comfort combine for an unforgettable journey.",
     "با سرویس راننده اختصاصیِ ریتز با رولزرویس فانتوم، لوکس‌بودن را تجربه کنید؛ جایی که ظرافت، خدمات ممتاز و راحتی برای سفری فراموش‌نشدنی کنار هم قرار می‌گیرند."),
    ("We are committed to delivering exceptional service that consistently exceeds expectations. Our esteemed personal butler service enhances your unforgettable experience.",
     "متعهدیم خدماتی کم‌نظیر ارائه کنیم که پیوسته فراتر از انتظار باشد. سرویس پیشخدمت اختصاصیِ ما تجربه‌ی فراموش‌نشدنی شما را کامل‌تر می‌کند."),
    ("Discover journals from the finest Afternoon Tea etiquette to the most picturesque locations in London to post on Instagram.",
     "از آدابِ درستِ چای عصرانه تا چشم‌نوازترین لوکیشن‌های لندن برای پست در اینستاگرام را در ژورنال‌های ما کشف کنید."),
    ("The Ritz is deeply committed to minimizing its environmental impact. For the foreseeable future, we aim to reduce energy consumption by 3% annually.",
     "ریتز عمیقاً متعهد به کاهش اثرات زیست‌محیطی خود است. در آینده‌ی قابل پیش‌بینی، هدف ما کاهش سالانه ۳٪ از مصرف انرژی است."),
    ("From quintessential English Afternoon Tea to an evening of dancing and dining or luxury city stays, our special offers include a range of experiences at London’s most iconic hotel.",
     "از چای عصرانه‌ی اصیل انگلیسی تا شبی همراه با رقص و صرف غذا یا اقامت‌های لوکس شهری، پیشنهادهای ویژه‌ی ما مجموعه‌ای از تجربه‌ها را در نمادین‌ترین هتل لندن شامل می‌شود."),
    ("Delight in our world-famous Afternoon Tea, or enjoy exquisite cuisine at Two Michelin Star The Ritz Restaurant.",
     "از چای عصرانه‌ی مشهور جهانیِ ما لذت ببرید یا در رستوران دو ستاره میشلنِ ریتز، غذاهای بی‌نظیر را تجربه کنید."),
    ("Our hotel presents a curated range of rooms for ultimate comfort and lavish experiences. These accommodations boast generous space and tailored services to enhance your stay.",
     "هتل ما مجموعه‌ای گزیده از اتاق‌ها را برای نهایت آسایش و تجربه‌های باشکوه ارائه می‌کند؛ با فضای سخاوتمندانه و خدمات متناسب برای بهتر شدن اقامت شما."),
    ("You can be assured of prompt and personal attention with any enquiry.",
     "برای هر پرسش یا درخواست، می‌توانید از پاسخ‌گویی سریع و رسیدگی شخصی مطمئن باشید."),
    ("Our iconic hotel is a landmark in Piccadilly, surrounded by a vibrant and exciting city. We also overlook London’s most beautiful open space, Green Park.",
     "هتل نمادین ما در پیکادیلی، یکی از نشانه‌های لندن است؛ در میان شهری پرجنب‌وجوش و هیجان‌انگیز. همچنین چشم‌انداز ما رو به زیباترین فضای باز لندن، گرین پارک، است."),
    ("The Ritz Gallery exudes timeless elegance, showcasing curated masterpieces of luxury and creativity.",
     "گالری ریتز، شکوهی بی‌زمان را به نمایش می‌گذارد؛ با آثاری گزیده از لوکس‌بودن و خلاقیت."),
    ("Unlock your potential with a career at The Ritz London, where we believe our greatest asset is our talented team.",
     "پتانسیل خود را با یک مسیر شغلی در ریتز لندن شکوفا کنید؛ جایی که باور داریم بزرگ‌ترین سرمایه‌مان تیم توانمند ماست."),
    ("Choose a Ritz London monetary voucher for a luxury stay, the famous Afternoon Tea, Michelin-starred dining or cocktails in The Rivoli Bar.",
     "یک کارت هدیه‌ی اعتباریِ ریتز لندن انتخاب کنید؛ برای اقامتی لوکس، چای عصرانه‌ی مشهور، غذاخوریِ ستاره‌دار میشلن یا کوکتل در بار ریولی."),
    ("Discover the exclusive selection of treasures inspired  by the Ritz London’s legendary heritage that will make your gifting experience unique.",
     "گزیده‌ای انحصاری از گنجینه‌هایی الهام‌گرفته از میراث افسانه‌ای ریتز لندن را کشف کنید که تجربه‌ی هدیه‌دادن‌تان را یگانه می‌کند."),
    ("View the latest Riz London press release or our recent awards",
     "آخرین بیانیه‌های خبری ریتز لندن یا تازه‌ترین جوایز ما را ببینید"),
    ("When The Ritz opened its doors on 25th May 1906, it was hailed as one of the finest hotels in the world.",
     "وقتی ریتز در ۲۵ مه ۱۹۰۶ درهای خود را گشود، به‌عنوان یکی از بهترین هتل‌های جهان ستایش شد."),
    ("A landmark of London, The Ritz is located in the heart of the capital, Piccadilly London.",
     "هتل ریتز، یکی از نمادهای لندن، در قلب پایتخت و در پیکادیلیِ لندن قرار دارد."),
    ("Arrive at our stunning hotel in Piccadilly and immerse yourself in a five-star experience rich in history and the best of British traditions.",
     "به هتل باشکوه ما در پیکادیلی برسید و در تجربه‌ای پنج‌ستاره، سرشار از تاریخ و بهترین سنت‌های بریتانیایی غرق شوید."),
    ("Escape for a weekend or indulge in a relaxing staycation surrounded by the serene and beautiful environment of The Ritz London.",
     "برای یک آخر هفته فرار کنید یا با یک «استی‌کیشن» آرامش‌بخش، در فضای دل‌نشین و زیبای ریتز لندن به خودتان استراحت بدهید."),
    ("We are London&#8217;s <em>most iconic</em> five-star hotel. A haven at Piccadilly Mayfair, and world famous for its historic elegance, impeccable service, impressive rooms and suites, and legendary Afternoon Tea.",
     "ما <em>نمادین‌ترین</em> هتل پنج‌ستاره لندن هستیم؛ پناهگاهی در پیکادیلیِ می‌فیر و مشهور در جهان به‌خاطر شکوه تاریخی، خدمات بی‌نقص، اتاق‌ها و سوئیت‌های چشمگیر و چای عصرانه‌ی افسانه‌ای."),
    ("Reserve a table at one of the world&#8217;s most beautiful and prestigious dining rooms, available for breakfast, lunch, and dinner.",
     "یک میز در یکی از زیباترین و معتبرترین سالن‌های غذاخوری جهان رزرو کنید؛ قابل ارائه برای صبحانه، ناهار و شام."),
    ("Refined with exceptional and timeless elegance, our stunning 5-star suites will take your breath away.",
     "با ظرافتی کم‌نظیر و شکوهی بی‌زمان، سوئیت‌های خیره‌کننده‌ی پنج‌ستاره‌ی ما نفس را در سینه‌تان حبس می‌کنند."),
    ("The lavish rooms at The Ritz are the perfect London sanctuary, boasting stunning views for an unforgettable stay.",
     "اتاق‌های مجلل ریتز، پناهگاهی ایده‌آل در لندن هستند؛ با چشم‌اندازهای چشمگیر برای اقامتی فراموش‌نشدنی."),
    ("Quintessentially English, our luxurious Afternoon Tea is a symphony of elegance and indulgence.",
     "چای عصرانه‌ی لوکس ما، کاملاً انگلیسی و سمفونیِ ظرافت و لذت است."),
    ("The Ritz is more than a hotel in Mayfair; it&#8217;s infused with rich British heritage and personalised five-star service.",
     "ریتز چیزی فراتر از یک هتل در می‌فیر است؛ آمیخته با میراث غنی بریتانیایی و خدمات پنج‌ستاره‌ی شخصی‌سازی‌شده."),
]

def apply_replacements(s: str) -> str:
    for old, new in LONG_REPLACEMENTS:
        s = s.replace(old, new)
    for old, new in REPLACEMENTS:
        s = s.replace(old, new)
    # Specific composite headings that appear with <em> tags
    s = s.replace("<em>Welcome to</em> THE RITZ LONDON", "<em>خوش آمدید به</em> هتل ریتز لندن")
    s = s.replace("TWO MICHELIN STAR <em>Dining</em>", "دو ستاره میشلن <em>غذاخوری</em>")
    s = s.replace("<p class=\"has-header-2-font-size\"><em>Luxurious</em> SUITES</p>", "<p class=\"has-header-2-font-size\"><em>لوکس</em> سوئیت‌ها</p>")
    s = s.replace("<p class=\"has-text-align-center has-header-2-font-size\"><em>Opulent &amp; Unforgettable</em> ROOMS</p>",
                  "<p class=\"has-text-align-center has-header-2-font-size\"><em>باشکوه و فراموش‌نشدنی</em> اتاق‌ها</p>")
    s = s.replace("AFTERNOON TEA <em>at The Ritz</em>", "چای عصرانه <em>در ریتز</em>")
    s = s.replace("THE HEART OF THE RITZ", "قلب ریتز")
    s = s.replace("BED &amp; BREAKFAST", "اقامت و صبحانه")
    return s

def main():
    in_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("index.en.html")
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("index.html")

    if not in_path.exists():
        raise SystemExit(f"فایل ورودی پیدا نشد: {in_path}")

    html = in_path.read_text(encoding="utf-8", errors="strict")
    out = apply_replacements(html)
    out_path.write_text(out, encoding="utf-8")
    print(f"✅ خروجی ساخته شد: {out_path}  (از روی {in_path})")

if __name__ == "__main__":
    main()

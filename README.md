# وبلاگ Django

یک پلتفرم وبلاگ‌نویسی کامل ساخته شده با Django

## ویژگی‌ها
- سیستم احراز هویت کامل (ثبت‌نام، ورود، پروفایل)
- مدیریت پست با وضعیت draft/published/rejected
- سیستم دیدگاه با تأیید ادمین
- دسته‌بندی سلسله‌مراتبی
- سیستم تگ با رنگ و آیکون
- سیستم تیکت پشتیبانی
- داشبورد مدیریت
- جستجوی پیشرفته
- پیجینیشن
- ...

## نصب و راه‌اندازی

### پیش‌نیازها
- Python 3.10+
- PostgreSQL (اختیاری، SQLite هم کار میکنه)

### مراحل نصب
\`\`\`bash
git clone https://github.com/yourusername/django-blog.git
cd django-blog
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# ویرایش .env با مقادیر خودت
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
\`\`\`

## تکنولوژی‌ها
- **Backend:** Django 5.x
- **Database:** PostgreSQL / SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Auth:** Django built-in auth

## ساختار پروژه
\`\`\`
django-blog/
├── blog/           # مدیریت پست‌ها و تگ‌ها
├── categories/     # دسته‌بندی سلسله‌مراتبی
├── accounts/       # احراز هویت و پروفایل
├── comments/       # سیستم دیدگاه
├── ticket/         # پشتیبانی (تیکت)
└── templates/      # قالب‌ها
\`\`\`
```

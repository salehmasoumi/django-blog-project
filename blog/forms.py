from django import forms
from .models import Post, Tag
from comments.models import Comment

# فرم‌های مربوط به پست، تگ و دیدگاه در این فایل تعریف شده‌اند که برای ایجاد و ویرایش این مدل‌ها در بخش مدیریت یا در صفحات وب استفاده می‌شوند. این فرم‌ها با استفاده از ModelForm ساخته شده‌اند که به طور خودکار فیلدهای مدل را به فرم تبدیل می‌کند و امکان سفارشی‌سازی ویجت‌ها را نیز فراهم می‌کند.
# با استفاده از این فرم‌ها، می‌توانیم به راحتی داده‌های ورودی را اعتبارسنجی کنیم و از آن‌ها برای ایجاد یا ویرایش نمونه‌های مدل استفاده کنیم. همچنین، با تنظیم ویجت‌ها، می‌توانیم ظاهر فرم‌ها را در صفحات وب بهبود بخشیم و تجربه کاربری بهتری را فراهم کنیم.
# این فرم‌ها در بخش مدیریت یا در صفحات وب برای ایجاد و ویرایش پست‌ها، تگ‌ها و دیدگاه‌ها استفاده می‌شوند و به مدیر سایت یا کاربران اجازه می‌دهند تا به راحتی داده‌های مورد نیاز را وارد کنند و مدیریت کنند.
# با این کار، مدیریت محتوا و تعامل با کاربران در سایت بسیار ساده‌تر و کارآمدتر خواهد بود و مدیر سایت یا کاربران می‌توانند به راحتی پست‌ها، تگ‌ها و دیدگاه‌ها را ایجاد، ویرایش و مدیریت کنند.

# فرم پست جدید

class PostForm(forms.ModelForm):
    """فرم ایجاد و ویرایش پست"""
    class Meta:
        model = Post
        fields = [
            'title', 'content', 'excerpt', 'category',
            'tags', 'featured_image', 'status'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'excerpt': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'tags': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class TagForm(forms.ModelForm):
    """فرم ایجاد و ویرایش تگ"""
    class Meta:
        model = Tag
        fields = ['name', 'description', 'color', 'icon', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'icon': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CommentForm(forms.ModelForm):
    """فرم ثبت دیدگاه"""
    class Meta:
        model = Comment
        fields = ['name', 'email', 'body']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }

class PostSearchForm(forms.Form):
    """فرم جستجوی پست‌ها"""
    query = forms.CharField(
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'جستجوی پست‌ها...'
        })
    )
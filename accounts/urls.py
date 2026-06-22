from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    # احراز هویت
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    
    # ویرایش پروفایل (باید قبل از مسیر عمومی باشد!)
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("profile/change-password/", views.change_password, name="change_password"),
    
    # پروفایل
    path("profile/", views.profile, name="profile"),  # پروفایل خود کاربر
    path("profile/<str:username>/", views.profile, name="profile_detail"),  # پروفایل دیگران
    
    # لیست کاربران
    path("users/", views.user_list, name="user_list"),
    
    # جزئیات کاربر
    path('users/<str:username>/', views.user_detail, name='user_detail'),

    # نوتیفیکیشن‌ها
    path('notifications/', views.notifications, name='notifications'),

]

from django.urls import path
from . import views

app_name = "ticket"

urlpatterns = [
    # ثبت تیکت جدید
    path("create/", views.ticket_create, name="ticket_create"),
    
    # جزئیات تیکت
    path("<int:pk>/", views.ticket_detail, name="ticket_detail"),
    
    # پاسخ به تیکت
    path("<int:pk>/reply/", views.ticket_reply, name="ticket_reply"),
]

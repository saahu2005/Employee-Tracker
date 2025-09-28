from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views
from .views import send_high_priority_email  # ✅ Import your email view here

urlpatterns = [
    path('', views.auth, name='auth'),
    path("task/", views.task, name='task'),
    path("calendar", views.calendar, name='calendar'),
    path("home/", views.home, name='home'),
    path("dashboard/", views.dashboard, name="dashboard"),

    # ✅ Add the email URL here
    path("send-high-priority-email/", send_high_priority_email, name="send_high_priority_email"),
]

# ✅ Optional for serving static files in DEBUG mode
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

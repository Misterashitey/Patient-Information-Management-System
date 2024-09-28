from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_view
from . import views

app_name = 'core'

urlpatterns = [

path('', views.display_login_page, name="display_login_page"),

path("accounts/login/", views.login_view, name="mylogin"),

path("accounts/logout/", auth_view.LogoutView.as_view(), name='logout'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
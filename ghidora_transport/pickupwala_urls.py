from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path
from django.views.generic.base import RedirectView

from pickupwala.views import ranged_media_serve
from .views import health_check

urlpatterns = [
    path('health', health_check, name='health_check_no_slash'),
    path('health/', health_check, name='health_check'),
    path('favicon.ico', RedirectView.as_view(url='/static/images/logo5.jpeg', permanent=True)),
    path('', include('pickupwala.urls')),
    path('pickupwala/', include('pickupwala.urls')),
]

if settings.DEBUG:
    urlpatterns.insert(0, path('media/<path:path>', ranged_media_serve, name='ranged_media_serve'))
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

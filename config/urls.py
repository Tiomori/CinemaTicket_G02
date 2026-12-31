from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

urlpatterns = [
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("movies/", include("catalog.urls")),
    path("booking/", include("booking.urls")),
    path("wallet/", include("wallet.urls")),
    path("panel/", include("panel.urls")),
]

# عکس و تریلر فیلم‌ها، فقط وقتی DEBUG روشنه
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

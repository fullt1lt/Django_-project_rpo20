from django.urls import path, include
from rest_framework.routers import DefaultRouter
from victoria.api.views import ProductViewSet, CaterogyVievSet

router = DefaultRouter()
router.register(r"products", ProductViewSet, basename="products")
router.register(r"category", CaterogyVievSet, basename="category")

urlpatterns = [
    path("", include(router.urls))
]

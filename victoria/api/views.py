from rest_framework.viewsets import ModelViewSet
from victoria.models import Product, Category
from victoria.api.serializers import ProductSerializer, CategorySerializer


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class CaterogyVievSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
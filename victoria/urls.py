from django.urls import path, include
from victoria.views import (
    HomePage,
    contacts,
    ProductDetail,
    ProductsView,
    CreateProduct,
    register,
    MyLoginView,
    CreateCategory,
)

from django.contrib.auth.views import LogoutView


urlpatterns = [
    path("", HomePage.as_view(), name="home_page"),
    path("contacts/", contacts, name="contacts_page"),
    path("products/", ProductsView.as_view(), name="products"),
    path("products/<int:id>", ProductDetail.as_view(), name="products_detail"),
    path("create-product/", CreateProduct.as_view(), name="create_product"),
    path("create-category/", CreateCategory.as_view(), name="create_product"),
    path("register/", register, name="register"),
    path("login/", MyLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(next_page="home_page"), name="logout"),
    # APi routers
    path("api/", include("victoria.api.urls"))
]

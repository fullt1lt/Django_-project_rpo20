from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Category
from .forms import MyForm, CreateProductForm, LoginForm
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator


from django.views import View
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from .mixins import AdminRequirementMixin


@method_decorator(cache_page(60), name="dispatch")
class HomePage(TemplateView):
    template_name = "victoria/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["products"] = Product.objects.all()
        context["title"] = "Супер пупер продукты"
        context["color"] = self.request.COOKIES.get("color", "red")
        return context

    def post(self, request, *args, **kwargs):
        color = request.POST.get("color", "123")
        response = redirect(request.path)
        if color:
            response.set_cookie(
                key="color",
                value=color,
                max_age=60*60*6,
                httponly=True,
                samesite="Lax"
            )
        return response

def contacts(request):
    my_form = MyForm()
    if request.method == "POST":
        my_form = MyForm(request.POST)
        if my_form.is_valid():
            email = my_form.cleaned_data["email"]
            password = my_form.cleaned_data["password"]
            return render(
                request,
                "victoria/contacts.html",
                {"email": email, "password": password, "form": my_form}
            )
    return render(request, "victoria/contacts.html", {"form": my_form})


def is_staff(user):
    return user.is_superuser


@method_decorator(cache_page(60), name="dispatch")
class ProductsView(ListView):
    template_name = "victoria/products.html"
    model = Product
    context_object_name = "products"
    paginate_by = 4
    ordering = ["price"]


class ProductDetail(DetailView):
    template_name = "victoria/product_detail.html"
    model = Product
    context_object_name = "product"
    pk_url_kwarg = "id"


def products_detail(request, id):
    for prod in Product.objects.all():
        if prod["id"] == id:
            return HttpResponse(
                f"Ваш товар номер: {prod["id"]} - {prod["title"]} - {prod["description"]} - {prod["price"]}Kc"
            )
    return HttpResponse(f"Товар не найден!")


class CreateProduct(LoginRequiredMixin, AdminRequirementMixin, CreateView):
    model = Product
    template_name = "victoria/create_product.html"
    success_url = "/"
    fields = "__all__"


class CreateCategory(LoginRequiredMixin, CreateView):
    model = Category
    template_name = "victoria/create_product.html"
    success_url = "/"
    fields = "__all__"


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home_page")
        return render(request, "victoria/register.html", {"form": form})
    else:
        form = UserCreationForm()
        return render(request, "victoria/register.html", {"form" : form})


class MyLoginView(LoginView):
    template_name = "victoria/login.html"
    redirect_authenticated_user = True
    next_page = "home_page"

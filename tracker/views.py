from django.views.generic import DetailView, ListView
from .models import Product


# product view
class ProductListView(ListView):
    model = Product
    context_object_name = "products"
    template_name = "tracker/product_list.html"

# get queryset
    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get("q", "").strip()
        sort = self.request.GET.get("sort", "newest")

        if query:
            queryset = queryset.filter(title__icontains=query)

        if sort == "price_asc":
            return queryset.order_by("current_price")
        if sort == "price_desc":
            return queryset.order_by("-current_price")
        return queryset.order_by("-last_updated")

# get search items
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        context["sort"] = self.request.GET.get("sort", "newest")
        return context

# template names
    def get_template_names(self):
        if self.request.headers.get("HX-Request"):
            return ["tracker/partials/product_grid.html"]
        return [self.template_name]



# product detail view
class ProductDetailView(DetailView):
    model = Product
    context_object_name = "product"
    template_name = "tracker/product_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["history"] = self.object.history.all()
        return context

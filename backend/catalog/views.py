from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db.models import Q
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView, UpdateView

from .forms import CategoriaForm, ProductoForm
from .models import Categoria, Producto


class CategoriaListView(PermissionRequiredMixin, ListView):
    permission_required = "catalog.view_categoria"
    model = Categoria
    paginate_by = 10
    template_name = "catalog/categoria_list.html"
    context_object_name = "categoria_list"

    def get_queryset(self):
        qs = Categoria.all_objects.all()
        q = self.request.GET.get("q", "").strip()

        if q:
            qs = qs.filter(
                Q(nombre__icontains=q) |
                Q(descripcion__icontains=q)
            )

        return qs.order_by("nombre")


class CategoriaCreateView(PermissionRequiredMixin, CreateView):
    permission_required = "catalog.add_categoria"
    model = Categoria
    form_class = CategoriaForm
    template_name = "catalog/categoria_form.html"
    success_url = reverse_lazy("catalog:categoria_list")

    def form_valid(self, form):
        messages.success(self.request, "Categoría creada correctamente.")
        return super().form_valid(form)


class CategoriaUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = "catalog.change_categoria"
    model = Categoria
    form_class = CategoriaForm
    template_name = "catalog/categoria_form.html"
    success_url = reverse_lazy("catalog:categoria_list")

    def form_valid(self, form):
        messages.success(self.request, "Categoría actualizada correctamente.")
        return super().form_valid(form)


class CategoriaDeactivateView(PermissionRequiredMixin, View):
    permission_required = "catalog.delete_categoria"

    def post(self, request, pk):
        categoria = Categoria.all_objects.get(pk=pk)

        if categoria.productos.filter(is_active=True).exists():
            messages.error(
                request,
                "No se puede desactivar la categoría porque tiene productos activos.",
            )
        else:
            categoria.soft_delete()
            messages.success(
                request,
                f'Categoría "{categoria.nombre}" desactivada correctamente.',
            )

        return redirect("catalog:categoria_list")


class ProductoListView(PermissionRequiredMixin, ListView):
    permission_required = "catalog.view_producto"
    model = Producto
    paginate_by = 10
    template_name = "catalog/producto_list.html"
    context_object_name = "producto_list"

    def get_queryset(self):
        qs = Producto.all_objects.select_related("categoria").all()

        q = self.request.GET.get("q", "").strip()
        categoria = self.request.GET.get("categoria", "").strip()

        if q:
            qs = qs.filter(
                Q(nombre__icontains=q) |
                Q(codigo__icontains=q)
            )

        if categoria:
            qs = qs.filter(categoria_id=categoria)

        return qs.order_by("nombre")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categorias"] = Categoria.objects.all().order_by("nombre")
        return context


class ProductoCreateView(PermissionRequiredMixin, CreateView):
    permission_required = "catalog.add_producto"
    model = Producto
    form_class = ProductoForm
    template_name = "catalog/producto_form.html"
    success_url = reverse_lazy("catalog:producto_list")

    def form_valid(self, form):
        messages.success(self.request, "Producto creado correctamente.")
        return super().form_valid(form)


class ProductoUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = "catalog.change_producto"
    model = Producto
    form_class = ProductoForm
    template_name = "catalog/producto_form.html"
    success_url = reverse_lazy("catalog:producto_list")

    def form_valid(self, form):
        messages.success(self.request, "Producto actualizado correctamente.")
        return super().form_valid(form)


class ProductoDeactivateView(PermissionRequiredMixin, View):
    permission_required = "catalog.delete_producto"

    def post(self, request, pk):
        producto = Producto.all_objects.get(pk=pk)
        producto.soft_delete()

        messages.success(
            request,
            f'Producto "{producto.nombre}" desactivado correctamente.',
        )

        return redirect("catalog:producto_list")
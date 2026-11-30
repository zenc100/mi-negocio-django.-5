from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Producto, Categoria,Cliente
from .forms import CategoriaForm, ProductoForm, ClienteForm



# ---------- INICIO & DASHBOARD ----------

def inicio(request):
    productos = Producto.objects.filter(activo=True)
    categorias = Categoria.objects.all()
    return render(request, 'tienda/inicio.html', {
        'productos': productos,
        'categorias': categorias
    })

@login_required
def dashboard(request):
    # Cálculos y métricas para el Panel de Control
    total_categorias = Categoria.objects.count()
    total_productos = Producto.objects.count()
    total_clientes = Cliente.objects.count()
    productos_sin_stock = Producto.objects.filter(stock=0).count()
    productos_activos = Producto.objects.filter(activo=True).count()
    
    # Suma del valor del inventario (precio * stock) usando agregación
    # Nota: Si tu base de datos requiere cálculo por fila, puedes procesarlo aquí o vía F() expressions.
    # Como aproximación directa:
    inventario = Producto.objects.all()
    valor_inventario = sum(p.precio * p.stock for p in inventario)
    
    # Anotar cuántos productos tiene cada categoría
    por_categoria = Categoria.objects.annotate(num_productos=Count('producto'))
    
    # Últimos 5 productos agregados
    ultimos_productos = Producto.objects.all().order_by('-id')[:5]
    
    return render(request, 'tienda/dashboard.html', {
        'total_categorias': total_categorias,
        'total_productos': total_productos,
        'total_clientes': total_clientes,
        'productos_sin_stock': productos_sin_stock,
        'productos_activos': productos_activos,
        'valor_inventario': valor_inventario,
        'por_categoria': por_categoria,
        'ultimos_productos': ultimos_productos,
    })


# ---------- CATEGORÍAS (CRUD) ----------

def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'tienda/categorias/lista.html', {'categories': categorias})

@login_required
def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada correctamente.')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'tienda/categorias/form.html', {'form': form, 'titulo': 'Crear Categoría'})

@login_required
def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada correctamente.')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'tienda/categorias/form.html', {'form': form, 'titulo': 'Editar Categoría'})

@login_required
def eliminar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Categoría eliminada correctamente.')
        return redirect('lista_categorias')
    return render(request, 'tienda/categorias/eliminar.html', {'categoria': categoria})


# ---------- PRODUCTOS (CRUD) ----------

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'tienda/productos/lista.html', {'productos': productos})

@login_required
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado correctamente.')
            return redirect('lista_productos')
    else:
        form = ProductoForm()
    return render(request, 'tienda/productos/form.html', {'form': form, 'titulo': 'Crear Producto'})

@login_required
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado correctamente.')
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'tienda/productos/form.html', {'form': form, 'titulo': 'Editar Producto'})

@login_required
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado correctamente.')
        return redirect('lista_productos')
    return render(request, 'tienda/productos/eliminar.html', {'producto': producto})


# ---------- CLIENTES (CRUD) ----------

@login_required
def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'tienda/clientes/lista.html', {'clientes': clientes})

@login_required
def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente creado correctamente.')
            return redirect('lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'tienda/clientes/form.html', {'form': form, 'titulo': 'Crear Cliente'})

@login_required
def editar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente actualizado correctamente.')
            return redirect('lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'tienda/clientes/form.html', {'form': form, 'titulo': 'Editar Cliente'})

@login_required
def eliminar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Cliente eliminado correctamente.')
        return redirect('lista_clientes')
    return render(request, 'tienda/clientes/eliminar.html', {'cliente': cliente})


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, F
from .models import Categoria, Producto, Cliente

@login_required
def dashboard(request):
    total_categorias = Categoria.objects.count()
    total_productos = Producto.objects.count()
    total_clientes = Cliente.objects.count()
    productos_activos = Producto.objects.filter(activo=True).count()
    productos_sin_stock = Producto.objects.filter(stock=0).count()

    # Valor total del inventario (nota: si tienes stock, lo ideal es multiplicar precio * stock)
    valor_inventario = Producto.objects.aggregate(
        total=Sum(F('precio') * F('stock'))
    )['total'] or 0

    # Últimos 5 productos creados
    ultimos_productos = Producto.objects.order_by('-id')[:5]

    # Productos por categoría
    por_categoria = (
        Categoria.objects
        .annotate(num_productos=Count('producto'))
        .order_by('-num_productos')
    )

    context = {
        'total_categorias': total_categorias,
        'total_productos': total_productos,
        'total_clientes': total_clientes,
        'productos_activos': productos_activos,
        'productos_sin_stock': productos_sin_stock,
        'valor_inventario': valor_inventario,
        'ultimos_productos': ultimos_productos,
        'por_categoria': por_categoria,
    }
    return render(request, 'tienda/dashboard.html', context)


from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum


@login_required
def dashboard(request):
    total_categorias = Categoria.objects.count()
    total_productos = Producto.objects.count()
    total_clientes = Cliente.objects.count()
    productos_activos = Producto.objects.filter(activo=True).count()
    productos_sin_stock = Producto.objects.filter(stock=0).count()

    # Valor total del inventario
    valor_inventario = Producto.objects.aggregate(
        total=Sum('precio')
    )['total'] or 0

    # Últimos 5 productos creados
    ultimos_productos = Producto.objects.order_by('-id')[:5]

    # Productos por categoría
    por_categoria = (
        Categoria.objects
        .annotate(num_productos=Count('producto'))
        .order_by('-num_productos')
    )

    context = {
        'total_categorias': total_categorias,
        'total_productos': total_productos,
        'total_clientes': total_clientes,
        'productos_activos': productos_activos,
        'productos_sin_stock': productos_sin_stock,
        'valor_inventario': valor_inventario,
        'ultimos_productos': ultimos_productos,
        'por_categoria': por_categoria,
    }
    return render(request, 'tienda/dashboard.html', context)




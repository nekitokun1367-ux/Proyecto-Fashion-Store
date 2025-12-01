"""
URL configuration for fashion_store project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from fashion_store import views
from django.contrib.auth import views as auth_views 
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('comprar/<int:producto_id>/', views.comprar, name='comprar'),
    path('seguimiento/<int:pedido_id>/', views.seguimiento, name='seguimiento'),
    path('eliminar_pedido/<int:pedido_id>/', views.eliminar_pedido, name='eliminar_pedido'),
    path('historial/', views.historial_pedidos, name='historial_pedidos'),
    path('cart/', views.view_cart, name='ver_carrito'),
    path('cart/add/<int:producto_id>/', views.add_to_cart, name='agregar_carrito'),
    path('cart/remove/<int:producto_id>/', views.remove_from_cart, name='eliminar_carrito'),
    path('cart/update/', views.update_cart, name='actualizar_carrito'),
    path('cart/checkout/', views.checkout, name='checkout'),
    path('publicar/', views.publicar_ropa, name='publicar_ropa'),
    path('mis-publicaciones/', views.mis_publicaciones, name='mis_publicaciones'),
    path('producto/<int:producto_id>/eliminar/', views.eliminar_producto, name='eliminar_producto'),
    
    path('login/', views.CustomLoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    
    path('register/', views.register, name='register'),
    path('producto/<int:producto_id>/editar/', views.editar_producto, name='editar_producto'),
    path('resena/editar/<int:resena_id>/', views.editar_resena, name='editar_resena'),
    path('resena/eliminar/<int:resena_id>/', views.eliminar_resena, name='eliminar_resena'),
    path('panel-admin/', views.admin_dashboard, name='admin_dashboard'),
    path('panel-admin/actualizar/<int:producto_id>/', views.actualizar_estado_producto, name='actualizar_estado_producto'),
    path('panel-admin/eliminar/<int:producto_id>/', views.admin_eliminar_producto, name='admin_eliminar_producto'),
]   + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
from django.contrib.auth.models import User
import uuid


class Producto(models.Model):
    sku = models.CharField(max_length=20, unique=True, blank=True, null=True)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    precio = models.IntegerField(default=0, null=False, blank=False) 
    
    descuento = models.IntegerField(default=0, help_text="Porcentaje de descuento (0-100)")
    
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    estado = models.CharField(
        max_length=20,
        choices=[
            ('pendiente', 'Pendiente de revisión'),
            ('aprobado', 'Aprobado'),
            ('rechazado', 'Rechazado')
        ],
        default='pendiente'
    )
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)


    @property
    def tiene_descuento(self):
        return self.descuento > 0

    @property
    def precio_neto_descontado(self):
        """Precio base menos el descuento (sin IVA)."""
        if self.descuento > 0:
            descuento_monto = (self.precio * self.descuento) / 100
            return int(self.precio - descuento_monto)
        return self.precio

    @property
    def iva(self):
        """Monto del IVA (19%) calculado sobre el precio YA descontado."""
        return int(self.precio_neto_descontado * 0.19)

    @property
    def precio_con_iva(self):
        """Precio final que paga el cliente (Base descontada + IVA)."""
        return int(self.precio_neto_descontado * 1.19)

    # -------------------------------------

    def save(self, *args, **kwargs):
        if not self.sku:
            self.sku = f"SKU-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[SKU: {self.sku}] {self.nombre}"


class Pedido(models.Model):
    METODOS_PAGO = [
        ('Efectivo', 'Efectivo'),
        ('Tarjeta', 'Tarjeta'),
        ('Transferencia', 'Transferencia'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre_cliente = models.CharField(max_length=200, blank=True)
    direccion = models.CharField(max_length=300, blank=True)
    telefono = models.CharField(max_length=50, blank=True)
    metodo_pago = models.CharField(max_length=50, choices=METODOS_PAGO, default='Efectivo')
    
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    estado = models.CharField(max_length=50, default='En fábrica')
    fecha_pedido = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Factura #{self.id} - {self.nombre_cliente or self.usuario.username}"

    @property
    def total_con_iva(self):
        """
        Calcula el total con IVA basado en los items guardados.
        Esto asegura que el historial refleje lo que se pagó realmente.
        """
        return int(sum(item.subtotal_con_iva for item in self.items.all()))


class PedidoItem(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='items', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.SET_NULL, null=True)
    cantidad = models.PositiveIntegerField(default=1)
    
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    descuento_aplicado = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.cantidad}x {self.producto} (Pedido {self.pedido_id})"

    @property
    def subtotal_con_iva(self):
        """
        Calcula el subtotal con IVA usando el valor 'subtotal' GUARDADO en la base de datos.
        Esto congela el precio para el historial.
        """
        return int(self.subtotal * Decimal("1.19"))
    

class Resena(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='resenas')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    comentario = models.TextField()
    calificacion = models.IntegerField(default=5, validators=[MinValueValidator(1), MaxValueValidator(5)])
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_edicion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.calificacion}★ - {self.usuario.username}"
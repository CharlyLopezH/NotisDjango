from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class RegistroBitacora(models.Model):
    oficio_memo = models.CharField(max_length=100)
    fecha_bitacora = models.DateField()
    destinatario = models.CharField(max_length=255)
    notificador = models.CharField(max_length=255)
    expediente_asunto = models.TextField()
    fecha_acuse = models.DateField(null=True, blank=True)
    fecha_registro = models.DateTimeField(default=timezone.now)
    
    # Seguridad: solo usuarios del sistema
    capturo = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.oficio_memo} - {self.destinatario}"

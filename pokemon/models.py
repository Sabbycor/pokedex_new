from django.db import models
import uuid
from allenatore.models import Allenatore

class Pokemon(models.Model):
    id_pokemon = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nr_pokedex= models.PositiveIntegerField(unique=True, help_text="Numero nazionale del Pokédex")
    name= models.CharField(max_length=200, unique=True)
    livello= models.IntegerField(blank=True, null=True)
    tipo = models.CharField(max_length=200, default='Sconosciuto', help_text="Tipo/i del Pokemon")
    allenatore = models.ForeignKey(Allenatore, on_delete=models.SET_NULL, related_name="pokemon", null=True, blank=True)
    
#models.SET_NULL = se l'allenatore viene eliminayo, i pokemon rimangono ma il campo viene impostato a null
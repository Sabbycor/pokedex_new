from django.db import IntegrityError, OperationalError
from .models import Pokemon
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST, require_http_methods
import json
from django.views.decorators.csrf import csrf_exempt

#@require_http_methods(['GET', 'POST'])
#Permette specifici metodi HTTP che scegli tu:
"""
GET- Restituisce la lista dei Pokemon
"""


@csrf_exempt
def pokemon_list_create(request):
    if request.method == 'GET':
        return get_pokemon_list(request)
    elif request.method == 'POST':
        return add_pokemon(request)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def pokemon_detail(request, id):
    if request.method == 'PATCH':
        return update_patch_pokemon(request, id)
    elif request.method == 'PUT':
        return update_put_pokemon(request, id)
    elif request.method == 'DELETE':
        return delete_pokemon(request, id)
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def get_pokemon_list(request):
    try:
        pokemon_list = list(Pokemon.objects.all().values())
        return JsonResponse(pokemon_list, safe=False)
    
    except OperationalError:
        #Problemi di connessione al DB
        return JsonResponse({'error': 'Database non disponibile'}, status=503)
    except Exception as e:
        #Errore imprevisto
        return JsonResponse({'error': str(e)}, status=500)

def add_pokemon(request):
    try:
        data=json.loads(request.body)
        pokemon = Pokemon.objects.create(
            name=data['name'],
            nr_pokedex=data['nr_pokedex'],
            tipo=data.get('tipo', 'Sconosciuto'),
            livello=data.get('livello'),
            allenatore_id=data.get('allenatore')
        )

        return JsonResponse(
            {
                'id': str(pokemon.id_pokemon),
                'nr_pokedex': pokemon.nr_pokedex,
                'name': pokemon.name,
                'tipo': pokemon.tipo,
                'livello': pokemon.livello,
                'allenatore': pokemon.allenatore.id_allenatore if pokemon.allenatore else None
            }, status=201)
    
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON non valido'}, status=400)
    
    except KeyError as e:
        return JsonResponse({'error': f'Campo mancante: {e}'}, status=400)
    
    except (ValueError, TypeError):
        return JsonResponse({'error': 'Tipo di dato non valido'}, status=400)
    
    except IntegrityError:
        return JsonResponse({'error': 'Pokemon già esistente'}, status=409)
    
    except OperationalError:
        return JsonResponse({'error': 'Database non disponibile'}, status=503)
    
    except Exception as e:
        return JsonResponse({'error': 'Errore interno del server'}, status=500)




def update_patch_pokemon(request, id):
    try:
        data = json.loads(request.body)
        pokemon = Pokemon.objects.get(pk=id)
        
        # Aggiorna solo i campi presenti nel body
        if 'nr_pokedex' in data:
            pokemon.nr_pokedex = data['nr_pokedex']
        if 'name' in data:
            pokemon.name = data['name']
        if 'livello' in data:
            pokemon.livello = data['livello']
        if 'tipo' in data:
            pokemon.tipo = data['tipo']
        if 'allenatore' in data:
            pokemon.allenatore_id = data['allenatore']
        
        pokemon.save()
        
        return JsonResponse({
            'id': str(pokemon.id_pokemon),
            'nr_pokedex': pokemon.nr_pokedex,
            'name': pokemon.name,
            'livello': pokemon.livello,
            'tipo': pokemon.tipo,
            'allenatore': pokemon.allenatore.id_allenatore if pokemon.allenatore else None
        }, status=200)
    
    except Pokemon.DoesNotExist:
        return JsonResponse({'error': 'Pokemon non trovato'}, status=404)
    
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON non valido'}, status=400)

    except IntegrityError:
        return JsonResponse({'error': 'Nome già esistente'}, status=409)

#PUT
#La PUT serve a sovrascrivere tutto l'oggetto.
# Se ometti dei campi, questi potrebbero essere azzerati o, se richiesti, causare errore.
def update_put_pokemon(request, id):
    try:
        data = json.loads(request.body)
        pokemon = Pokemon.objects.get(pk=id)
        
        pokemon.nr_pokedex = data['nr_pokedex']
        pokemon.name = data['name']
        pokemon.tipo = data.get('tipo', 'Sconosciuto')
        pokemon.livello = data.get('livello')
        pokemon.allenatore_id = data.get('allenatore')
        
        pokemon.save()
        
        return JsonResponse({
            'id': str(pokemon.id_pokemon),
            'nr_pokedex': pokemon.nr_pokedex,
            'name': pokemon.name,
            'tipo': pokemon.tipo,
            'livello': pokemon.livello,
            'allenatore': pokemon.allenatore.id_allenatore if pokemon.allenatore else None
        }, status=200)
    
    except Pokemon.DoesNotExist:
        return JsonResponse({'error': 'Pokemon non trovato'}, status=404)
    
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON non valido'}, status=400)
    
    except IntegrityError:
        return JsonResponse({'error': 'Dati non validi o duplicati'}, status=409)
    
    except KeyError as e:
        return JsonResponse({'error': f'Campo mancante: {e}'}, status=400)
    

def delete_pokemon(request, id):
    try:
        pokemon = Pokemon.objects.get(pk=id)
        pokemon.delete()
        return JsonResponse({'message': 'Pokemon eliminato con successo'}, status=200)
    except Pokemon.DoesNotExist:
        return JsonResponse({'error': 'Pokemon non trovato'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

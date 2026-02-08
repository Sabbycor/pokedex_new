from django.db import IntegrityError, OperationalError
from allenatore.models import Allenatore
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST, require_http_methods
import json
from django.views.decorators.csrf import csrf_exempt

"""
GET - Restituisce il nome degli allenatori
POST - Inserisci il nome dell'allenatore
PATCH - Modifica un campo dell'allenatore
DELETE - Cancella allenatore
"""
@csrf_exempt
def allenatore_list_create(request):
    if request.method == 'GET':
        return get_allenatori_list(request)
    if request.method == 'POST':
        return create_allenatore(request)
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def allenatore_detail(request, id):
    if request.method == 'PATCH':
        return update_patch_allenatore(request, id)
    elif request.method == 'DELETE':
        return delete_allenatore(request, id)
    return JsonResponse({'error' : 'Method not allowed'}, status=405)

def get_allenatori_list(request):
    try:
        allenatore_list = list(Allenatore.objects.all().values())
        return JsonResponse(allenatore_list, safe=False)
    
    except OperationalError:
        #Problemi connessioni al db
        return JsonResponse({'error': 'Database non disponibile'}, status=503)
    except Exception as e:
        #Errore imprevisto
        return JsonResponse({'error': str(e)}, status=500)
    
def create_allenatore(request):
    try:
        data=json.loads(request.body)
        allenatore = Allenatore.objects.create(
            name = data['name'],
            surname = data['surname']
        )
        
        return JsonResponse(
            {'id': str(allenatore.id_allenatore),
             'name': allenatore.name,
             'surname': allenatore.surname
             }
        )
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON non valido'}, status=400)
    
    except KeyError as e:
        return JsonResponse({'error': f'Campo mancante: {e}'}, status=400)
    
    except (ValueError, TypeError):
        return JsonResponse({'error': 'Tipo di dato non valido'}, status=400)
    
    except IntegrityError:
        return JsonResponse({'error': 'Allenatore già esistente'}, status=409)
    
    except OperationalError:
        return JsonResponse({'error': 'Database non disponibile'}, status=503)
    
    except Exception as e:
        return JsonResponse({'error': 'Errore interno del server'}, status=500)
    

def update_patch_allenatore(request, id):
    try:
        data = json.loads(request.body)
        allenatore = Allenatore.objects.get(pk=id)
        
        #Aggiorna solo i campi presenti nel body
        if 'name' in data:
            allenatore.name = data['name']
        if 'surname' in data:
            allenatore.surname = data['surname']
        
        allenatore.save()
        
        return JsonResponse({
            'id': str(allenatore.id_allenatore),
            'name': allenatore.name,
            'surname': allenatore.surname
        }, status=200)
    
    except Allenatore.DoesNotExist:
        return JsonResponse({'error': 'Allenatore non trovato'}, status=404)
    
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON non valido'}, status=400)

    except IntegrityError:
        return JsonResponse({'error': 'Nome già esistente'}, status=409)
  
def delete_allenatore(request, id):
    try:
        allenatore=Allenatore.objects.get(pk=id)
        allenatore.delete()
        return JsonResponse({'message': 'Allenatore eliminato con successo. I Pokemon associati restano'}, status=200)
    
    except Allenatore.DoesNotExist:
        return JsonResponse({'error':"L'allenatore non esiste"}, status=404)
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status= 500)
    

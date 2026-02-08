# Pokedex API (Django)

Questo progetto è un'API RESTful per gestire un Pokedex, sviluppata con Django senza l'uso di Django Rest Framework (DRF), ma utilizzando viste basate su funzioni e `JsonResponse`.

L'applicazione permette di gestire due risorse principali:
- **Pokemon**: Le creature da catturare e allenare.
- **Allenatore**: Gli allenatori che possiedono i Pokemon.

## Requisiti

- Python 3.x
- Django
- **Database**: SQLite3

## Strumenti Utilizzati
- **Visual Studio Code (VS Code)**: Ambiente di sviluppo.
- **Postman**: Per testare le chiamate API.
- **DBeaver**: Per la gestione e visualizzazione del database sqlite3.

## Documentazione API

L'API espone i seguenti endpoint per interagire con i dati.

### Pokemon
Base URL: `/pokemon/`

#### 1. Ottieni la lista dei Pokemon
- **URL**: `/pokemon/`
- **Metodo**: `GET`
- **Descrizione**: Restituisce la lista completa di tutti i Pokemon nel database.

#### 2. Aggiungi un nuovo Pokemon
- **URL**: `/pokemon/`
- **Metodo**: `POST`
- **Body (JSON)**:
  ```json
  {
      "name": "Pikachu",
      "nr_pokedex": 25,
      "tipo": "Elettro",
      "livello": 5,
      "allenatore": "uuid-dell-allenatore" // Opzionale
  }
  ```
- **Descrizione**: Crea un nuovo Pokemon.

#### 3. Dettaglio, Modifica e Cancellazione
- **URL**: `/pokemon/<id>/` (dove `<id>` è l'UUID del Pokemon)

| Metodo | Descrizione | Body Esempio |
| :--- | :--- | :--- |
| `GET` | *Non implementato specificamente per singolo ID in questo path, usa la lista.* | - |
| `PATCH` | Aggiorna parzialmente un Pokemon (solo i campi forniti). | `{"livello": 6}` |
| `PUT` | Sostituisce interamente i dati del Pokemon. | `{ "name": "Raichu", "nr_pokedex": 26, "tipo": "Elettro", "livello": 20 }` |
| `DELETE` | Elimina il Pokemon specificato. | - |

---

### Allenatore
Base URL: `/allenatore/`

#### 1. Ottieni la lista degli Allenatori
- **URL**: `/allenatore/`
- **Metodo**: `GET`
- **Descrizione**: Restituisce la lista di tutti gli allenatori.

#### 2. Crea un nuovo Allenatore
- **URL**: `/allenatore/`
- **Metodo**: `POST`
- **Body (JSON)**:
  ```json
  {
      "name": "Ash",
      "surname": "Ketchum"
  }
  ```
- **Descrizione**: Registra un nuovo allenatore.

#### 3. Dettaglio, Modifica e Cancellazione
- **URL**: `/allenatore/<id>/` (dove `<id>` è l'UUID dell'Allenatore)

| Metodo | Descrizione | Body Esempio |
| :--- | :--- | :--- |
| `GET` | *Non implementato specificamente per singolo ID.* | - |
| `PATCH` | Aggiorna parzialmente i dati dell'allenatore. | `{"name": "Satoshi"}` |
| `DELETE` | Elimina l'allenatore. I Pokemon associati rimarranno nel database (il campo `allenatore` diventerà null). | - |

---

## Modelli Dati

### Pokemon
- **id_pokemon**: UUID (Chiave Primaria)
- **nr_pokedex**: Intero Positivo (Unico)
- **name**: Stringa (Unico)
- **livello**: Intero (Opzionale)
- **tipo**: Stringa (Default: 'Sconosciuto')
- **allenatore**: ForeignKey verso `Allenatore` (Opzionale, ON_DELETE=SET_NULL)

### Allenatore
- **id_allenatore**: UUID (PK)
- **name**: Stringa
- **surname**: Stringa

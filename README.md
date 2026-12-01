# 4a-isi-projet-back

# 🍽️ Pol-eat-heck : Back-end
 
Application web de **menus à la semaine avec système de réservation** réalisable pour le BDE pour un projet 4A d'ISI
Ce dépôt contient le **back-end** composé une API en **Python / FastAPI** qui sera connectée à une BDD.


## Équipe et dépôts
 
Projet réalisé par [@TezcatDev](https://github.com/TezcatDev), [@aymericbeluze](https://github.com/aymericbeluze) et [@Dilou04](https://github.com/Dilou04). Enseignant : [@esirem-chassel](https://github.com/esirem-chassel).
 
- Back-end (ce dépôt) : [4a-isi-projet-back](https://github.com/TezcatDev/4a-isi-projet-back)
- Front-end : [4a-isi-projet-front](https://github.com/TezcatDev/4a-isi-projet-front)
- Base de données : [4a-isi-projet-db](https://github.com/TezcatDev/4a-isi-projet-db), ajouté ici comme submodule dans `db/`

##Lancer le back
 
```bash
python -m venv .venv
source .venv/bin/activate      
pip install -r requirements.txt
fastapi dev main.py
```
lancer le script d'initialisation du dépôt `db` **depuis le dossier `db/`**, pour que `db_pol-eat-heck.db` soit créé à cet endroit.

Lancer l'API **depuis la racine du projet** :
```bash
fastapi dev
```

L'ensemble des routes + schéma de la BDD est disponible sur le google Docs suivant : 

https://docs.google.com/document/d/1JsLK7t1UwnlfNnzxO9Em7D_7orDRNyrTF7EZwsM0-jA/edit?usp=sharing


### Créer un administrateur
 
La création d'un compte admin n'est possible qu'en ligne de commande :
 
```bash
python create_admin_account.py
```

## Organisation du code
 
```
main.py                    point d'entrée FastAPI (routeurs, CORS)
database.py                moteur SQLite, session, PRAGMA foreign_keys
models.py                  tables SQLModel (miroir de db/)
schemas.py                 schémas d'entrée et de sortie de l'API
security.py                hash des mots de passe, création et lecture des JWT
dependencies.py            get_current_user, require_admin
utils.py                   fonctions partagées (fermetures, conversion utilisateur)
create_admin_account.py    création d'un administrateur
routers/                   un fichier par ressource (auth, products, menus, closures, orders, users)
db/                        sous-module : schéma SQL et script d'initialisation
```

### Formes renvoyées
 
- **Utilisateur** : `{id, username, is_admin, is_blocked}`
- **Produit** : `{id, name, description, quantity, price, available}`
- **Menu** : `{id, name, description, quantity, price, products: [{id_product, name, quantity}], availabilities: [{id, start_date, end_date, weekday}]}`
- **Fermeture** : `{id, start_date, end_date, id_admin, reason}`
- **Commande** : `{id, recovered, order_date, pickup_date, recovered_date, id_user, price, menus: [{id_menu, quantity, price}], products: [{id_product, quantity, price}]}`


##Convention de commits (Gitmoji)

| 🎉 | `:tada:` | Début du projet / premier commit |
| ✨ | `:sparkles:` | Nouvelle fonctionnalité (route, page…) |
| 🐛 | `:bug:` | Correction de bug |
| 🚑️ | `:ambulance:` | Correctif urgent |
| ♻️ | `:recycle:` | Refactorisation (même comportement, code plus propre) |
| 🎨 | `:art:` | Structure ou formatage du code |
| 📝 | `:memo:` | Documentation (README, schémas) |
| 🗃️ | `:card_file_box:` | Base de données (schéma, modèles, migrations) |
| 🔒️ | `:lock:` | Sécurité (auth, hash, permissions) |
| ✅ | `:white_check_mark:` | Ajout ou mise à jour de tests |
| 🔧 | `:wrench:` | Configuration |
| ➕ | `:heavy_plus_sign:` | Ajout d'une dépendance |
| ⬆️ | `:arrow_up:` | Mise à jour d'une dépendance |
| 🔥 | `:fire:` | Suppression de code ou de fichiers |
| 🚚 | `:truck:` | Déplacement ou renommage de fichiers |
| 🙈 | `:see_no_evil:` | Modification du `.gitignore` |
| 💄 | `:lipstick:` | Style / interface (côté front) |
| 🚧 | `:construction:` | Travail en cours |
| 🔀 | `:twisted_rightwards_arrows:` | Fusion de branches |

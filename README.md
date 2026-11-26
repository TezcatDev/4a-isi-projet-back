# 4a-isi-projet-back

# 🍽️ Pol-eat-heck : Back-end
 
Application web de **menus à la semaine avec système de réservation** réalisable pour le BDE pour un projet 4A d'ISI
Ce dépôt contient le **back-end** composé une API en **Python / FastAPI** qui sera connectée à une BDD.

L'ensemble des routes + schéma de la BDD est disponible sur le google Docs suivant : 

https://docs.google.com/document/d/1JsLK7t1UwnlfNnzxO9Em7D_7orDRNyrTF7EZwsM0-jA/edit?usp=sharing


##Lancer le back
 
```bash
python -m venv .venv
source .venv/bin/activate        #Git Bash
pip install -r requirements.txt
fastapi dev main.py
```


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

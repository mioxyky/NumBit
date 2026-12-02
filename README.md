# 🌐 NumBit

**NumBit** est une boîte à outils réseau écrite en Python pour les calculatrices **NumWorks**. Elle regroupe des outils de conversion binaire, d'analyse IPv4 et de calcul de sous-réseaux.

Les scripts sont disponibles en plusieurs langues. Chaque fichier est autonome : choisis simplement ta langue et transfère le script sur ta calculatrice.

## ✨ Fonctionnalités

- Conversion décimal ↔ binaire et IPv4 ↔ binaire
- Conversion CIDR ↔ masque
- Analyse d'une adresse IP/CIDR (réseau, broadcast, plage d'hôtes)
- Fiche mémo des classes IP
- Calcul de sous-réseaux (FLSM)

## 🌍 Langues disponibles

| Langue | Fichier |
|---|---|
| Français | [numbit-fr.py](src/numbit-fr.py) |
| English | [numbit-en.py](src/numbit-en.py) |
| Deutsch | [numbit-de.py](src/numbit-de.py) |
| Español | [numbit-es.py](src/numbit-es.py) |
| Italiano | [numbit-it.py](src/numbit-it.py) |
| Nederlands | [numbit-nl.py](src/numbit-nl.py) |
| Português | [numbit-pt.py](src/numbit-pt.py) |

## 📲 Installation

1. Choisis le fichier correspondant à ta langue dans le dossier [src](src/).
2. Ouvre le fichier, puis clique sur **Raw**.
3. Copie tout le code.
4. Colle-le dans un nouveau script Python sur [NumWorks](https://www.numworks.com/).
5. Envoie le script sur ta calculatrice.

Pour les étapes détaillées et le dépannage, consulte le **[guide d'installation](INSTALL.md)**.

## 🚀 Utilisation

Ouvre l'application **Python** de ta NumWorks, sélectionne le script NumBit et exécute-le. Le menu te permet ensuite de choisir l'outil souhaité.

## 🛠️ Compatibilité

- **Calculatrices :** NumWorks (selon la version du logiciel et la compatibilité MicroPython).
- **Ordinateur :** Python 3, sans dépendance externe.

Pour lancer le script français sur un ordinateur :

```bash
python3 src/numbit-fr.py
```

Sous Windows :

```bash
py src/numbit-fr.py
```

## 📄 Licence

NumBit est distribué sous licence **MIT**. Consulte le fichier [LICENSE](LICENSE).

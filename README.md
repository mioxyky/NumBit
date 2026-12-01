# 🌐 NumBit

**NumBit** est une boîte à outils réseau écrite en Python et conçue principalement pour les calculatrices **NumWorks**. Elle regroupe plusieurs outils pratiques pour les conversions binaires et les calculs d'adressage IPv4.

Le projet peut être utile aux étudiants qui souhaitent s'entraîner ou vérifier leurs calculs de réseau (SNT, NSI, BTS SIO, BUT R&T…).

---

## ✨ Fonctionnalités

NumBit propose un menu interactif composé de **5 modules** :

1. **Conversion décimal ↔ binaire**
   - Conversion d'un nombre en binaire, avec affichage sur 8 bits.
   - Conversion d'une adresse IPv4 ou d'un masque entre décimal pointé et binaire.
2. **Conversion CIDR ↔ masque**
   - Conversion d'une notation CIDR (ex. `/24`) en masque décimal et binaire, et inversement.
3. **Analyse d'une adresse IP/CIDR**
   - Identification des adresses privées (RFC 1918) et publiques.
   - Affichage de l'adresse réseau, du broadcast, de la plage d'hôtes et du nombre d'hôtes.
4. **Fiche mémo des classes IP**
   - Rappel des plages des classes A à E et des plages privées associées.
5. **Calcul de sous-réseaux (FLSM)**
   - Calcul des bits empruntés, du nouveau CIDR, du masque et des sous-réseaux.

---

## 📲 Installation

Tu veux installer NumBit sur ta calculatrice ? Consulte le guide détaillé :

**➡️ [Lire le guide d'installation complet](INSTALL.md)**

Il explique comment récupérer le script, l'ajouter à ton compte NumWorks, l'envoyer sur ta calculatrice et résoudre les problèmes courants.

---

## 🚀 Utilisation

1. Ouvre l'application **Python** sur ta calculatrice NumWorks.
2. Sélectionne le script **NumBit**.
3. Lance-le, puis choisis une fonctionnalité dans le menu en saisissant son numéro.

### Exemples de saisies

- **Conversions :** `192.168.1.1`, `42`, `101010`
- **CIDR / masque :** `/24`, `24`, `255.255.255.0`
- **Analyse IP :** `172.16.45.12/20`
- **Sous-réseaux :** réseau `192.168.10.0/24` avec `4` sous-réseaux.

---

## 🛠️ Compatibilité

- **Calculatrices :** NumWorks (selon la version du logiciel et la compatibilité MicroPython).
- **Ordinateur :** Python 3, sans dépendance externe.

Pour lancer le script sur un ordinateur, télécharge [`scrypt.py`](scrypt.py), ouvre un terminal dans son dossier et exécute :

```bash
python3 scrypt.py
```

Sous Windows, tu peux également utiliser :

```bash
py scrypt.py
```

---

## 📄 Licence

NumBit est distribué sous licence **MIT**. Tu peux consulter les conditions dans le fichier [LICENSE](LICENSE).

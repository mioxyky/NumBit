# 🌐 NumBit

**NumBit** est une boîte à outils réseau tout-en-un écrite en Python et spécialement conçue pour les calculatrices **NumWorks** (compatible avec la bibliothèque standard MicroPython). 

> 💡 *À la base, j'ai développé ce script pour mon usage perso en cours et surtout pendant les **évaluations**, afin d'aller beaucoup plus vite sur les conversions binaires et de vérifier mes calculs d'adressage IP sans perdre de temps.*

Il est idéal pour les étudiants (SNT, NSI, BTS SIO, BUT R&T...) qui souhaitent vérifier rapidement leurs calculs d'adressage IPv4 et de sous-réseaux directement sur leur calculatrice.

---

## ✨ Fonctionnalités

Le script propose un menu interactif composé de **5 modules** :

1. **Conversion Décimal ↔ Binaire**
   * Convertit un nombre simple (affichage brut et sur 8 bits).
   * Convertit automatiquement une adresse IPv4 ou un masque complet (format décimal pointé ↔ 32 bits avec ou sans points).
2. **Conversion CIDR ↔ Masque**
   * Passe d'une notation CIDR (ex: `/24` ou `24`) au masque décimal et binaire, et inversement.
3. **Analyse complète d'une IP/CIDR**
   * Détermine si l'adresse est **Publique** ou **Privée** (RFC 1918).
   * Affiche l'IP en binaire, le masque, l'adresse réseau, l'adresse de broadcast, la plage d'hôtes utilisables et le nombre total d'hôtes ($2^n - 2$).
4. **Fiche mémo des Classes IP (A à E)**
   * Rappel rapide des plages d'adresses, des plages privées associées et du nombre d'hôtes par défaut.
5. **Calculateur de Sous-Réseaux (Subnetting FLSM)**
   * Calcule le nombre de bits empruntés, le nouveau CIDR, le nouveau masque et liste chaque sous-réseau (adresse réseau, plage utilisable, broadcast) avec pagination adaptée à l'écran de la NumWorks.

---

## 📲 Installation sur NumWorks

1. Télécharge le fichier `numbit.py` depuis ce dépôt.
2. Rends-toi sur le site officiel [://numworks.com](https://://numworks.com/) et connecte-toi à ton compte.
3. Va dans l'onglet **Scripts Python** > **Ajouter un script** et importe le fichier (ou copie-colle le code).
4. Branche ta calculatrice NumWorks en USB à ton ordinateur et clique sur **Envoyer sur ma calculatrice**.

---

## 🚀 Utilisation

1. Sur ta NumWorks, ouvre l'application **Python**.
2. Sélectionne `numbit.py` et appuie sur **OK** (ou **Exécuter le script**).
3. Choisis l'option souhaitée à l'aide du pavé numérique (`1` à `5`, ou `0` pour quitter).

### Exemples de saisies acceptées

* **Option 1 (Conversions) :** `192.168.1.1`, `11000000.10101000.00000001.00000001`, `42`, `101010`
* **Option 2 (CIDR/Masque) :** `/24`, `24`, `255.255.255.0`
* **Option 3 (Analyse) :** `172.16.45.12/20`
* **Option 5 (Subnetting) :** Réseau `192.168.10.0/24` avec `4` sous-réseaux.

---

## 🛠️ Compatibilité

* **Calculatrices :** NumWorks (Epsilon / Omega / Upsilon)
* **PC :** Fonctionne également avec Python 3 sans aucune dépendance externe (`python3 numbit.py`).

---

## 📄 Licence

Ce projet est libre d'utilisation et de modification pour un usage personnel ou éducatif.

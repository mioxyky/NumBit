# Guide d'installation de NumBit

Ce guide explique comment installer **NumBit** sur une calculatrice **NumWorks**. Aucune connaissance en programmation n'est nécessaire : il suffit de copier le script dans l'éditeur NumWorks, puis de l'envoyer sur la calculatrice.

> **À savoir :** le fichier Python du dépôt s'appelle actuellement `scrypt.py`. Dans l'éditeur NumWorks, tu peux donner au script le nom `NumBit`.

## Sommaire

- [1. Prérequis](#1-prérequis)
- [2. Récupérer le script NumBit](#2-récupérer-le-script-numbit)
- [3. Créer le script sur NumWorks](#3-créer-le-script-sur-numworks)
- [4. Envoyer NumBit sur la calculatrice](#4-envoyer-numbit-sur-la-calculatrice)
- [5. Lancer NumBit](#5-lancer-numbit)
- [6. Dépannage](#6-dépannage)
- [7. Utiliser NumBit sur un ordinateur](#7-utiliser-numbit-sur-un-ordinateur)

---

## 1. Prérequis

Avant de commencer, vérifie que tu as :

- Une calculatrice **NumWorks**.
- Un ordinateur avec une connexion Internet.
- Un câble USB permettant le transfert de données.
- Un compte NumWorks : [créer ou ouvrir un compte](https://www.numworks.com/fr/).

NumBit n'utilise aucune bibliothèque externe : il n'y a rien d'autre à installer.

## 2. Récupérer le script NumBit

1. Ouvre le dépôt GitHub : [Mioxyky/NumBit](https://github.com/Mioxyky/NumBit).
2. Ouvre le fichier **`scrypt.py`**.
3. Clique sur le bouton **Raw** pour afficher le code brut.
4. Sélectionne tout le code (Ctrl + A), puis copie-le (Ctrl + C).

Garde cette page ouverte : tu vas coller le code dans l'éditeur NumWorks à l'étape suivante.

## 3. Créer le script sur NumWorks

1. Ouvre le site officiel : [numworks.com](https://www.numworks.com/).
2. Connecte-toi à ton compte NumWorks.
3. Clique sur ton nom de compte, puis ouvre **Mes scripts**.
4. Clique sur **Nouveau script**.
5. Donne-lui le nom **NumBit**.
6. Dans l'éditeur Python, colle le code copié précédemment (Ctrl + V).
7. Vérifie que le code apparaît correctement dans l'éditeur.

Le script est enregistré sur ton compte NumWorks.

## 4. Envoyer NumBit sur la calculatrice

1. Allume ta calculatrice NumWorks.
2. Branche-la à l'ordinateur avec le câble USB.
3. Retourne dans la page **Mes scripts** de ton compte NumWorks.
4. Sélectionne le script **NumBit**.
5. Clique sur **Envoyer sur ma calculatrice**.
6. Attends la fin du transfert avant de débrancher le câble.

NumBit devrait maintenant être disponible dans l'application Python de ta calculatrice.

## 5. Lancer NumBit

1. Débranche la calculatrice de l'ordinateur.
2. Ouvre l'application **Python** sur ta NumWorks.
3. Sélectionne le script **NumBit**.
4. Lance-le avec le bouton **Exécuter**.

Le menu principal s'affiche :

```text
=== TP RESEAU ===
1. Conv. Nb / IP / Masq
2. CIDR <-> Masque
3. Analyser IP/CIDR
4. Fiche Classes A-E
5. Calcul Sous-Reseaux
0. Quitter
```

Choisis une fonctionnalité en saisissant son numéro, puis valide avec **OK**.

Pour revenir au menu après une opération, suis l'indication affichée à l'écran et appuie sur **OK**.

## 6. Dépannage

### La calculatrice n'est pas détectée

- Vérifie que la calculatrice est allumée.
- Essaie un autre port USB.
- Vérifie que ton câble USB permet le transfert de données : certains câbles servent uniquement à la recharge.
- Débranche puis rebranche la calculatrice, et actualise la page NumWorks.

### Le bouton « Envoyer sur ma calculatrice » n'apparaît pas

- Vérifie que tu es connecté à ton compte NumWorks.
- Vérifie que la calculatrice est branchée en USB.
- Essaie avec un autre navigateur récent.

### NumBit n'apparaît pas dans l'application Python

- Vérifie que tu as bien envoyé le script sur la calculatrice.
- Retourne dans **Mes scripts**, sélectionne NumBit et recommence le transfert.
- Vérifie que le transfert s'est terminé avant de débrancher la calculatrice.

### Une erreur apparaît lorsque tu exécutes le script

- Vérifie que tu as copié l'intégralité du contenu de `scrypt.py`.
- Recommence le copier-coller depuis le bouton **Raw** de GitHub.
- Si l'erreur persiste, note le message affiché et ouvre une [issue sur GitHub](https://github.com/Mioxyky/NumBit/issues).

## 7. Utiliser NumBit sur un ordinateur

NumBit peut également être exécuté sur un ordinateur avec Python 3 installé.

1. Télécharge le fichier [`scrypt.py`](https://github.com/Mioxyky/NumBit/blob/main/scrypt.py).
2. Ouvre un terminal dans le dossier où se trouve le fichier.
3. Lance la commande correspondant à ton système :

**Windows :**

```bash
py scrypt.py
```

**Linux / macOS :**

```bash
python3 scrypt.py
```

---

## Besoin d'aide ?

Si tu rencontres un problème ou si tu souhaites proposer une amélioration, tu peux ouvrir une [issue sur le dépôt GitHub](https://github.com/Mioxyky/NumBit/issues).

*NumBit — un petit outil pour faciliter les calculs réseau sur NumWorks.*

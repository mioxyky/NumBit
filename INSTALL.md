# Guide d'installation de NumBit

Ce guide explique comment installer **NumBit** sur une calculatrice **NumWorks**.

## 1. Choisir sa langue

Ouvre le dossier [src](https://github.com/mioxyky/NumBit/tree/main/src) et choisis le script correspondant à ta langue :

- [Français](https://github.com/mioxyky/NumBit/blob/main/src/numbit-fr.py)
- [English](https://github.com/mioxyky/NumBit/blob/main/src/numbit-en.py)
- [Deutsch](https://github.com/mioxyky/NumBit/blob/main/src/numbit-de.py)
- [Español](https://github.com/mioxyky/NumBit/blob/main/src/numbit-es.py)
- [Italiano](https://github.com/mioxyky/NumBit/blob/main/src/numbit-it.py)
- [Nederlands](https://github.com/mioxyky/NumBit/blob/main/src/numbit-nl.py)
- [Português](https://github.com/mioxyky/NumBit/blob/main/src/numbit-pt.py)

Chaque fichier contient une version complète et indépendante de NumBit.

## 2. Copier le script

1. Ouvre le fichier de ta langue sur GitHub.
2. Clique sur **Raw**.
3. Sélectionne tout le code avec `Ctrl + A`.
4. Copie-le avec `Ctrl + C`.

## 3. Créer le script sur NumWorks

1. Ouvre le site officiel [numworks.com](https://www.numworks.com/).
2. Connecte-toi à ton compte NumWorks.
3. Ouvre **Mes scripts**.
4. Crée un nouveau script et donne-lui le nom **NumBit**.
5. Colle le code copié dans l'éditeur Python.

## 4. Envoyer le script sur la calculatrice

1. Allume ta calculatrice et branche-la à ton ordinateur avec un câble USB de données.
2. Retourne dans **Mes scripts**.
3. Sélectionne NumBit et clique sur **Envoyer sur ma calculatrice**.
4. Attends la fin du transfert avant de débrancher le câble.

## 5. Lancer NumBit

Ouvre l'application **Python** sur ta calculatrice, sélectionne **NumBit**, puis exécute le script.

## Dépannage

**La calculatrice n'est pas détectée**
- Vérifie qu'elle est allumée et que le câble USB permet le transfert de données.
- Essaie un autre port USB ou navigateur.

**Le script n'apparaît pas**
- Vérifie que le transfert est terminé.
- Retourne dans Mes scripts et recommence l'envoi.

**Une erreur apparaît**
- Vérifie que tu as copié l'intégralité du fichier.
- Vérifie que tu as choisi le script correspondant à ta calculatrice et à ta langue.
- Si le problème persiste, ouvre une [issue GitHub](https://github.com/mioxyky/NumBit/issues).

## Utiliser NumBit sur un ordinateur

Avec Python 3 installé, ouvre un terminal à la racine du dépôt et lance :

```bash
python3 src/numbit-fr.py
```

Sous Windows :

```bash
py src/numbit-fr.py
```

---

*NumBit — des outils réseau simples pour NumWorks.*

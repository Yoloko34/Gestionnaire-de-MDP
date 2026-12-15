# Gestionnaire de mots de passe

Une application de bureau en Python (Tkinter) qui génère, évalue, enregistre et supprime des mots de passe.

> **Projet d'apprentissage : n'y mettez pas de vrais mots de passe.** Le coffre est un fichier JSON non chiffré et le mot de passe d'accès est écrit dans le code.

## Lancer l'application

```
python mdp2.py
```

Aucune bibliothèque à installer. Le mot de passe d'accès est `Admin`.

## Comment un mot de passe est noté

La note sur 11 additionne les majuscules, les minuscules, les chiffres, les caractères spéciaux (2 points chacun) et la longueur (3 points).

Ce calcul ne repère pas les mots du dictionnaire : `Montpellier34` est jugé « moyen », alors qu'il serait facile à deviner.

## Ce qu'il faudrait pour un vrai outil

- chiffrer le coffre avec une clé dérivée d'un mot de passe maître
- remplacer `random` par `secrets` pour la génération
- comparer les mots de passe à une liste de mots de passe connus

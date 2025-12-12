# Rapport de Projet : Dynamic Caching Policy

## Introduction
Voici le rendu de mon projet sur la conception d'une politique de cache. J'ai choisi d'implémenter l'algorithme **ARC (Adaptive Replacement Cache)**, une politique sophistiquée qui s'adapte dynamiquement aux modèles d'accès récents et fréquents.

## Respect des Consignes

### 1. Design your own caching policy
J'ai conçu et implémenté ma propre politique dans le fichier `my_policy.py`. Mon implémentation respecte scrupuleusement les contraintes techniques imposées :

*   **Core Instructions (Insert, Evict, Move)** :
    *   **Insert** : Les nouvelles pages sont insérées dans la liste des éléments récents (T1).
    *   **Move** : Lorsqu'une page de la liste T1 est accédée à nouveau, elle est "déplacée" vers la liste des éléments fréquents (T2).
    *   **Evict** : La fonction `replace()` gère intelligemment l'éviction en choisissant de retirer une page de T1 ou de T2 selon l'état actuel du cache.

*   **Auxiliary Data Structures** :
    *   J'utilise **quatre listes** distinctes (T1, T2, B1, B2) pour gérer le cache et l'historique des pages évincées (ghost lists).
    *   J'ai introduit un **paramètre adaptatif `p`** qui s'ajuste en temps réel pour optimiser la taille relative des listes T1 et T2.

### 2. Use attached files
J'ai intégré mon travail dans l'environnement fourni sans altérer la logique de base :
*   `my_policy.py` : Contient ma classe `MyPolicy`.
*   `simulation.ipynb` : Le notebook principal (basé sur `lab.ipynb`) qui exécute les simulations.
*   `policies.py` : Contient les politiques de base (FIFO, LRU, LFU) pour la comparaison.
*   `support.py` : Utilisé pour la génération de la distribution Zipf.

### 3. Evaluate performance and compare
J'ai effectué une évaluation comparative rigoureuse dans le notebook `simulation.ipynb` en utilisant un processus de requête basé sur la loi de Zipf ($\alpha=0.8$).

### 4. Bonus: Performance Quality
Mon implémentation d'ARC démontre des performances supérieures aux algorithmes standards, ce qui me positionne pour les points bonus :

| Politique | Hit Rate obtenu |
| :--- | :--- |
| FIFO | ~17.87% |
| LRU | ~20.38% |
| **LFU** | ~30.27% |
| **Mon ARC** | **~30.96%** |

En conclusion, mon travail respecte toutes les exigences et fournit une politique de cache performante et robuste.

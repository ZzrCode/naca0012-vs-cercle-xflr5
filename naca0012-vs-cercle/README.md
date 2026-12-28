# NACA 0012 vs Cercle sur XFLR5

J'ai voulu comparer un profil d'aile classique (**NACA 0012**) et un **cercle** en 2D sur XFLR5 (v6.61) pour voir la différence entre leurs courbes de portance (Cl) et de traînée (Cd).

## Paramètres de la simulation
- **Reynolds** : 5,56 × 10⁶ (correspondant à une vitesse d'environ 300 km/h sur une corde de 1 m)
- **Mach** : 0,24
- **NCrit** : 9
- **Angles d'incidence (Alpha)** : de 0° à 10°, par pas de 1°
- **Type de polaire** : T1 (vitesse fixe)
- **Transition forcée** : x/c = 1 (extrados et intrados)

## Ce que j'ai obtenu

### Le NACA 0012 : fonctionne
 **Haut gauche — `Cl` en fonction de `Cd` (Portance selon Traînée) :**  
   Plus l'aile crée de portance (`Cl` monte de `0` à environ `1,18`), plus elle freine (`Cd` monte d'environ `0,0051` à `0,0105`).

 **Haut droit — `Cl` en fonction de `Alpha` (Portance selon l'angle) :**  
   Plus on incline l'aile (`Alpha` de `0°` à `10°`), plus elle porte. La courbe monte en ligne droite de `0` à environ `1,18`.

 **Bas droit — `Cd` en fonction de `Alpha` (Traînée selon l'angle) :**  
   Plus on incline l'aile (`Alpha` de `0°` à `10°`), plus la traînée augmente doucement, passant d'environ `0,0051` à `0,0105`.

![Polaires NACA 0012]([naca0012-vs-cercle/Images/naca0012_polars.png](https://github.com/ZzrCode/naca0012-vs-cercle-xflr5/blob/667cadddbd59e2fde0245ca8932fd8aa84a42bcd/naca0012-vs-cercle/Images/naca0012_polars.png))

### Le Cercle : 0 point calculé
Pour le cercle, XFLR5 m'a affiché `Number of data points = 0`. Le solveur (XFoil) n'a réussi à converger sur aucun angle.

![Non-convergence cercle]([naca0012-vs-cercle/Images/cercle_non_convergence.png](https://github.com/ZzrCode/naca0012-vs-cercle-xflr5/blob/2786118940e7e1e0a99f433c55d7a3a58390cd83/naca0012-vs-cercle/Images/cercle_non_convergence.png))

ce qui est normal car XFoil est fait pour des profils fins où l'air reste collé. Sur un cercle, l'écoulement décolle trop violemment à l'arrière et crée un gros sillage (tourbillon) que le solveur ne sait pas gérer. Pour vraiment simuler le cercle, il faudrait passer sur un vrai code CFD (ex : OpenFOAM / Navier-Stokes).

## Contenu du dossier
```text
├── naca0012-vs-cercle/
│   ├── Images/
│   │   ├── naca0012_polars.png
│   │   └── cercle_non_convergence.png
│   ├── Résultat/
│   │   ├── naca0012_polar_Re5.56e6_M0.24.txt
│   │   └── cercle_polar_Re5.56e6_M0.24.txt
│   ├── src/
│   │   ├── generate_circle.py
│   │   ├── cercle.dat
│   │   └── naca0012_vs_cercle_Re5.56e6

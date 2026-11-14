# Résumé des divergences

| Format | Entrées | Génération (s) |
|---|---|---|
| plaque | 130 | 2.22 |
| ipv4 | 106 | 11.14 |
| email | 111 | 35.38 |
| nir | 95 | 65.89 |

| Format | Cible | Type | Nombre |
|---|---|---|---|
| email | classique_w | faux positif | 45 |
| email | non_espaces | faux positif | 55 |
| email | owasp | faux negatif | 31 |
| ipv4 | naive | faux positif | 46 |
| ipv4 | stackoverflow | faux positif | 28 |
| nir | avec_mois | faux positif | 30 |
| nir | quinze_chiffres | faux positif | 35 |
| plaque | ancree_dollar | faux positif | 50 |
| plaque | naive_sans_ancrage | faux positif | 70 |
| plaque | presque_stricte | faux negatif | 30 |
# Audit d'accessibilité automatique (RGAA 4.1 / WCAG 2.1 AA)

Site : `/home/claude/gh-loges/site` — moteur axe-core + contrôles RGAA complémentaires.

**1 type(s) de non-conformité détecté(s).** Un audit automatique ne suffit pas à déclarer une conformité : voir la partie manuelle dans references/verification.md.

- **[minor] target-size** — All touch targets must be 24px large, or leave sufficient space (WCAG 2.2, hors RGAA 4.1 : à améliorer, non bloquant)  
  où : ma-carte, téléphone, clair (2), résultat d'adresse, téléphone, light (2), ma-carte, téléphone, sombre (2), résultat d'adresse, téléphone, dark (2)  
  ex. : `.leaflet-marker-icon.leaflet-interactive.leaflet-zoom-animated:nth-child(19) —   Target has insufficient size because it is partially obscured (smallest space is 26px by 2px, should be at least 24px by 24px)`  
  ex. : `.leaflet-marker-icon.leaflet-interactive.leaflet-zoom-animated:nth-child(20) —   Target has insufficient size because it is partially obscured (smallest space is 26px by 13px, should be at least 24px by 24px)`  

Titres de page rencontrés : 6 (un par rubrique)

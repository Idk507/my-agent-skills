---
name: design-systems-and-tokens
description: "Create or extend design tokens and component specs (primitive, semantic, component layers; light and dark themes). Use when setting up theming, fixing inconsistent UI or before building a component library."
---

# Design Systems and Tokens

1. Inventory what exists (CSS variables, Tailwind config, components). Extend it; do not add a second system.
2. Three layers: **primitive** (`blue-600`), **semantic** (`color.text.primary`), **component** (`button.bg`). Components read semantic or component tokens only.
3. Scales: spacing on a 4 px base, a short type scale, a few radii and shadows.
4. Themes swap semantic values. Check contrast in every theme (4.5:1 text, 3:1 UI).
5. Spec each component: anatomy, variants, states, keyboard behaviour, do and don't.

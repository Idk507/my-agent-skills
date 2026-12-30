---
name: react-native-and-upgrades
description: "Apply CallStack/Vercel React Native performance best practices and step-by-step version upgrades. Do not use for desktop-only web apps."
domain: 01-software-engineering
source: https://github.com/VoltAgent/claude-code-skills
license: "MIT"
---
<!-- Attribution: Synthesized from VoltAgent/claude-code-skills (https://github.com/VoltAgent/claude-code-skills) | License: MIT -->
# React Native And Upgrades

> **Source**: [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Key Practices
- **Performance**: avoid unnecessary re-renders in `FlatList`/`FlashList`, memoize renderItem, keep animations on the UI thread (Reanimated/worklets).
- **Upgrades**: diff native iOS (`Podfile`, `AppDelegate`) and Android (`build.gradle`, `MainApplication`) templates carefully; clear Metro/Gradle/DerivedData caches.
- **Verification**: test both iOS simulator and Android emulator builds after native dependency bumps.

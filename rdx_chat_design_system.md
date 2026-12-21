---
name: "RDX Chat — WhatsApp Android Design System"
description: "High-fidelity WhatsApp Android Material 3 design system customized with RDX Chat branding and Vikas RDX Owner Help identity."
---

## Overview

RDX Chat recreates the authentic **WhatsApp Android Material 3** interface with pixel-accurate layout, navigation, typography, and interaction patterns while preserving RDX Chat branding (`com.rdxffyt.chat`) and the pinned **Vikas RDX Owner Help** identity.

The visual language is clean, utilitarian, and unmistakable: crisp `#FFFFFF` surfaces, `#111B21` high-contrast ink, `#1DAB61` WhatsApp brand green accents, `#D8FDD2` active navigation pills, `#EFEAE2` warm chat wallpaper, and `#D9FDD3` outgoing message bubbles.

## Colors

The palette pairs WhatsApp Android's signature light-mode surfaces and brand greens with contrast-compliant Material 3 semantic roles.

- **Primary (`#006552` / `#008069`):** High-contrast WhatsApp teal-green for primary action buttons, links, and interactive controls with `#FFFFFF` text.
- **Brand Green (`#1DAB61`):** Authentic WhatsApp Material 3 green for the top app bar wordmark, Floating Action Buttons (FAB), unread indicators, and active tab icons.
- **Chat Surfaces (`#EFEAE2`, `#D9FDD3`, `#FFFFFF`):** Authentic WhatsApp conversation wallpaper, outgoing green bubble, and incoming white bubble.
- **Owner Accent (`#D97706` / `#FEF3C7`):** Warm gold crown and `OWNER` badge treatment reserved exclusively for **Vikas RDX Owner Help**.

```yaml
colors:
  whatsapp-green: "#1DAB61"
  whatsapp-teal: "#008069"
  chat-wallpaper: "#EFEAE2"
  bubble-outgoing: "#D9FDD3"
  bubble-incoming: "#FFFFFF"
  nav-pill: "#D8FDD2"
  nav-pill-text: "#0A3622"
  search-pill: "#F0F2F5"
  read-tick: "#53BDEB"
  owner-gold: "#B45309"
  owner-gold-bg: "#FEF3C7"
  encryption-bg: "#FFF5C4"
  encryption-text: "#54656F"
  light:
    primary: "#006552"
    on-primary: "#FFFFFF"
    primary-container: "#008069"
    on-primary-container: "#D8FFF1"
    secondary: "#006D3A"
    on-secondary: "#FFFFFF"
    secondary-container: "#D8FDD2"
    on-secondary-container: "#0A3622"
    tertiary: "#8E4232"
    on-tertiary: "#FFFFFF"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#FFFFFF"
    on-background: "#111B21"
    surface: "#FFFFFF"
    surface-dim: "#E9EDEF"
    surface-bright: "#FFFFFF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F7F8FA"
    surface-container: "#F0F2F5"
    surface-container-high: "#E9EDEF"
    surface-container-highest: "#D9E4EC"
    on-surface: "#111B21"
    surface-variant: "#E9EDEF"
    on-surface-variant: "#54656F"
    outline: "#667781"
    outline-variant: "#D1D7DB"
    inverse-surface: "#202C33"
    inverse-on-surface: "#E9EDEF"
    inverse-primary: "#76D8BD"
    shadow: "#000000"
    scrim: "#000000"
  dark:
    primary: "#76D8BD"
    on-primary: "#00382C"
    primary-container: "#008069"
    on-primary-container: "#D8FFF1"
    secondary: "#5EDE8E"
    on-secondary: "#00391B"
    secondary-container: "#005141"
    on-secondary-container: "#D8FFF1"
    tertiary: "#FFB4A5"
    on-tertiary: "#5A1B0F"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#0B141A"
    on-background: "#E9EDEF"
    surface: "#0B141A"
    surface-dim: "#0B141A"
    surface-bright: "#202C33"
    surface-container-lowest: "#080E12"
    surface-container-low: "#111B21"
    surface-container: "#1F2C34"
    surface-container-high: "#233138"
    surface-container-highest: "#2A3942"
    on-surface: "#E9EDEF"
    surface-variant: "#202C33"
    on-surface-variant: "#8696A0"
    outline: "#8696A0"
    outline-variant: "#2A3942"
    inverse-surface: "#E9EDEF"
    inverse-on-surface: "#111B21"
    inverse-primary: "#006B58"
    shadow: "#000000"
    scrim: "#000000"
```

## Typography

WhatsApp Android uses **Roboto** across all UI surfaces, list rows, timestamps, and message bubbles, paired with **Roboto Mono** for package IDs (`com.rdxffyt.chat`) and technical metadata.

```yaml
typography:
  display-lg:
    fontFamily: "Roboto"
    fontSize: 34px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.25px
  display-lg-mobile:
    fontFamily: "Roboto"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.2px
  headline-lg:
    fontFamily: "Roboto"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 28px
    letterSpacing: -0.2px
  headline-md:
    fontFamily: "Roboto"
    fontSize: 20px
    fontWeight: 500
    lineHeight: 26px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Roboto"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0px
  title-md:
    fontFamily: "Roboto"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: 0.1px
  body-lg:
    fontFamily: "Roboto"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0.1px
  body-md:
    fontFamily: "Roboto"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19px
    letterSpacing: 0.15px
  label-lg:
    fontFamily: "Roboto"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Roboto"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Roboto"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0.25px
  mono-sm:
    fontFamily: "Roboto Mono"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

Mobile-first Android layout designed for `390 x 844` (and responsive across `375 x 812` and `430 x 932`), centered on desktop in a realistic phone viewport. Uses a strict `4px` base grid: `16px` horizontal screen padding on list rows and headers, `12px` avatar-to-text gap, `72px` standard WhatsApp chat row height, `64px` top app bar, and `72px` Material 3 bottom navigation bar.

```yaml
spacing:
  gutter-2xs: 2px
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  row-py: 12px
  page-px: 16px
```

## Elevation & Depth

WhatsApp Android Material 3 is predominantly flat, relying on subtle hairline dividers (`#E9EDEF`), tonal surface steps (`#FFFFFF` vs `#F0F2F5`), and soft elevation only on Floating Action Buttons (`0 4px 12px rgba(0,0,0,0.18)`), message bubbles (`0 1px 1px rgba(17,27,33,0.08)`), and overflow menus.

## Shapes

Circular `9999px` avatars, pill-shaped `9999px` search bars, filter chips, bottom nav active indicators, and message composer inputs; `16px` rounded square Material 3 FABs; `12px` message bubbles with a sharp `2px` tail corner.

```yaml
rounded:
  none: 0px
  xs: 2px
  sm: 6px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Snappy Android Material 3 transitions: `100ms` ripple/press feedback on list rows and icon buttons, `200ms` decelerating slide transitions between screens, and instant active-pill scaling on the bottom navigation bar.

```yaml
motion:
  state-change:
    duration: 100ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 200ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone:** Direct, authentic WhatsApp Android microcopy ("Search…", "Type a message", "End-to-end encrypted", "Chats", "Updates", "Calls").
- **Capitalisation:** Sentence case for all labels, settings items, and empty states; `OWNER` badge in uppercase.
- **Data Purity:** Never invent fake contacts, fake phone numbers, or fake messages. Only **Vikas RDX Owner Help** appears as the permanent pinned chat; all other lists use authentic WhatsApp-style empty states.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Avatar** → `@components/avatar.html` — `avatar-image`, `avatar-editable`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **List** → `@components/list.html` — `list-single`, `list-two-line`, `list-leading-icon`, `list-trailing-action`, `list-interactive`, `list-interactive-2`
- **Searchbar** → `@components/searchbar.html` — `searchbar-standard`, `searchbar-with-suggestions`
- **Tabs** → `@components/tabs.html` — `tabs-horizontal`, `tabs-with-icon`

# Design System Inspiration of Tencent Cloud

This document is a reverse-engineered DESIGN.md for Tencent Cloud (`https://cloud.tencent.com/`), observed from the public homepage on April 14, 2026. It is based on live DOM inspection, computed styles, and rendered screenshots. Values labeled as inferred are practical approximations for design reproduction, not official Tencent Cloud design tokens.

## 1. Visual Theme & Atmosphere

Tencent Cloud's current homepage presents cloud infrastructure through an AI-era marketing lens: precise, technical, and enterprise-safe, but wrapped in a soft luminous atmosphere. The visual system is built around a confident Tencent blue core, layered into gradients that drift toward indigo and violet. White and pale blue surfaces dominate the canvas, while glossy 3D ribbons, orbital light trails, and translucent overlays create motion without sacrificing trust.

The tone is more polished and cinematic than a typical cloud dashboard, but it never becomes playful in the consumer sense. The site balances three simultaneous impressions:

- large-scale infrastructure credibility
- forward-looking AI momentum
- clean product discoverability

The result feels like "serious cloud platform, rendered with modern AI-launch energy."

**Key Characteristics**

- Core brand blue anchored at `#0052D9`
- Frequent blue-to-indigo gradients for CTAs and active emphasis
- Pale sky-tinted backgrounds instead of plain white hero canvases
- Black and near-black typography for primary statements
- Blue-gray secondary text instead of neutral gray
- Frosted white content cards laid over illustrated backdrops
- Violet used as a supporting accent, especially in chips and glow trails
- Decorative backgrounds rely heavily on image-led atmospherics and subtle gradient screens

## 2. Color Palette & Roles

### Core Brand & Interaction Colors

- **Tencent Cloud Blue** (`#0052D9` / `rgb(0, 82, 217)`): primary brand and main interactive color; top registration button, hero accent text, active emphasis
- **Indigo Accent** (`#4656FF` / `rgb(70, 86, 255)`): paired with brand blue in CTA gradients
- **CTA Gradient** (`linear-gradient(90deg, #0052D9, #4656FF)`): primary action treatment on the hero
- **CTA Gradient Variant** (`linear-gradient(90deg, #0052D9 6.47%, #606EFF)`): secondary observed button variant
- **Blue Gradient Variant** (`linear-gradient(90deg, #235CF0 2.5%, #606EFF)`): alternate action / emphasis gradient

### Supporting Accent Colors

- **Violet Chip Start** (`#5678F5` / `rgb(86, 120, 245)`): promotional tag gradients
- **Violet Chip End** (`#9275FF` / `rgb(146, 117, 255)`): promotional tag gradients
- **Highlight Violet** (`#7F76FF` / `rgb(127, 118, 255)`): recurring accent color in small highlights
- **Orbit Violet** (`#CE78FF` / `rgb(206, 120, 255)`): decorative conic-gradient trail color
- **Orbit Blue** (`#3E78FF` / `rgb(62, 120, 255)`): decorative conic-gradient trail color paired with violet

### Atmospheric Background Colors

- **Hero Sky** (`#ECF2FF` / `rgb(236, 242, 255)`): main hero background fill
- **Soft Blue Surface** (`#E5EFFF` / `rgb(229, 239, 255)`): observed in section gradients and light fills
- **Pale Blue Surface** (`#E2EBFF` / `rgb(226, 235, 255)`): companion tint in section gradients
- **Cool Media Fill** (`#AECDFF` / `rgb(174, 205, 255)`): observed in media panel backgrounds
- **Mist Gradient** (`linear-gradient(90deg, rgba(233, 241, 255, 0.6), rgba(236, 227, 255, 0.6))`): soft section wash bridging blue and lavender
- **Screen Overlay** (`linear-gradient(135deg, rgba(84, 184, 255, 0.04), rgba(141, 132, 255, 0.04) 23.69%, rgba(255, 105, 155, 0.04) 63.72%, rgba(255, 199, 121, 0.04))`): ultra-light aurora-like decorative layer

### Surface & Card Colors

- **Pure White** (`#FFFFFF`): nav, cards, dropdowns, overlay surfaces
- **Frosted White 86** (`rgba(255, 255, 255, 0.86)`): active capability card surface
- **Frosted White 80** (`rgba(255, 255, 255, 0.8)`): product content panels
- **Soft Border** (`#E5E8ED` / `rgb(229, 232, 237)`): recurring structural border color
- **Translucent White 32** (`rgba(255, 255, 255, 0.32)`): subtle overlay / edge treatment

### Text Colors

- **Primary Headline** (`#181818` / `rgb(24, 24, 24)`): hero display text
- **Primary Ink** (`#091221` / `rgb(9, 18, 33)`): deep UI ink used widely across product sections
- **Strong Text** (`rgba(0, 0, 0, 0.9)`): short titles and high-contrast body headings
- **Body Blue-Gray** (`#4B5B76` / `rgb(75, 91, 118)`): common supporting copy and utility information
- **Body Blue-Gray Alt** (`#495770` / `rgb(73, 87, 112)`): nearby secondary copy tone
- **Muted Gray-Blue** (`#97A3B7` / `rgb(151, 163, 183)`): low-priority text and pale copy
- **Half-Opacity Ink** (`rgba(0, 0, 0, 0.5)`): eyebrow labels like section tags
- **White Text** (`#FFFFFF`): buttons, chips, dark-blue action surfaces

### Practical Palette Summary

- Use `#0052D9` as the default brand-action color
- Use `#4656FF` only as a gradient companion, not the primary standalone CTA color
- Keep surfaces white or very pale blue
- Reserve violet for tags, glows, and futuristic emphasis rather than general interaction
- Prefer blue-gray body text over warm gray

### Dark Theme Palette

Tencent Cloud's public homepage CSS currently exposes a full light-mode implementation, but I did not find explicit `prefers-color-scheme`, `theme-dark`, or equivalent dark-mode selectors in the homepage stylesheets observed on April 14, 2026. The dark theme palette below is therefore **inferred** from the existing brand blue system, active gradients, overlay treatments, and neutral text hierarchy.

The goal is not "invert the light theme." A Tencent Cloud dark theme should feel like a blue-black command center: infrastructure-grade, precise, luminous at the edges, and never neon-chaotic.

**Dark Background Layers**

- **Cloud Night 0** (`#091221`): deepest blue-black canvas, derived from existing primary ink
- **Cloud Night 1** (`#0F172A`): main page background for dark shell regions
- **Cloud Night 2** (`#13203A`): standard dark content surface
- **Cloud Night 3** (`#1A2A49`): elevated panel / card surface
- **Dark Frost Panel** (`rgba(9, 18, 33, 0.72)`): translucent overlay panel
- **Dark Frost Panel Strong** (`rgba(9, 18, 33, 0.86)`): denser card or drawer surface

**Dark Text Hierarchy**

- **Primary Dark Text** (`rgba(255, 255, 255, 0.92)`): major headings and critical labels
- **Body Dark Text** (`rgba(255, 255, 255, 0.78)`): default readable body copy
- **Secondary Dark Text** (`rgba(199, 212, 235, 0.68)`): supporting descriptions and utility text
- **Tertiary Dark Text** (`rgba(151, 163, 183, 0.72)`): metadata, tags, quieter captions
- **Muted Divider Text** (`rgba(255, 255, 255, 0.45)`): low-priority labels and weak separators

**Dark Brand & Interaction Blues**

- **Dark Brand Blue** (`#0B66FC`): primary dark-mode CTA / active blue, derived from observed hover state
- **Dark Brand Blue Base** (`#0052D9`): base brand anchor, still usable for stronger surfaces
- **Dark Indigo Accent** (`#4958FF`): gradient companion in dark mode
- **Dark Gradient Strong** (`linear-gradient(90deg, #0B66FC, #4958FF)`): primary CTA or active panel edge
- **Dark Gradient Hero** (`linear-gradient(90deg, #0052D9, #606EFF)`): hero or headline glow
- **Dark Tab Gradient** (`linear-gradient(90deg, #235CF0 2.5%, #606EFF)`): active tabs and selected labels
- **Dark Link Blue** (`#3E78FF`): inline links and lower-emphasis interactive text
- **Dark Link Blue Hover** (`#5678F5`): subtle link hover or accent transition

**Dark Structural Colors**

- **Dark Border Soft** (`rgba(255, 255, 255, 0.08)`): default divider and card border
- **Dark Border Mid** (`rgba(151, 163, 183, 0.24)`): more visible section borders
- **Dark Hover Fill** (`rgba(255, 255, 255, 0.06)`): row, chip, or nav hover fill
- **Dark Selected Fill** (`rgba(0, 82, 217, 0.18)`): selected state background derived from observed light hover shadow token
- **Dark Selected Fill Strong** (`rgba(0, 82, 217, 0.32)`): stronger selected panel or chip
- **Branded Overlay** (`rgba(0, 82, 217, 0.74)`): observed from homepage card overlay, useful for image hovers on dark

**Dark Supporting Accent Colors**

- **Dark Violet Trail** (`#CE78FF`)
- **Dark Orbit Blue** (`#3E78FF`)
- **Dark Violet Chip** (`#9275FF`)
- **Dark Chip Gradient** (`linear-gradient(90deg, #5678F5, #9275FF)`)

**Dark Semantic Colors**

- **Success** (`#0ABF5B`)
- **Warning** (`#F0B64B`)
- **Pay / Commerce Orange** (`#FF7200`)
- **Danger** (`#E54545`)

**Dark Theme Guidance**

- Keep the base dark surfaces blue-black, not neutral charcoal; Tencent Cloud should feel infrastructural and networked
- Let `#0B66FC` carry primary interaction on dark backgrounds for better contrast than raw `#0052D9`
- Use indigo and violet only as gradient companions, glow edges, and active highlights
- Favor translucent blue overlays over pure flat blocks when placing UI on imagery
- Keep text crisp and technical; dark mode should still read like enterprise cloud, not gaming UI

## 3. Typography Rules

### Font Family

- **Primary**: `"PingFang SC", "Hiragina Sans GB", "Helvetica Neue", Helvetica, "Microsoft YaHei UI", "Microsoft YaHei", simsun, Arial, sans-serif`
- **Tone**: clean, native, high-clarity Chinese UI sans

### Hierarchy

| Role | Size | Weight | Line Height | Notes |
|------|------|--------|-------------|-------|
| Hero Display | 42px | 500 | 56px | Observed on the main hero title |
| Major Section Title | 32px | 500 | 40px | Observed in TokenHub section titles |
| Card / Entry Title | 16px | 500 | 24px | Observed in the product entry strip |
| Nav Label | 14px | 500 | 62px | Standard top-nav items |
| Active Nav Emphasis | 14px | 600 | 22px-62px | Slight weight increase for emphasis like `大模型` |
| Primary CTA | 16px | 500 | 24px | Hero button text |
| Promotional Chip | 12px | 400 | 18px | Small label badges like `大促` |
| Body Copy | 14px | 400 | 22px-24px | Inferred from repeated site usage |
| Eyebrow / Section Tag | 12px | 400 | 20px | Low-contrast label text |

### Principles

- Use moderate weight changes rather than extreme font-weight contrast
- Let size and spacing carry hierarchy before adding color
- Keep body text compact but readable; Tencent Cloud is dense with product information
- Primary text should feel engineering-grade and efficient, not editorial or luxurious

## 4. Component Stylings

### Top Navigation

- Height: `62px`
- Background: white
- Primary text color: near-black (`rgb(22, 24, 26)` observed on top nav)
- Default nav label: `14px`, weight `500`
- Featured nav item may step up to weight `600`
- Registration button:
  - Background: `#0052D9`
  - Text: white
  - Padding: `0 20px`
  - Size: about `96x62`
  - Radius: `0`

This top bar is not soft or rounded. It is crisp, infrastructural, and intentionally high-confidence.

### Promotional Chips

- Background: `linear-gradient(90deg, #5678F5, #9275FF)`
- Text: white
- Font: `12px`, weight `400`
- Radius: `2px`
- Padding: `0 6px`

These chips provide motion and AI-era energy without overwhelming the brand system.

### Hero CTA

- Background: `linear-gradient(90deg, #0052D9, #4656FF)`
- Text: white
- Font: `16px`, weight `500`
- Padding: `10px 16px`
- Radius: `2px`
- Approximate desktop size: `300x42`

This CTA is notably flatter and more rectangular than modern consumer SaaS buttons. Preserve that enterprise precision.

### Frosted Content Cards

- Fill: `rgba(255, 255, 255, 0.8)` to `rgba(255, 255, 255, 0.86)`
- Radius: `8px`
- Border: very light, often white or soft border gray
- Shadow: minimal to none
- Use over image-led or gradient-led section backgrounds

### Product Entry Strip

- Background: white
- Structure: multi-column horizontal entries
- Internal padding: `0 44px`
- Eyebrow label color: `rgba(0, 0, 0, 0.5)`
- Entry title color: `rgba(0, 0, 0, 0.9)`

### Media / Capability Panel

- Media area can use stronger pale-blue fills like `#AECDFF`
- Content side remains frosted-white
- Keep transitions clean and geometric rather than glassmorphic

## 5. Layout Principles

### Grid & Container

- Full-width desktop marketing canvas
- Major content sections span the full viewport width, often with image backgrounds
- Internal content is aligned to a wide centered grid, visually around `1680px` in active content panels
- Entry strips and hero compositions are designed for large screens first

### Section Rhythm

- White nav
- pale blue hero
- white entry strip
- image-backed capability sections
- frosted content panels on top of atmospheric backgrounds

This alternating rhythm is central to Tencent Cloud's homepage personality.

### Spacing

- Tight UI spacing in the nav and CTA areas
- Spacious content bands in hero and mid-page sections
- Cards usually rely on broad outer spacing rather than deep inner layering

## 6. Depth & Decorative System

### Depth Strategy

Tencent Cloud achieves depth mostly through:

- large photographic / rendered background assets
- pale-tint section fills
- thin gradient overlays
- frosted panels above image-led canvases

It does **not** rely heavily on box shadows, blurred glass panels, or thick borders.

### Decorative Rules

- Use bright electric blue ribbons and orbital arcs to imply scale and motion
- Let violet appear in accents and glows, not as the primary interface base
- Keep decorative elements smooth, glossy, and infrastructure-themed
- Avoid noisy gradients across text blocks; decoration should stay in the field, not the UI chrome

## 7. Do's and Don'ts

### Do

- Anchor the system in `#0052D9`
- Pair primary blue with indigo for hero and CTA gradients
- Use pale blue instead of neutral gray to create cloud-platform atmosphere
- Keep typography clean, compact, and highly legible
- Put frosted white panels over rich visual backdrops
- Use blue-gray body text for a technical, trustworthy tone

### Don't

- Don't over-soften the interface with oversized radii
- Don't replace the Tencent blue core with generic neon-purple AI branding
- Don't use warm beige or warm gray neutrals; the system is cool-toned
- Don't make cards heavy or shadowy
- Don't turn the visual language into generic fintech dark mode

## 8. Responsive Behavior

These behaviors are inferred from the desktop homepage and should be treated as implementation guidance rather than exact official breakpoints.

| Name | Width | Behavior |
|------|-------|----------|
| Mobile | `<768px` | Hero simplifies, large visuals compress, dense product sections stack vertically |
| Tablet | `768px-1199px` | Entry strip becomes fewer columns, frosted panels reduce width, background art crops more aggressively |
| Desktop | `>=1200px` | Full atmospheric hero, wide section canvases, broad product-panel layouts |

### Responsive Priorities

- Preserve the blue-to-indigo action hierarchy
- Keep hero backgrounds atmospheric even when imagery must crop
- Let cards become simpler before they become denser
- Maintain high text contrast on pale blue surfaces

## 9. Agent Prompt Guide

### Quick Color Reference

- Brand blue: `#0052D9`
- Indigo accent: `#4656FF`
- Hero background: `#ECF2FF`
- Chip gradient: `#5678F5 -> #9275FF`
- Headline text: `#181818`
- Deep UI ink: `#091221`
- Body blue-gray: `#4B5B76`
- Soft border: `#E5E8ED`
- Frosted panel: `rgba(255,255,255,0.8)` to `rgba(255,255,255,0.86)`

### Dark Theme Quick Reference

- Dark canvas: `#091221`
- Dark shell: `#0F172A`
- Dark surface: `#13203A`
- Elevated dark panel: `#1A2A49`
- Primary dark text: `rgba(255,255,255,0.92)`
- Body dark text: `rgba(255,255,255,0.78)`
- Secondary dark text: `rgba(199,212,235,0.68)`
- Dark brand blue: `#0B66FC`
- Dark gradient: `#0B66FC -> #4958FF`
- Selected dark fill: `rgba(0,82,217,0.18)`
- Dark border: `rgba(255,255,255,0.08)`
- Branded overlay: `rgba(0,82,217,0.74)`

### Example Prompts

- "Create a Tencent Cloud-style hero with a pale blue sky background, glossy electric-blue ribbons, a 42px Chinese headline in near-black, and a flat rectangular CTA using a left-to-right gradient from `#0052D9` to `#4656FF`."
- "Design a Tencent Cloud enterprise product card: frosted white background at 80-86% opacity, 8px radius, minimal shadow, strong title in rgba(0,0,0,0.9), supporting copy in `#4B5B76`, placed over an atmospheric AI-themed backdrop."
- "Build a Tencent Cloud-style top navigation on white: crisp black labels, a solid `#0052D9` registration button with white text, and overall spacing that feels structured and infrastructure-grade rather than startup-playful."
- "Create a Tencent Cloud dark-mode console or landing section with blue-black surfaces `#091221`, `#0F172A`, and `#13203A`, bright technical text in `rgba(255,255,255,0.92)`, and a primary CTA gradient from `#0B66FC` to `#4958FF`. Use subtle violet-blue glow edges and translucent branded overlays instead of heavy shadows."

### Iteration Guide

1. Start with the Tencent blue core, then layer indigo and violet selectively.
2. Keep surfaces cool, bright, and trustworthy.
3. Use image-led or atmospheric backgrounds before adding more UI chrome.
4. If the page feels too generic, increase the scale of the blue luminous backdrop.
5. If it feels too flashy, remove decorative color before reducing layout openness.

# Design System Inspiration of WeCom

This document is a reverse-engineered DESIGN.md for WeCom (企业微信), based on the public homepage at `https://work.weixin.qq.com/` and the local macOS app bundle `企业微信.app` version `4.1.32`, observed on April 14, 2026. Values labeled as inferred are best-effort approximations for agent use, not official Tencent design tokens.

## 1. Visual Theme & Atmosphere

WeCom's public design language is enterprise software polished into something unusually airy and optimistic. Instead of the dense dashboards or dark chrome common in B2B tools, the homepage opens on a pale blue-white atmospheric field with soft cloud-like diffusion, translucent masks, and restrained iridescent pink highlights. The impression is "trusted infrastructure, but friendly enough to invite adoption."

The system is strongly blue-led, but not in a cold fintech way. The blues range from operational UI blue (`#0082EF` / `#267EF0`) to brighter cyan hero accents (`#44D2FF`). White is used aggressively as breathing room, while body copy falls back to dark ink with 60% opacity rather than hard black. Decorative depth comes from layered images, gradients, and soft glow fields, not from heavy shadows.

An important desktop characteristic: the hero headline and the main hero CTA are rendered as image-backed assets rather than purely live CSS text. This gives the landing page a brand-film quality. When recreating the style for product pages, preserve the visual feeling rather than literally depending on raster text.

**Key Characteristics**

- Airy blue-white hero canvas with soft atmospheric glow instead of flat white or dark fill
- Strong enterprise trust blue family: `#0082EF`, `#1771E6`, `#267EF0`
- White overlay navigation with inverse CTA treatment
- Hero typography and CTA presented as branded image assets on desktop
- Section content on clean white backgrounds with generous spacing
- Minimal shadow usage; borders and background illustration carry most of the structure
- Light iridescent pink and lavender accents used decoratively, never as the main interaction color
- Chinese-first sans-serif stack built around system UI and `PingFang SC`

## 2. Color Palette & Roles

### Primary Interaction Blues

- **WeCom Blue** (`#267EF0` / `rgb(38, 126, 240)`): Primary CTA family, inverse navigation CTA text, strong action moments
- **Action Blue** (`#0082EF` / `rgb(0, 130, 239)`): Active tabs, selected feature labels, app-side promotional CTA color
- **Link Blue** (`#1771E6`): Link treatment seen in the local app's editor resources
- **Hero Cyan** (`#44D2FF` / `rgb(68, 210, 255)`): Hero title highlight color embedded in the desktop hero art

### Atmospheric Backgrounds

- **Pure White** (`#FFFFFF`): Main content surfaces, dropdowns, cards, inverse CTA fills
- **Mist Blue** (`#DBE9FF`): Soft sky-tint used in navigation glow gradients
- **Glow Blue 500a** (`rgba(128, 176, 255, 0.5)`): Mid-strength navigation and hero glow
- **Glow Blue 400a** (`rgba(64, 137, 255, 0.4)`): Sharper directional beam within the top gradient
- **Lavender Wash** (`rgba(246, 243, 255, 0.3)`): Subtle section-end gradient in AI/feature areas
- **Decorative Pink Mist** (inferred from hero art): soft pastel pink used only in background diffusion

### Text & Neutral Roles

- **Primary Ink** (`#000000` / `rgb(0, 0, 0)`): Section titles and strong labels
- **Muted Ink** (`rgba(13, 19, 26, 0.6)`): Descriptions, supporting copy, tertiary links
- **Muted Ink Alt** (`rgba(11, 18, 26, 0.6)`): Detail links and secondary action text
- **White Text** (`#FFFFFF`): Top navigation, outline button text, branded CTA text

### Borders & Structure

- **Soft Border** (`rgba(6, 15, 26, 0.07)`): Light card outlines, especially in the private deployment section
- **White Border** (`#FFFFFF`): Outline treatment for the top-right login button and inverse header CTA framing

### Observed Gradient Formula

- **Top Navigation Glow**: `linear-gradient(90deg, rgba(219, 233, 255, 0) 54.88%, rgba(128, 176, 255, 0.5) 65%, rgba(64, 137, 255, 0.4) 74.51%, rgba(128, 176, 255, 0.5) 85%, rgba(64, 137, 255, 0) 95.29%)`

### Dark Theme Palette

The local macOS app ships a full dark token set. Compared with the bright public marketing homepage, WeCom's night theme is much more product-like: neutral charcoal surfaces, soft elevated grays, cool white text, and a brighter action blue tuned for contrast on dark backgrounds.

**Dark Background Layers**

- **Dark Canvas 0** (`#101011`): deepest desktop background
- **Dark Canvas 1** (`#181819`): standard desktop panel background
- **Dark Canvas 2** (`#1C1C1D`): common content surface, editor background
- **Dark Canvas 3** (`#282829`): raised cards / hover-capable surface
- **Dark Tab View** (`#070708`): deepest tabbed or compartmentalized region
- **Dark Search Fill** (`rgba(245, 249, 255, 0.09)`): subtle search bar and low-contrast input fill

**Dark Text Hierarchy**

- **Primary Dark Text** (`#EBEBEB`): strongest readable foreground on dark surfaces
- **High Emphasis** (`rgba(232, 233, 235, 0.92)`): close to solid white, headings and important labels
- **Body Text** (`rgba(220, 222, 224, 0.84)`): standard paragraph or list text
- **Secondary Text** (`rgba(196, 199, 204, 0.68)`): less prominent supporting copy
- **Tertiary Text** (`rgba(150, 156, 163, 0.36)`): placeholders, separators, disabled context

**Dark Brand & Selection Blues**

- **Dark Accent Blue** (`#338CFF`): primary action color in dark mode
- **Dark Accent Blue Hover** (`#4D9CFF`): hover or lifted emphasis
- **Dark Accent Blue Pressed** (`#2E7FE9`): darker pressed/contained state
- **Selected Fill Normal** (`rgba(51, 140, 255, 0.15)`): selected row or chip background
- **Selected Fill Hover** (`rgba(51, 140, 255, 0.2)`): selected hover state
- **Selected Fill Pressed** (`rgba(51, 140, 255, 0.25)`): selected pressed state
- **Bubble Link Blue** (`#80B7FF`): links inside darker bubbles or message surfaces
- **Read Status Blue** (`rgba(82, 135, 204, 0.8)`): subdued informational blue on dark UI

**Dark Utility Surfaces**

- **Button Gray Fill** (`rgba(235, 243, 255, 0.16)`): low-emphasis button fill on dark backgrounds
- **Action Menu Fill** (`#3F4142`): context menu / action sheet surface
- **Flyout Black** (`#343435`): floating surface tone for popovers and flyouts
- **Bubble Gray** (`#2A2A2B`): neutral dark bubble surface
- **Bubble White Alt** (`#222324`): lighter dark bubble surface
- **Bubble Blue** (`#093159`): emphasis bubble / branded message bubble
- **Bubble Blue Border** (`#295794`): blue bubble outline
- **Pinned Tip** (`#1A1B1C`): subtle pinned or notice strip background

**Dark Semantic / Status Colors**

- **Success Jade** (`#29CC4F`)
- **Warning Amber** (`#FFC21A`)
- **Attention Orange** (`#FF9633`)
- **Danger Red** (`#FF594D`)
- **Gold Accent** (`#E3C391`): warm premium highlight used sparingly

**Dark Theme Guidance**

- Keep the dark mode neutral-first; the background stack should stay charcoal, not navy
- Use `#338CFF` for primary actions instead of reusing the lighter homepage blue unchanged
- Let text hierarchy come from opacity and luminance, not many unrelated colors
- Prefer translucent fills for selected states and quiet buttons over solid colored blocks everywhere
- Use warm semantic colors only for status and alerts; the core identity should remain blue + gray

## 3. Typography Rules

### Font Family

- **Primary**: `system-ui, Helvetica, "lucida Grande", "PingFang SC", SCHeiti, "Microsoft YaHei"`
- **Tone**: neutral, modern, OS-native sans with strong Chinese readability
- **Brand Quirk**: the most expressive desktop hero typography is image-based, not live text

### Hierarchy

| Role | Font | Size | Weight | Line Height | Notes |
|------|------|------|--------|-------------|-------|
| Hero Display (recreated) | System Chinese sans | 56px-72px | 700-800 | 1.0-1.05 | Inferred from the desktop hero art; use blue-to-violet gradient fill |
| Hero Subline | Primary stack | 24px-28px | 400-500 | 1.25 | Inferred recreation target; observed live DOM is image-assisted and underreports size |
| Section Title | Primary stack | 24px | 500 | 32px | Observed on major homepage sections |
| Card Title | Primary stack | 18px | 500 | 25px | Observed on private deployment cards |
| Nav / Header CTA | Primary stack | 16px | 500 | 32px | Observed on top-right login/download buttons |
| Dropdown Item | Primary stack | 15px | 400 | 40px | Observed in expanded "学习与帮助" submenu |
| Feature Tabs | Primary stack | 16px | 400 | 20px-24px | Active item changes color to blue rather than increasing weight dramatically |
| Body | Primary stack | 14px | 400 | 24px | Main descriptive copy |
| Micro / Meta | Primary stack | 12px | 400 | 18px | Update notes, tertiary information |

### Principles

- Keep typography calm and product-grade; this is not an editorial or futuristic display system
- Use weight `500` for section titles and important UI labels; most body copy stays regular
- Prefer opacity shifts for hierarchy in supporting text instead of jumping between many font weights
- For Chinese interfaces, preserve clean, OS-native readability over bespoke type tricks
- When translating the hero art into live UI, use gradient text sparingly and only for the top-level marketing headline

## 4. Component Stylings

### Navigation

**Transparent Hero Nav**

- Background: visually transparent, with the blue glow carried by a separate top gradient layer
- Text: `#FFFFFF`
- Links: simple horizontal labels, no strong pills or underline-heavy treatment
- Rhythm: calm, evenly spaced, enterprise navigation with many top-level categories

**Outlined Utility Button**

- Example: `"企业登录"`
- Text: `#FFFFFF`
- Background: transparent
- Border: `1px solid #FFFFFF`
- Radius: `4px`
- Padding: `0 14px`
- Font: `16px`, weight `500`, line-height `32px`

**Inverse Utility Button**

- Example: `"下载"`
- Text: `#267EF0`
- Background: `#FFFFFF`
- Border: `1px solid #FFFFFF`
- Radius: `4px`
- Size: roughly `100x34`

**Dropdown Menu**

- Background: `#FFFFFF`
- Text: `#000000`
- Item font: `15px`
- Row height: `40px`
- Padding: `0 22px`
- Tone: plain and businesslike, not heavily stylized

### Hero

- Stage height: about `575px`
- Background: pale blue atmospheric field with soft masks and floating illustration/video-poster layers
- Title: large branded raster treatment with cyan-to-purple emphasis
- Subtitle: restrained supporting line beneath the hero title
- Primary CTA: branded asset-backed blue button, approximately `176x48`, white text
- Composition: asymmetric and cinematic; the text block sits inside a centered content frame while decorative imagery floats toward the edges

### Section Headers

- Font: primary stack
- Size: `24px`
- Weight: `500`
- Color: `#000000`
- Spacing: plenty of air above and below; section breaks feel roomy rather than compressed

### Tabs / Feature Switchers

- Inactive text: black
- Active text: `#0082EF`
- Weight change: minimal; color carries most of the state
- Container: visually light, often without thick dividers or filled pills

### Cards & Feature Containers

**Private Deployment Card**

- Background: `#FFFFFF`
- Border: `1px solid rgba(6, 15, 26, 0.07)`
- Radius: `16px`
- Shadow: none or visually negligible
- Title: `18px`, weight `500`, black
- Description: `14px`, `24px` line height, muted ink

**Feature Illustration Blocks**

- Often image-led instead of pure CSS card systems
- Large branded PNG/SVG visuals anchor the content
- Text blocks stay simple so the illustration carries the personality

### Links

- Tertiary detail links often use muted ink (`rgba(11, 18, 26, 0.6)`) instead of bright blue
- Reserve saturated blue for active states, important CTAs, and selected navigation/tabs

## 5. Layout Principles

### Grid & Container

- **Desktop content frame**: approximately `1024px` wide
- **Canvas strategy**: full-bleed hero, centered content modules below
- **Intro rhythm**: hero -> four-column value strip -> stacked feature sections -> industry / platform / trust blocks

### Spacing System

- **Observed working values**: `4px`, `8px`, `14px`, `16px`, `24px`, `32px`, `40px`, `48px`
- **Inferred base unit**: `8px`
- **Philosophy**: generous section spacing, practical internal spacing

### Whitespace Philosophy

- Use white space to signal trust and clarity, not luxury minimalism
- Keep dense feature sets readable by pairing them with broad margins and atmospheric headers
- Avoid cluttering content blocks with unnecessary container chrome

### Composition Rules

- Hero should feel expansive, with brand atmosphere extending beyond the content frame
- Below the fold, return to straightforward centered information architecture
- Alternate between illustration-led areas and clean text-led sections to keep long enterprise pages from becoming monotonous

## 6. Depth & Decorative System

### Elevation

| Level | Treatment | Use |
|-------|-----------|-----|
| Flat | No shadow | Most sections, nav, content surfaces |
| Border Lift | `1px solid rgba(6, 15, 26, 0.07)` | Cards, trust modules, deployment content |
| Atmospheric Depth | Background images, glow masks, subtle gradients | Hero and major marketing bands |

### Decorative Rules

- Build depth with layered background art, soft blue beams, and translucent masks
- Allow gentle cyan/pink iridescence only in decorative regions
- Keep actual components mostly flat and clean
- Avoid dark dramatic shadows; they clash with WeCom's optimistic enterprise tone

## 7. Do's and Don'ts

### Do

- Use blue as the unquestioned primary action color
- Keep the main canvas bright, open, and cloud-like
- Mix trustworthy enterprise layout with soft atmospheric decoration
- Use `16px` to `24px` UI typography generously for clarity
- Favor borders, opacity, and illustration over shadow-heavy styling
- Let section titles be calm and authoritative instead of oversized and theatrical

### Don't

- Don't turn the system into generic fintech dark mode
- Don't replace the airy hero with flat white plus a random stock illustration
- Don't use purple as the main interactive brand color; purple/pink should stay decorative
- Don't add heavy box-shadows to cards or buttons
- Don't over-round controls into pill shapes unless a specific hero treatment calls for it
- Don't make every secondary link bright blue; muted tertiary links are part of the tone

## 8. Responsive Behavior

These rules are inferred from the desktop implementation and common WeCom layout patterns rather than fully measured official breakpoints.

### Likely Breakpoints

| Name | Width | Key Changes |
|------|-------|-------------|
| Mobile | `<768px` | Hero art simplifies, feature grids stack, nav condenses to menu |
| Tablet | `768px-1199px` | Four-up summaries reduce to two columns, content frame narrows |
| Desktop | `>=1200px` | Full atmospheric hero, centered `~1024px` content frame |

### Responsive Priorities

- Preserve the atmospheric hero feeling even if decorative layers must be simplified
- Convert image-based marketing title treatments into live gradient text when necessary
- Collapse wide enterprise nav cleanly rather than squeezing labels too tightly
- Maintain the blue-led CTA hierarchy at every size

## 9. Agent Prompt Guide

### Quick Color Reference

- Primary CTA: `#267EF0`
- Active tab / selected label: `#0082EF`
- Link accent: `#1771E6`
- Hero cyan highlight: `#44D2FF`
- Surface: `#FFFFFF`
- Body text: `rgba(13, 19, 26, 0.6)`
- Soft card border: `rgba(6, 15, 26, 0.07)`
- Atmospheric wash: `rgba(246, 243, 255, 0.3)`

### Dark Theme Quick Reference

- Dark canvas: `#101011`
- Dark panel: `#181819`
- Dark content surface: `#1C1C1D`
- Raised dark surface: `#282829`
- Primary dark text: `#EBEBEB`
- Body dark text: `rgba(220, 222, 224, 0.84)`
- Secondary dark text: `rgba(196, 199, 204, 0.68)`
- Dark accent blue: `#338CFF`
- Selected dark fill: `rgba(51, 140, 255, 0.15)`
- Quiet dark button fill: `rgba(235, 243, 255, 0.16)`
- Search/input dark fill: `rgba(245, 249, 255, 0.09)`
- Success / warning / danger: `#29CC4F`, `#FFC21A`, `#FF594D`

### Example Component Prompts

- "Create a WeCom-style hero on a pale blue atmospheric background with soft cyan and pink diffusion. Use a large Chinese marketing headline with blue-to-violet gradient fill, a restrained subline beneath it, and a strong blue CTA around 176x48 with white text. Keep the surface bright and cloud-like rather than dark or glassy."
- "Design a WeCom enterprise feature card: white background, 1px solid rgba(6, 15, 26, 0.07), 16px radius, no visible shadow. Title at 18px weight 500 in black. Description at 14px with 24px line-height in rgba(13, 19, 26, 0.6)."
- "Build a top utility nav in the WeCom style: transparent over a blue glow gradient, white links, one outlined white button for sign-in, one white-filled inverse button with #267EF0 text for download."
- "Create a WeCom dark-mode settings or messaging panel using layered charcoals `#101011`, `#181819`, and `#1C1C1D`, with primary text `#EBEBEB`, secondary text `rgba(196, 199, 204, 0.68)`, and a primary action in `#338CFF`. Use translucent blue selection fills instead of heavy outlined states."

### Iteration Guide

1. Start from a bright, trusted enterprise canvas, not from a generic SaaS template.
2. Use blue for all meaningful interaction states; treat pink/lavender as atmospheric only.
3. Keep components simple enough that the background illustration system can carry the brand.
4. If a section starts looking too playful, reduce color variety before reducing whitespace.
5. If it starts looking too flat, add layered background art before adding heavy shadows.

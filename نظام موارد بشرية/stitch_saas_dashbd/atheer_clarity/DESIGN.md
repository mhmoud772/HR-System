# Design System Document: The Curated Workspace

## 1. Overview & Creative North Star
This design system is built to transform the often-cluttered landscape of HR management into a high-end, editorial experience. We are moving away from the "data-heavy dashboard" trope and toward a **"Curated Workspace"** philosophy. 

The Creative North Star is **The Digital Curator**. This means the UI does not just "display" data; it presents it with intentionality, authority, and calm. We achieve this by breaking the rigid, boxy structures of enterprise software in favor of asymmetric layouts, sophisticated tonal layering, and an obsession with white space. For an HR system, this translates to an environment that inspires trust, reduces cognitive load, and treats employee data with the dignity of a premium publication.

---

## 2. Colors & Tonal Architecture
The palette is rooted in a deep, authoritative purple and supported by a crystalline light blue. However, the secret to the "high-end" feel lies in how we treat the surfaces between the data.

### The "No-Line" Rule
To achieve a signature look, **1px solid borders are strictly prohibited for sectioning.** Boundaries must be defined solely through background color shifts. For example, a sidebar should be `surface-container-low` sitting against a `surface` main content area. This creates a soft, organic transition that feels modern and expensive.

### Surface Hierarchy & Nesting
Treat the UI as a series of physical layers—stacked sheets of fine paper.
*   **Base:** `surface` (#f8f9ff)
*   **Sectioning:** `surface-container-low` (#eef4ff)
*   **Interactive Cards:** `surface-container-lowest` (#ffffff)
*   **Floating Menus:** `surface-container-highest` (#dce3f0)

### The "Glass & Gradient" Rule
To prevent the UI from feeling flat, use **Glassmorphism** for floating elements (like toast notifications or profile dropdowns). Use a semi-transparent `surface-container-lowest` with a `backdrop-blur` of 12px. 
*   **Signature Texture:** For primary Call-to-Actions (CTAs) or Hero headers, use a subtle linear gradient transitioning from `primary` (#630ed4) to `primary_container` (#7c3aed) at a 135-degree angle. This adds "visual soul" that flat hex codes cannot achieve.

---

## 3. Typography: Editorial Authority
We utilize **Plus Jakarta Sans** (and **Tajawal** for RTL/Arabic) to bridge the gap between technical precision and human warmth.

*   **Display (lg/md):** Reserved for high-level HR metrics (e.g., Total Headcount). These should be tracked tight (-0.02em) to feel like a premium magazine header.
*   **Headlines (lg/md):** Used for page titles. These drive the brand’s "organized" feel.
*   **Body (lg/md):** The workhorse. Ensure generous line-height (1.6) to maintain clarity in long-form policy documents or employee bios.
*   **Labels (md/sm):** Used for metadata and overlines. Always in uppercase with a slight letter-spacing (0.05em) when used as overlines to denote hierarchy.

**RTL Integration:** Typography scales must remain identical in weight and size across Arabic and English to ensure the "editorial" balance is preserved when the interface flips.

---

## 4. Elevation & Depth: Tonal Layering
In this design system, shadows are a last resort, not a default.

*   **The Layering Principle:** Achieve depth by "stacking." Place a `surface-container-lowest` card on a `surface-container-low` section. The contrast in brightness provides all the separation the eye needs.
*   **Ambient Shadows:** When an element *must* float (e.g., a modal), use an **Extra-Diffused Ambient Shadow**. 
    *   *Formula:* `0px 12px 32px rgba(21, 28, 37, 0.06)`. 
    *   The shadow is tinted with the `on-surface` color (#151c25) at a very low opacity to mimic natural light.
*   **The "Ghost Border" Fallback:** For high-density data tables where separation is critical, use a "Ghost Border": the `outline-variant` (#ccc3d8) at **15% opacity**. Never use 100% opaque lines.

---

## 5. Components

### Buttons
*   **Primary:** Gradient (Primary to Primary Container), `xl` (0.75rem) roundedness. No border.
*   **Secondary:** `surface-container-high` background with `primary` text. This feels integrated, not "pasted on."
*   **Tertiary:** Text-only with a subtle `surface-variant` hover state.

### Input Fields
*   **Visual Style:** Use `surface-container-lowest` with a "Ghost Border." On focus, transition the border to `secondary` (#0060ac) and add a subtle glow using the secondary color at 10% opacity.
*   **Labels:** Always floating or top-aligned; never placeholder-only for accessibility.

### Cards & Lists
*   **Forbid Dividers:** Do not use lines to separate list items. Use vertical white space (16px–24px) or a subtle background toggle between `surface` and `surface-container-low`.
*   **HR Context - The "Employee Leaf":** A custom card component for employee profiles using `xl` corner radius, a `surface-container-lowest` background, and an asymmetrical avatar placement to break the grid.

### Specialized HR Components
*   **The Progress Ribbon:** For onboarding flows, use a thick (8px) bar using `secondary_fixed` with a `primary` fill, rather than a thin traditional line.
*   **Status Badges (Chips):** Use `tertiary_container` for neutral statuses and `error_container` for urgent alerts. Keep text in the corresponding `on-container` color for high legibility.

---

## 6. Do's and Don'ts

### Do:
*   **Do** embrace asymmetry. Align large headers to the left (or right in RTL) while keeping action buttons slightly offset to create a dynamic flow.
*   **Do** use "Breathing Room." If you think there is enough margin, add 8px more. Premium UI is defined by what you *don't* fill.
*   **Do** ensure all interactive states (hover, focus, active) use tonal shifts (e.g., `surface-dim`) rather than just changing opacity.

### Don't:
*   **Don't** use pure black (#000000) for text. Use `on-surface` (#151c25) to maintain a sophisticated, soft-contrast look.
*   **Don't** use standard 1px borders to create "boxes" for content. Let the background tones do the work.
*   **Don't** crowd the navigation. HR systems are complex; use "progressive disclosure" (showing only what is needed) to keep the UI clean.
*   **Don't** use high-saturation reds for errors. Use the defined `error` (#ba1a1a) and `error_container` tokens to ensure the "Trust-Inspiring" aesthetic isn't broken by jarring colors.
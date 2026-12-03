# Human-quality UI and anti-template design
Start with product, audience, task and emotion; define one clear visual direction and two or three reference principles (not cloning). Existing brand wins; no universal forbidden colour. Define design tokens in one place: semantic background/surface/text/muted/border/accent/danger/success/focus; light/dark equivalents; type scale, line heights, spacing rhythm, radius, elevation, grid, motion and breakpoints. Page overrides should be deliberate and documented. Use real supplied assets without alteration unless asked and verify license. Establish primary action and hierarchy before decoration.

## Nine design passes
1. Space: establish density by product, align edges, deliberate groups, consistent rhythm; remove unnecessary wrappers and empty padding.
2. Colour: restrained accent, semantic state colour, contrast at actual backgrounds; avoid arbitrary gradients/glows, preserve brand, test themes.
3. Icons: one coherent icon family, optical sizing, labels for ambiguous actions, no random emoji-as-icon in serious product; use SVG from licensed sets.
4. Copy: clear user verbs and outcomes, concise labels, useful empty/error guidance, no generic AI hype, fake numbers, developer jargon or invented testimonials.
5. Type: intentional hierarchy, readable lengths, responsive sizing, real font license and fallbacks; avoid five unrelated typefaces and overuse of uppercase.
6. Layout: task-based structure, asymmetric editorial layouts where useful, real data for tables, no compulsory three-card/bento template, stable responsive grids.
7. Details: coherent radius/borders/shadows, visible focus, interactive hit areas, selected/disabled/invalid states and alignment; distinguish clickable from decorative.
8. Visuals: meaningful imagery/data, correct aspect ratio and crop, no irrelevant stock or placeholder; provide loading and failure fallback.
9. Motion: connect states, explain spatial change and feedback; avoid showy loops on utilitarian surfaces. Respect reduced-motion and pause controls; no animation blocks action.

## Component selection
Existing component library first; standard HTML for simple controls; use accessible maintained components for complex interactions (dialog/menu/combobox/table). Assess shadcn/ui, Radix, Headless UI, React Bits, Animata or platform-native only if stack and license fit. Copy no external asset/code without checking license and provenance. Prefer local implementation of simple behaviour over heavy animation dependencies. Never install other skills as a requirement.

## Interaction spec
For each control document default, hover, focus-visible, active, disabled, pending, success, invalid, empty and error as applicable. Form labels, hints and validation are programmatically associated. Keyboard and touch equally functional. Use native controls where possible; keep focus restoration after modal and do not trap users. Show meaningful progress, avoid layout jump. Optimistic update only with rollback and conflict handling. Reduce re-render and layout thrash; no motion-only feedback.

## Design review
Score each criterion 0 absent, 1 mixed, 2 proven: product fit, hierarchy, typography, spacing, colour, accessibility, responsive behaviour, state completeness, motion, copy/assets. A score is a review aid, not objective quality or launch proof. Any broken core journey or accessibility blocker fails regardless of aesthetic score. Use visual evidence and concrete changes, not subjective 'premium' claims.

## Pick a layout from the actual work

| Product surface | Primary material | Example decision | Reject the treatment when |
|---|---|---|---|
| Operations queue | Many similarly shaped records with exceptions | Align comparable values in rows; group filters above the list and keep row actions predictable. | Cards hide the column a user needs to scan across records. |
| Booking or checkout | One decision at a time with a real commitment | Put price, availability and next action together. Keep the entered form state after a recoverable error. | A promotional hero pushes the next required field out of view. |
| Portfolio, magazine or studio | Distinct work with context and a human point of view | Use one owned image at a legible crop. Align caption and credit to its edge. Vary scale only as the story changes. | Decorative images displace the work or invented claims fill an empty column. |
| Analytics | A decision based on units, time range and change | Choose table for precise lookup, line for trend, bars for comparison. Show units, range, gaps and accessible data. | A dashboard widget implies precision unsupported by the data. |

**Design redline.** At actual size mark the first element you notice, the next action and the first place you hesitate. Replace one generic decision with a product-specific one. For example, replace a hero promising efficiency with the next appointment and a reschedule control in an existing client portal. In a dense queue, move repeated status text into a labelled column before adding more color. Preserve familiar navigation, real content and existing user flows.

Set token values from actual content. Use tabular figures where numeric widths must align, logical margins for RTL, and a tested fallback font for mixed scripts. Expand translations, use two-line names, zero records, missing avatars and long values. Test system theme changes and forced colors. Pair hover with focus and touch equivalents. For illustration choose appropriate owned/licensed art and leave room for important copy at every crop.

# Colour, motion and composition in a creative portfolio

[Interactive portfolio](https://www.iamnamang.in/) · [Work](https://www.iamnamang.in/works) · [About](https://www.iamnamang.in/about) · [Store](https://www.iamnamang.in/store) · [Contact](https://www.iamnamang.in/contact)

## Read the composition

The home page gives the three-line headline most of the first screen. A faint grid runs behind large condensed type. Solid offset shadows, framed tool symbols and small rotated labels give it a poster-like surface. The navigation stays level while the surrounding marks tilt. A fixed hierarchy lets the composition remain legible even when several accents are visible.

| Surface | Observed on the homepage | Decision to carry into a different product |
|---|---|---|
| Canvas and type | Warm paper `#FBFAEE` and dark ink `#1B1C15`. Anton for display, Hanken Grotesk for reading and Space Mono for labels. | Assign roles before picking fonts. Preview the longest real title at the narrowest supported width. |
| Emphasis and interaction | Blue `#0047FF`, lime `#CCFF00`, and burnt orange `#D43F00` break up the title. The main lime button has dark type and a hard shadow. | Give a single action visual priority. Bright tints can fill a large surface while dark ink carries smaller text. Check contrast per pairing. |
| Section transitions | Public work sits on a pale `#F5F4E8` section. Testimonials reverse to dark ink with light text. | A hard change of surface can signal a new content type without requiring a gradient or fade. |
| Timing | The hero CTA declares a 150 ms transition. Heading wrappers declare 300 ms. The stylesheet defines a 20 s linear repeating ribbon. | Use short feedback on controls and reserve continuous motion for secondary material. These values describe this site, not default tokens. |
| Scroll | In the desktop scroll sequence a framed window recedes while a process heading and staggered cards enter. Spatial overlap connects the scenes. | Link motion to an understandable change. Use normal document flow for the meaningful content, static order for reduced motion, and keep focusable items visible. |

The work page gives projects the dominant surface. The about page switches to narrative and a toolkit. Contact leads with direct channels, while the store uses a product demonstration and setup sequence. Carry the family resemblance through type and edges, and let each page's job determine its layout.

## Three original applications

- **Film editor's case study.** Use one owned still, a quiet caption column and a short before/after control. Translate time on the timeline to an explicit scrubber. Offer keyboard steps and labelled start/end frames. When motion is reduced, present two captioned stills.
- **Creative studio booking.** Keep a warm neutral canvas and a strongly outlined primary action. Put service, date and availability before decorative art. A selected service can change an accent strip immediately. Preserve focus and text contrast across the color change.
- **Internal operations console.** Carry over clear section boundaries and crisp labels. Keep the table still during frequent updates. Place a changed timestamp and a small status indicator beside the affected row. Reserve prominent color for the user's next decision.

## Motion specification for a new interface

For each effect write trigger, affected property, start/end state, interruption behaviour, duration/easing, keyboard equivalent and reduced-motion state. For example, a disclosure button may reveal a panel with 160 ms opacity/translation; repeated clicks should converge on the last requested state. Under reduced motion make the final panel immediately available. Style keyboard focus as an immediate outline. Mark decorative copies of ribbon text as hidden from assistive technology; keep a single readable instance. Supply pause/stop for persistent moving content where required.

Verify first paint with fonts and media unavailable, navigation by keyboard, zoom and touch, scroll back up and a backgrounded tab returning. Test motion preferences in the target app. The observations above cover a desktop home render, scroll and stylesheet, plus the public content of the linked routes. Mobile animation timing and device frame rates require separate measurement.

---
type: wiki
updated: 2026-10-23
sources: 39
---
# SDL-03 — Motion, transitions, 3D and sound: the implementation toolkit

Scope: the libraries and browser features Synthex agents use to build motion, page transitions, 3D, "pull-apart" product views and UI sound on Next.js 16 + React 19 + Tailwind v4 sites. Versions, licences and dates below were read on 23/10/2026 from the npm registry, MDN browser-compat-data (BCD 8.1.7, generated 22/10/2026) and vendor docs. Anything not confirmed from a primary source is marked UNVERIFIED.

## 1. Summary

- **Native CSS now covers most motion.** `@starting-style` and `transition-behavior: allow-discrete` are Baseline 2024. Same-document View Transitions run in Chrome 111+, Safari 18+ and Firefox 144+. Anchor positioning (`position-anchor`) is complete in Chrome 151, Firefox 151 and Safari 27, all current stable releases. Chrome 144–150 and Firefox 147–150 had partial support with a different initial value.
- **Scroll-driven animation is one Firefox release short.** BCD lists `animation-timeline` (`scroll()`/`view()`) in Chrome/Edge 115+ and Safari 26+. Firefox support is listed at 159, which is in **beta and due 27/10/2026**; the current stable is 158. Until 159 reaches users, wrap it in `@supports (animation-timeline: scroll())` and keep a static or JS fallback.
- **React's `<ViewTransition>` is the default for page transitions in Next.js.** The Next.js guide (updated 15/10/2026) says view transitions work in the App Router with no configuration, and that React 19.3 includes `<ViewTransition>` and `addTransitionType`. npm `react@latest` is 19.3.1. Older Next.js docs (next@16.2.7) still required `experimental.viewTransition`. Cross-document `@view-transition` (multi-page sites) has **no Firefox support** in BCD.
- **GSAP is free, including every former Club plugin.** Version 3.15.0 is out. The package licence field reads "Standard 'no charge' license". The full licence text could not be read on 23/10/2026: the gsap.com licence pages rendered only a "forums offline" notice. Any clause restricting use is therefore UNVERIFIED. Check the licence before using GSAP in a product that is itself an animation builder.
- **Motion (formerly Framer Motion) moves fast.** v14.0.0 shipped on 02/10/2026 and v14.6.0 on 20/10/2026, under the MIT licence. Its tree-shaken costs are documented: full `motion` component 43 kB, `m` + `LazyMotion` just over 5 kB, `useAnimate` mini 3.3 kB.
- **Staleness flags.** Theatre.js 0.7.2 was last published 19/05/2024, Howler 2.2.4 on 19/09/2023, Barba 2.10.3 on 12/08/2024 and split-type 0.3.4 on 22/10/2023. Prefer the maintained alternatives listed in the cards.
- **Paid authoring tools.** Rive runtimes are MIT, but new exports have needed a paid plan (Cadet, US$9/month) since 20/10/2025, with no runtime fees. Spline's Free plan watermarks web exports, and code export starts at Pro. Unicorn Studio's free plan is personal and non-commercial only.

## 2. Decision table: effect → tool → why

Rule: **use native CSS first.** Reach for JS only when the effect needs sequencing, physics, scrubbed timelines across many elements, or a fallback for a browser gap.

| Want effect | Use | Why |
|---|---|---|
| Fade or scale in on mount, popover or dialog entry and exit | CSS `@starting-style` + `transition-behavior: allow-discrete` | Baseline 2024, zero JS |
| Tooltip or menu tethered to a trigger | CSS anchor positioning | Complete in all three engines' current stable releases |
| Reveal-on-scroll, progress bar, parallax | CSS `animation-timeline: view()` / `scroll()` behind `@supports` | Runs off the main thread in Chromium and Safari; Firefox 159 imminent |
| Same-page state morph (list reorder, tab swap) | React `<ViewTransition>` or `document.startViewTransition` | Native snapshotting, no layout-tracking JS |
| Route transition or shared element between Next.js pages | React `<ViewTransition name>` + `Link transitionTypes` | Documented Next.js path, no config on React 19.3 |
| Page transitions on a static multi-page site | CSS `@view-transition { navigation: auto }`; Swup with `native` | Native in Chromium and Safari; Swup covers the rest |
| Gestures, drag, springs, layout animation in React | Motion | Declarative; reduced-motion config built in |
| Complex scrubbed timelines, pinning, SVG morph, split text | GSAP (ScrollTrigger, SplitText, MorphSVG, Flip) | Most capable timeline engine; now free |
| Smooth "luxury" scroll feel | Lenis (only if the brief asks for it) | 5.3 kB gz, respects reduced motion by default |
| Exploded or pull-apart product view | Image-sequence canvas (cheapest) or R3F + GLTF scrubbed by scroll | Sequence = predictable cost; 3D = interactive |
| Interactive 3D hero | React Three Fiber + drei | React-native scene graph over three.js |
| Designer-authored 3D without code | Spline (paid plan for no watermark) | Fast, but a heavy runtime (271.6 kB gz) |
| Interactive vector animation with states | Rive | State machines, small files; paid export |
| Designer-exported vector loops (icons, illustrations) | dotLottie (`.lottie`) | Smaller than lottie-web; WASM renderer |
| Animated gradient or shader background | ShaderGradient, OGL, or a CSS gradient for the low tier | OGL is far lighter than three.js |
| No-code WebGL effects (distortion, grain) | Unicorn Studio (paid for commercial use) | ~38 kB gz player |
| UI click or hover sounds | Web Audio API, or Howler for sprites | Tiny; must default to muted |
| Generative or musical audio | Tone.js | Synths and a transport; 74.8 kB gz |

## 3. Tool cards

Sizes marked "full pkg" are bundlephobia's figures for the whole package, minified and gzipped. Tree-shaken imports are smaller.

**GSAP 3.15.0** (13/04/2026). Licence: GreenSock Standard "no charge" licence, with the full text UNVERIFIED (see Summary). Plugins: ScrollTrigger, ScrollSmoother, SplitText, ScrambleText, MorphSVG, DrawSVG, Flip, Draggable, Inertia, Observer and more, all included in the public `gsap` package. Install `gsap` only: the `gsap-trial` package is deprecated and the private Club registry is gone. Cost: 26.7 kB gz for the core (full pkg). Integration: use `@gsap/react` 2.1.2 `useGSAP()` in a `"use client"` file and register plugins once. Pass `scope` (a ref) so selectors only match inside the component. Everything created inside the hook reverts on unmount. Wrap event-handler animations in `contextSafe()`. Accessibility: `gsap.matchMedia()` with a `(prefers-reduced-motion: reduce)` condition auto-reverts animations when the query stops matching. SplitText's default `aria: "auto"` labels the container and hides the split fragments from screen readers. 3.15 adds `easeReverse` for directional easing (from the release blog teaser; detail UNVERIFIED). Docs: gsap.com/resources/React.

**Motion 14.6.0** (20/10/2026), MIT. Best for React springs, gestures, `layout` animations, `AnimatePresence` and scroll hooks. Cost: 43 kB for `motion.*`; use `m` + `LazyMotion` (just over 5 kB, plus 24 kB for `domAnimation` or 38 kB for `domMax`) to cut the bundle. Integration: client components only. 14.0.0 removed compatibility shims for framer-motion 13.0–13.4. Do not mix `framer-motion` and `motion` packages in one app. Accessibility: `<MotionConfig reducedMotion="user">` disables transform and layout animation and keeps opacity and colour. `useReducedMotion()` covers custom logic. Motion+ (`motion-plus` 1.5.1, npm licence field MIT) is the premium add-on; the terms of the paid tier are UNVERIFIED. Docs: motion.dev/docs.

**View Transitions API + React `<ViewTransition>`.** Support: same-document in Chrome 111+, Safari 18+, Firefox 144+; `view-transition-class` in Chrome 125+, Safari 18.2+, Firefox 144+; cross-document `@view-transition` in Chrome 126+ and Safari 18.2+, with Firefox not supported. In React 19.3, Transitions, `<Suspense>` and `useDeferredValue` trigger `<ViewTransition>`; a plain `setState` does not. Next.js navigations already count as transitions. Props: `name` (shared element), `enter`, `exit`, `update`, `share`, `default`. Pitfalls: put directional wrappers in `page.tsx`, not `layout.tsx`, because layouts persist. With `default="none"`, keep an explicit `share` or the morph silently stops. A destination that suspends first never forms a pair. Accessibility: React does **not** disable these animations for reduced motion. You must add a `prefers-reduced-motion` rule. Docs: nextjs.org/docs/app/guides/view-transitions and react.dev/reference/react/ViewTransition.

**CSS scroll-driven animations.** `animation-timeline: scroll()` follows the scroller; `view()` follows an element crossing the viewport. Support: Chrome/Edge 115+, Safari 26+, Firefox 159 (beta). MDN lists it as "Limited availability", not Baseline. Cost: zero JS, and Chromium can run it off the main thread. Pitfall: put `animation-timeline` after the `animation` shorthand, because the shorthand resets it. Accessibility: wrap it in `@media (prefers-reduced-motion: no-preference)`. Docs: developer.chrome.com/docs/css-ui/scroll-driven-animations.

**`@starting-style` + `allow-discrete`.** Baseline 2024 (Chrome 117, Safari 17.5, Firefox 129). It animates elements from `display: none`, including popovers and modal dialogs; add `overlay` to the transition list for top-layer elements. It replaces most JS mount animation.

**Anchor positioning.** `anchor-name` is in Chrome 125, Safari 26 and Firefox 147. Full `position-anchor` support is in Chrome 151, Firefox 151 and Safari 27. Use it for tooltips, menus and "follow the label" UI. For older browsers, fall back to static positioning or Floating UI.

**Lenis 1.3.27** (15/10/2026), MIT, 5.3 kB gz. Lenis wraps native scroll, so `position: sticky` and anchors keep working. It respects reduced motion by default (`respectReducedMotion: true`). Limitations: no CSS scroll-snap (use `lenis/snap`), no wheel events over iframes, and Safari capped at 60 fps. To sync with ScrollTrigger, call `ScrollTrigger.update` on every Lenis scroll, drive `lenis.raf` from `gsap.ticker` (seconds × 1000) and set `lagSmoothing(0)`. Import `lenis/dist/lenis.css`. Only add Lenis when the brief asks for the feel; it is not a default.

**three.js r186 (0.186.1)**, MIT, 180.6 kB gz for the full package. `WebGPURenderer` falls back to WebGL 2 according to the official manual. Claims that WebGPU reached Baseline in January 2026 and that TSL shaders run on both backends come from third-party blogs and are UNVERIFIED. Test with WebGL forced as well.

**React Three Fiber 9.8.2 + drei 10.7.9**, MIT. R3F 9 pairs with React 19. v10 is in alpha (`10.0.0-alpha.6`); do not ship it. Cost: 56.3 kB gz for R3F (full pkg) plus three.js. Integration: add `three` to `transpilePackages`. Put the `<Canvas>` in a `"use client"` file and lazy-load it with `next/dynamic` and `ssr: false`, because the canvas needs `window`. Use drei's `useGLTF`, `ScrollControls`, `Environment` and `PerformanceMonitor` helpers. Accessibility: give the canvas a text alternative, and freeze or stop the render loop (`frameloop="demand"`) under reduced motion.

**Spline**, `@splinetool/react-spline` 4.1.0 (15/07/2025). The npm licence field is empty, so treat it as proprietary. The runtime costs 271.6 kB gz (full pkg). Pricing: Free has watermarked web exports; Hobby (US$12–15 per seat per month) removes the watermark; Pro and above add code export; self-hosting is Enterprise only. Use it for fast designer-owned heroes. Lazy-load it below the fold and keep a poster image as the LCP element.

**Rive**, `@rive-app/react-canvas` 4.37.1 (22/10/2026), MIT runtime. The editor is free (3 files); new exports have required a paid plan since 20/10/2025, starting with Cadet at US$9/month; no runtime fees apply. Best for interactive state-machine animation such as toggles, characters and loaders. WASM size is UNVERIFIED; measure it in the build.

**dotLottie**, `@lottiefiles/dotlottie-react` 0.20.0, MIT. The player is 32.3 kB gz plus a WASM renderer that is not counted in that figure; lottie-web is 75.0 kB gz. Props: `src` (.lottie or .json), `loop`, `autoplay` (default false) and `dotLottieRefCallback` for `play`, `pause` and `setFrame`. Prefer `.lottie` files. Under reduced motion, keep autoplay off and show a single frame.

**Theatre.js 0.7.2**, Apache-2.0. A timeline editor for three.js and DOM animation. It was last published 19/05/2024, and reports say development moved private; maintenance status is UNVERIFIED. Avoid it for new client work.

**Unicorn Studio.** A no-code WebGL effects tool. The player is ~38 kB gz. Embed it with a `data-us-project` container that has explicit width and height. The free plan allows 8 branded scenes for personal and non-commercial use only; Legend (US$20/month or US$168/year) removes branding. Whether `unicornstudio-react` (2.4.0) is official is UNVERIFIED.

**ShaderGradient**, `@shadergradient/react` 2.4.20, MIT. Animated mesh gradients built on R3F; the App Router needs React 19 and R3F 9. Set `pixelDensity` to 1–1.5 and enable `lazyLoad`. For a lighter shader, use **OGL 1.0.11** (Unlicense, 33.4 kB gz full pkg).

**Swup 4.10.0** (03/09/2026), MIT, 9.0 kB gz. Transitions for server-rendered multi-page sites. Its `native` option uses View Transitions, and an Accessibility plugin is available. **Barba 2.10.3** (MIT, 9.7 kB gz) has had no release since 08/2024, so prefer Swup or native `@view-transition`. Neither is needed inside a Next.js App Router site.

**Howler 2.2.4**, MIT, 9.5 kB gz. Web Audio with an HTML5 fallback, sprites and a global `Howler.mute()`. It still works, but its last release was 2023.

**Tone.js 15.1.22**, MIT (per npm), 74.8 kB gz. Synths, effects and a transport. `Tone.start()` must run inside a user gesture.

**Web Audio API.** Built in. An `AudioContext` created before a user gesture starts in the `suspended` state; call `resume()` inside a click handler. Muted media autoplay is always allowed, and the `play()` promise can reject.

**2026 newcomers to watch:** anime.js 4.5.0 (MIT, 22/06/2026; size UNVERIFIED), a lighter GSAP alternative. `@number-flow/react` 0.6.2 for animated number transitions. R3F v10 alpha with WebGPU (UNVERIFIED feature set). Motion UI 0.0.1 (23/07/2026), a component set from Motion.

## 4. Effect recipes

All snippets are minimal original examples.

### R1. Scroll-scrubbed exploded view (image sequence)
1. Render the product explode in Blender or a similar tool as 90–150 frames. Encode them as WebP or AVIF at 2× the display width and at most ~60 kB each. The frame range is a heuristic, UNVERIFIED.
2. Build a tall section (`height: 400vh`) with a `position: sticky; top: 0` `<canvas>` inside.
3. In a client component, preload frame 1 first and render it as an `<img>` poster so it can be the LCP element. Lazy-load the rest once the section is near the viewport (IntersectionObserver).
4. Map section progress (0–1) to a frame index, using `useScroll` (Motion) or ScrollTrigger `onUpdate`. Draw with `drawImage` inside `requestAnimationFrame`, and only when the index changes.
5. Under reduced motion, show three static stills (assembled, half, exploded) with captions instead.
6. Put the part labels in real DOM text, not in the frames.

### R2. Scroll-scrubbed exploded view (live 3D)
1. Export a GLTF in which each part is a named node with its explode offset known. Compress it with Draco or meshopt.
2. Lazy-load an R3F `<Canvas frameloop="demand">` with `dynamic(..., { ssr: false })`.
3. Store each part's assembled and exploded positions. Lerp between them by scroll progress (drei `ScrollControls`/`useScroll`, or a ScrollTrigger scrub).
4. Cap `dpr={[1, 1.5]}` and use drei `PerformanceMonitor` to drop quality on slow devices.
5. Fall back to R1's stills when WebGL is unavailable or reduced motion is set.

### R3. Split-text reveal
1. With GSAP SplitText, wait for `document.fonts.ready`, or set `autoSplit: true` and build the tween in `onSplit()` (return it).
2. Split by lines with `mask: "lines"` and tween `yPercent` from 100 with a stagger.
3. Keep the default `aria: "auto"`. If the text contains links, use `aria: "none"` plus a screen-reader-only copy.
4. Call `revert()` when the animation finishes to remove the extra nodes.
5. Under reduced motion, show the final state with a plain opacity fade.

### R4. Text scramble
1. Use GSAP ScrambleText, or a tiny rAF loop that swaps random glyphs before settling left to right.
2. Reserve the final width (monospace font or a `min-width` in `ch`) to avoid CLS.
3. Set `aria-label` to the final text and `aria-hidden` on the animating span.
4. Run it once per view, and skip it entirely under reduced motion.

### R5. Cross-page shared-element transition (Next.js)
1. Wrap the thumbnail on the list page and the hero on the detail page in `<ViewTransition name={`product-${id}`}>`, using the same name on both.
2. Make sure the detail page is prefetched (the default for `<Link>`) so it renders in the same commit and the pair forms.
3. Add `share="morph" default="none"` on both elements to customise the morph via `::view-transition-group(.morph)`.
4. Add the reduced-motion rule:
```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) {
    animation: none !important;
  }
}
```

### R6. Directional route slide
1. Tag links with `transitionTypes={['nav-forward']}` or `['nav-back']`.
2. In each `page.tsx`, wrap the content in `<ViewTransition enter={{'nav-forward':'slide-l','nav-back':'slide-r',default:'none'}} exit={...} default="none">`.
3. Pin the header with its own `view-transition-name` and `animation: none`.
4. Set `::view-transition { pointer-events: none }` so clicks still pass through during the animation.

### R7. Native reveal-on-scroll (CSS only)
```css
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .reveal {
      animation: reveal linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
  }
}
@keyframes reveal { from { opacity: 0; translate: 0 2rem; } }
```
1. Add `.reveal` to elements in Tailwind v4 via `@utility` or a plain class.
2. Without support, the content simply shows, with no JS needed.

### R8. Sticky stacking cards
1. Give each card `position: sticky; top: calc(4rem + var(--i) * 1rem)` inside a tall parent.
2. As the next card arrives, scale the previous one with `animation-timeline: view()` (scale 1 → 0.92, slight dim), behind the same `@supports` and reduced-motion guards as R7.
3. Fallback: the cards still stack via `sticky`, just without the scale.
4. Keep the reading order in the DOM, and make sure no card traps focus.

### R9. Horizontal scroll section
1. Native: use a sticky full-height wrapper inside a tall parent. Translate the track with a `view-timeline` on the parent from `0` to `calc(-100% + 100vw)`.
2. GSAP: use ScrollTrigger with `pin: true`, `scrub: true` and an `end` equal to the track width. These option names are from GSAP's API; check the details in the ScrollTrigger docs (UNVERIFIED here).
3. On mobile and under reduced motion, use a native `overflow-x: auto` scroller with `scroll-snap-type: x mandatory`.
4. Keep every card keyboard-reachable; horizontal pinning must not hide content from tab order.

### R10. Magnetic button
```tsx
'use client'
export function Magnetic({ children }: { children: React.ReactNode }) {
  const onMove = (e: React.PointerEvent<HTMLSpanElement>) => {
    if (e.pointerType !== 'mouse') return
    const r = e.currentTarget.getBoundingClientRect()
    const x = (e.clientX - r.left - r.width / 2) * 0.25
    const y = (e.clientY - r.top - r.height / 2) * 0.25
    e.currentTarget.style.translate = `${x}px ${y}px`
  }
  const reset = (e: React.PointerEvent<HTMLSpanElement>) => (e.currentTarget.style.translate = '0 0')
  return <span className="inline-block transition-[translate] duration-300 motion-reduce:transition-none"
    onPointerMove={onMove} onPointerLeave={reset}>{children}</span>
}
```
1. Apply it to fine-pointer devices only: check `pointerType` and gate on `@media (hover: hover)`.
2. Under reduced motion, skip `onMove` entirely (check `matchMedia`).
3. Never move the element's focus ring away from it.

### R11. Popover or dialog entry and exit (no JS)
1. Use the native `popover` attribute or `<dialog>`.
2. Transition `opacity` and `translate`, plus `display` and `overlay` with `allow-discrete`.
3. Define the entry state inside `@starting-style`.

### R12. UI click sounds with a mute toggle
```ts
let ctx: AudioContext | null = null, buf: AudioBuffer | null = null
export async function enableSound(url: string) {
  ctx ??= new AudioContext(); await ctx.resume()          // must run inside a click
  buf ??= await ctx.decodeAudioData(await (await fetch(url)).arrayBuffer())
}
export function click() {
  if (!ctx || !buf || localStorage.getItem('sfx') !== 'on') return
  const src = ctx.createBufferSource(); const g = ctx.createGain()
  g.gain.value = 0.3; src.buffer = buf; src.connect(g).connect(ctx.destination); src.start()
}
```
1. Sound is **off by default**. Show a visible "Sound off/on" toggle with `aria-pressed`.
2. Call `enableSound()` only from the toggle's click handler. Never autoplay and never create audible output before that gesture.
3. Persist the choice (wrap `localStorage` in try/catch), and treat a missing value as off.
4. Keep clips under ~150 ms at low gain, and never use sound as the only feedback.
5. For many sounds, use Howler sprites with `Howler.mute()` bound to the same toggle.

### R13. Animated shader hero background
1. Use a static CSS gradient as the LCP-safe base layer.
2. Once the page is idle, lazy-mount ShaderGradient or OGL at `pixelDensity` 1–1.5.
3. Pause rendering when the canvas is off-screen (IntersectionObserver) or the tab is hidden.
4. Under reduced motion, keep the static gradient.

## 5. Performance and accessibility guardrails

**Core Web Vitals budget** (75th percentile, mobile and desktop): LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- The LCP element is never a canvas, Lottie, Rive or Spline scene. Use a poster `<img>` or text.
- Motion JS budget per route: ≤ 30 kB gz before any 3D. Pick one engine per route (Motion *or* GSAP), and use `LazyMotion` when you use Motion.
- 3D and WebGL load only via `next/dynamic` with `ssr: false`, after an interaction or once in the viewport. Cap DPR at 1.5 and pause off-screen.
- Animate only `transform`, `opacity`, `filter` and `clip-path`. Never animate `top`, `left`, `width` or `height` on scroll.
- Split text and scramble effects must reserve their final size (CLS). Wait for fonts before splitting.
- Measure: run a Lighthouse or performance trace on the built page and record the INP and CLS observed. A green build is not a pass.

**Reduced motion** (required on every effect):
- CSS: put motion inside `@media (prefers-reduced-motion: no-preference)`, or use Tailwind's `motion-safe:` and `motion-reduce:` variants.
- Motion: `<MotionConfig reducedMotion="user">` at the root.
- GSAP: build every timeline inside `gsap.matchMedia()` with a reduce condition.
- View Transitions: an explicit reduced-motion rule is required, because React does not add one.
- Lenis: keep `respectReducedMotion`.
- Reduced motion means **replace movement with an instant change or a fade**, not "remove content". Exploded views fall back to labelled stills.
- Autoplaying loops longer than 5 seconds need a pause control. This follows WCAG 2.2.2 (cited from the standard's known wording; not fetched today, so UNVERIFIED).

**Sound:**
- Never autoplay audio. Sound is off by default, and a visible toggle remembers the user's choice.
- Create or resume the `AudioContext` only inside a user gesture. Handle a rejected `play()` by showing a play control.
- Ambient soundtracks need an explicit opt-in and a volume control. Never use sound as the only channel for information.

**Licence gate:** before shipping, record the licence and version of every motion, 3D or sound dependency in the project README. Spline, Rive and Unicorn Studio content also depends on the account plan used to export it.

## 6. Sources (all accessed 23/10/2026)

1. npm registry metadata (versions, licences, publish dates, dist-tags) — https://registry.npmjs.org/
2. Bundlephobia size API (full-package min+gz) — https://bundlephobia.com/
3. MDN browser-compat-data 8.1.7 (22/10/2026) — https://unpkg.com/@mdn/browser-compat-data/data.json
4. Next.js — Designing view transitions — https://nextjs.org/docs/app/guides/view-transitions
5. Next.js — viewTransition config (older flag) — https://nextjs.org/docs/app/api-reference/config/next-config-js/viewTransition
6. React — ViewTransition — https://react.dev/reference/react/ViewTransition
7. GSAP licensing page — https://gsap.com/licensing/
8. GSAP standard licence (rendered "forums offline") — https://gsap.com/community/standard-license/
9. CodePen blog, "GSAP more like FreeSAP" — https://blog.codepen.io/2025/05/05/chris-corner-gsap-more-like-freesap/
10. Webflow forum, GSAP 100% free — https://discourse.webflow.com/t/webflow-makes-gsap-100-free/319967
11. GSAP & React — https://gsap.com/resources/React/
12. GSAP SplitText — https://gsap.com/docs/v3/Plugins/SplitText/
13. GSAP matchMedia — https://gsap.com/docs/v3/GSAP/gsap.matchMedia()/
14. GSAP release blog (3.15 teaser) — https://www.gsap.com/blog/tags/release/
15. gsap-trial deprecation README — https://cdn.jsdelivr.net/npm/gsap-trial@3.13.0/README.md
16. Motion changelog — https://motion.dev/changelog?lib=motion
17. Motion — reduce bundle size — https://motion.dev/docs/react-reduce-bundle-size
18. Motion — accessibility — https://motion.dev/docs/react-accessibility
19. Lenis README — https://github.com/darkroomengineering/lenis
20. R3F installation — https://r3f.docs.pmnd.rs/getting-started/installation
21. three.js WebGPURenderer manual — https://threejs.org/manual/en/webgpurenderer
22. Utsubo, Frontier Web APIs 2026 (third-party) — https://www.utsubo.com/blog/frontier-web-apis-2026-production-ready
23. Spline pricing — https://spline.design/pricing
24. Rive, new US$9/mo plan — https://rive.app/blog/rive-s-new-9-mo-plan
25. dotLottie React README — https://github.com/LottieFiles/dotlottie-web/tree/main/packages/react
26. Theatre.js docs — https://docs.theatrejs.com/
27. Unicorn Studio pricing — https://www.unicorn.studio/docs/pricing/
28. Unicorn Studio embed — https://unicorn.studio/docs/embed
29. ShaderGradient README — https://github.com/ruucm/shadergradient
30. Swup getting started — https://swup.js.org/getting-started/
31. Swup options — https://swup.js.org/options/
32. MDN @view-transition — https://developer.mozilla.org/en-US/docs/Web/CSS/@view-transition
33. MDN animation-timeline — https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline
34. MDN @starting-style — https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style
35. Chrome — scroll-driven animations — https://developer.chrome.com/docs/css-ui/scroll-driven-animations
36. Chrome — autoplay policy — https://developer.chrome.com/blog/autoplay
37. Tone.js — https://tonejs.github.io/
38. Howler.js README — https://github.com/goldfire/howler.js
39. web.dev — Web Vitals — https://web.dev/articles/vitals

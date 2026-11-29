---
title: "🎨 Aether UI — Feature Showcase"
subtitle: "Every beautiful component at your fingertips"
tags: [ui, showcase, reference, aether]
date: 2026-11-29
cssclasses: [showcase]
---

# 🎨 Aether UI Showcase

> **Welcome to your new Obsidian experience.** This note demonstrates every component, style, and micro-interaction built into the Aether design system. Open in **Reading Mode** (`Ctrl/Cmd + E`) for the full effect.

---

## ✨ Quick Reference — Copy These Patterns

### 📝 Sticky Notes (The Star)

> [!tip] **How to use:** Add `cssclass: sticky-note sticky-yellow` (or pink/blue/green/orange/purple/red/teal) to any callout or wrap content in a `div` with the class.

```markdown
> [!note|sticky-note sticky-yellow]
> This is a **yellow sticky note** with handwritten font!
> 
> - Tap to edit
> - Drag to move (in Canvas)
> - Feels like real paper

> [!note|sticky-note sticky-pink sticky-taped]
> **Pink with tape** — `sticky-taped` adds a tape strip on top
```

> [!note|sticky-note sticky-yellow]
> ### 💡 Yellow Sticky
> This uses the `sticky-yellow` variant. Handwritten font (`Caveat`), subtle rotation, paper texture, and a lifted corner with shadow. **Hover to see it lift!**

> [!note|sticky-note sticky-pink sticky-taped]
> ### 🌸 Pink with Tape
> The `sticky-taped` modifier adds a realistic tape strip. Perfect for **"pinned" thoughts** or daily highlights.

> [!note|sticky-note sticky-blue]
> ### 💙 Blue Sticky
> Cool tone for technical notes, code snippets, or "definition" cards.

> [!note|sticky-note sticky-green]
> ### 🌿 Green Sticky
> Great for **done items**, wins, or growth tracking.

> [!note|sticky-note sticky-orange]
> ### 🍊 Orange Sticky
> **Warning/attention** items — stands out without being aggressive.

> [!note|sticky-note sticky-purple]
> ### 💜 Purple Sticky
> Creative ideas, inspiration, or "spark" moments.

> [!note|sticky-note sticky-red]
> ### ❤️ Red Sticky
> Urgent, blockers, or "do not forget" critical items.

> [!note|sticky-note sticky-teal]
> ### 🦜 Teal Sticky
> Balanced, calm — good for process notes or reference.

---

### 🃏 Cards — Elevated Content Containers

> [!abstract|card] **Basic Card**
> Clean surface, subtle hover lift, border glow. Use for project summaries, reading notes, or any grouped content.

> [!abstract|card card-sketched] **Sketched Card**
> Adds a hand-drawn corner accent and subtle paper texture. Feels like a **physical index card**.

> [!abstract|card card-paper] **Paper Texture Card**
> Organic noise overlay mimics real paper fibers. Great for **journal entries** or **handwritten-style notes**.

---

### 📦 Callouts / Admonitions — Multi-Column, Animated

| Type | Use For | Visual |
|------|---------|--------|
| `note` | General info | 🔵 Blue accent |
| `abstract` / `summary` / `tldr` | TL;DR sections | 🟣 Brand gradient |
| `info` | Contextual details | 🔵 Cyan |
| `todo` | Action lists | 🟣 Brand |
| `tip` / `hint` / `important` | Pro tips | 🟢 Green |
| `success` / `check` / `done` | Completed items | 🟢 Green |
| `question` / `help` / `faq` | FAQs | 🟣 Brand |
| `warning` / `caution` / `attention` | Watch outs | 🟠 Amber |
| `failure` / `fail` / `danger` / `error` | Errors | 🔴 Red |
| `bug` | Bug reports | 🟣 Purple |
| `example` | Code examples | 🌸 Pink |
| `quote` | Citations | ⚪ Neutral |

> [!note] **Standard Note**
> Clean, readable, with icon and animated entrance.

> [!abstract|tldr] **TL;DR — The Essence**
> This callout type gets the **brand gradient** left border. Perfect for executive summaries.

> [!tip] **Pro Tip**
> Green accent for actionable advice. **Hover any callout** — it lifts and glows.

> [!warning] **Heads Up**
> Amber for "proceed with caution" — noticeable but not alarming.

> [!danger] **Critical**
> Red for breaking changes, data loss risks, or blockers.

> [!example] **Code Example**
> Pink accent — designed for code snippets and patterns.

> [!bug] **Known Issue**
> Purple for tracking bugs with workaround notes.

---

### ✅ Task Lists — Tactile Checkboxes

- [ ] **Todo** — Default state, clean border
- [x] **Done** — Green check with bounce animation 🎉
- [ ] **In Progress** — `data-state="in-progress"` → amber border/glow
- [ ] **Important** — `data-state="important"` → brand blue accent
- [ ] **Cancelled** — `data-state="cancelled"` → red border

> [!tip] Add states in source mode:
> ```markdown
> - [ ] Task with state {data-state="important"}
> ```

---

### 📊 Daily Note Enhancements

#### Date Badge (auto-styled)
> **📅 2026-11-29 Sunday** — Animated entrance, brand accent pill

#### Scorecard Table
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| DSA Problems | 3 | 3 | ✅ Done |
| Workout (min) | 45 | 45 | ✅ Done |
| Minoxidil AM | 1 | 1 | ✅ Done |
| Minoxidil PM | 1 | 0 | ⚠️ Partial |
| Skincare AM | 1 | 1 | ✅ Done |
| Skincare PM | 1 | 1 | ✅ Done |
| Sleep by 23:30 | 1 | 1 | ✅ Done |
| **Total** | **9** | **8** | **89%** |

#### Micro-Task List (with connect lines)
- Review PR #247
- Write tests for auth module
- Update README with new API
- Deploy to staging
- **Sync with team** ← Current focus

---

### 🎯 Priority Dots
<span class="priority-dot priority-high"></span> **High** — Pulsing red
<span class="priority-dot priority-medium"></span> **Medium** — Pulsing amber  
<span class="priority-dot priority-low"></span> **Low** — Pulsing green

---

### 🏷️ Tags — Beautiful Pills

#ai-engineer #job-search #fullstack #leetcode #obsidian #productivity #system-design #side-projects #content-creation #health

---

### 💎 Utility Classes (Use Anywhere)

<div class="gradient-text">**Gradient Text** — `class="gradient-text"`</div>

<div class="glass-card" style="padding: 16px; margin: 12px 0;">
**Glass Card** — `class="glass-card"`<br>
Backdrop blur, subtle border, premium feel.
</div>

<div class="float" style="display: inline-block; padding: 8px 16px; background: var(--accent-soft); border-radius: var(--radius-md); border: 1px solid var(--border-focus-soft);">
**Floating** — `class="float"` (gentle up/down)
</div>

<div class="pulse-glow" style="display: inline-block; padding: 8px 16px; background: var(--accent-soft); border-radius: var(--radius-md); border: 1px solid var(--border-focus-soft);">
**Pulse Glow** — `class="pulse-glow"`
</div>

<div class="shimmer" style="display: inline-block; padding: 8px 16px; border-radius: var(--radius-md); color: var(--fg-muted);">
**Shimmer Loading** — `class="shimmer"`
</div>

<span class="handwritten">**Handwritten** — `class="handwritten"` (Caveat font)</span>

<span class="sketch">**Sketch** — `class="sketch"` (Kalam font)</span>

<span class="mono">**Mono** — `class="mono"` (JetBrains Mono)</span>

<span class="text-accent">Accent</span> · <span class="text-success">Success</span> · <span class="text-warning">Warning</span> · <span class="text-error">Error</span> · <span class="text-muted">Muted</span>

---

### 🎨 Handwritten / Sketch Typography

# <span class="handwritten">Handwritten Heading (H1)</span>

## <span class="handwritten">Handwritten Heading (H2)</span>

### <span class="sketch">Sketch Heading (H3)</span>

> <span class="handwritten">"This quote uses the handwritten font. Feels personal, like a marginalia note in a favorite book."</span>
> 
> <span class="sketch">— A sketch-style attribution</span>

---

### 📐 Mermaid Diagrams — Styled

```mermaid
graph TD
    A[🎯 Goal] --> B[📝 Plan]
    B --> C[⚡ Execute]
    C --> D[📊 Review]
    D --> E{✅ Done?}
    E -->|No| B
    E -->|Yes| F[🎉 Ship]
    style A fill:#4048e8,color:#fff
    style F fill:#22c55e,color:#fff
```

---

### 🧱 Code Blocks — Syntax Highlighted

```python
# Aether UI: Design tokens as Python dataclass
from dataclasses import dataclass
from typing import Literal

@dataclass(frozen=True)
class DesignToken:
    """Immutable design decision — version controlled, reviewable."""
    name: str
    value: str
    category: Literal["color", "spacing", "typography", "shadow", "radius"]
    description: str

# Usage: tokens are the source of truth
BRAND_500 = DesignToken(
    name="brand-500",
    value="#4048e8",
    category="color",
    description="Primary brand — trustworthy indigo"
)
```

```typescript
// TypeScript: Type-safe theme configuration
interface ThemeTokens {
  colors: {
    brand: Record<50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950, string>;
    semantic: {
      accent: string;
      success: string;
      warning: string;
      error: string;
    };
  };
  spacing: Record<string, string>;
  radius: Record<string, string>;
  shadows: Record<string, string>;
}

const aetherTheme: ThemeTokens = { /* ... */ };
export default aetherTheme;
```

---

### 📋 Tables — Data as Art

| Feature | Status | Platform | Notes |
|---------|--------|----------|-------|
| Sticky Notes | ✅ Ready | All | 8 colors + tape variant |
| Cards | ✅ Ready | All | 3 variants (base, sketched, paper) |
| Callouts | ✅ Ready | All | 14 types, animated |
| Task Lists | ✅ Ready | All | 5 custom states |
| Daily Scorecard | ✅ Ready | All | Color-coded metrics |
| Micro-tasks | ✅ Ready | All | Connect lines + animations |
| Priority Dots | ✅ Ready | All | 3 levels, pulsing |
| Tags | ✅ Ready | All | Pill style, hover lift |
| Utility Classes | ✅ Ready | All | 12+ helpers |
| Handwritten Font | ✅ Ready | All | Caveat + Kalam |
| Mermaid | ✅ Ready | All | Themed diagrams |
| Code Blocks | ✅ Ready | All | 2 themes (dark/light) |
| Tables | ✅ Ready | All | Hover rows, sticky header |
| Mobile/Tablet | ✅ Ready | All | Responsive breakpoints |
| Print/Export | ✅ Ready | All | Clean output |
| Accessibility | ✅ Ready | All | Reduced motion, high contrast |

---

### 🔗 Internal Links — Styled

[[Home]] · [[daily/2026-11-29]] · [[goals/2026-december]] · [[projects/chrome-extension]] · [[learning/ai-engineer-roadmap]]

---

### 🧭 Navigation Feel

- **Sidebar**: Elevated surface, subtle hover, active state with brand accent
- **Graph View**: Themed colors (tags=brand, attachments=green, folders=amber)
- **Canvas**: Nodes with premium shadows, edges that glow on hover
- **Command Palette**: Glassmorphism, large input, smooth selection
- **Search**: Instant results, highlighted matches in warning tone

---

### 📱 Mobile / Tablet Optimized

<details>
<summary><strong>Responsive Breakpoints</strong> (click to expand)</summary>

| Breakpoint | Adjustments |
|------------|-------------|
| ≤ 768px (tablet) | Reduced padding, smaller header, compact cards |
| ≤ 480px (phone) | Single-column callouts, stacked layouts, larger touch targets |
| Print | White background, no shadows, no animations, clean typography |
</details>

---

### ♿ Accessibility First

- **Reduced Motion**: All animations disable via `prefers-reduced-motion`
- **High Contrast**: Borders thicken, accents strengthen via `prefers-contrast: high`
- **Focus Visible**: Every interactive element has clear focus ring
- **Color Independence**: No info conveyed by color alone (icons, labels, patterns)
- **Font Smoothing**: Subpixel antialiasing enabled everywhere

---

## 🚀 Getting Started

1. **Enable the snippet**: Settings → Appearance → CSS Snippets → **aether-ui** (disable `clean-ui`)
2. **Restart Obsidian** for fonts to load (or wait ~10s for CDN fetch)
3. **Open this note in Reading Mode** (`Ctrl/Cmd + E`)
4. **Copy patterns** from the "Quick Reference" section above
5. **Add `cssclass` to any note's frontmatter** for page-level styles:
   ```yaml
   ---
   cssclasses: [sticky-note, sticky-yellow]
   ---
   ```

---

## 🎨 Design Philosophy

> **Aether** (αἰθήρ) — *the pure, upper air that the gods breathe.*
> 
> This system believes **software should feel crafted, not configured**. Every pixel has intent. Every animation has purpose. Every color has meaning.
> 
> **Principles:**
> - **Tactile over flat** — Depth, texture, paper, ink
> - **Alive over static** — Micro-interactions, breathing room
> - **Opinionated over configurable** — Good defaults > endless settings
> - **Accessible by default** — Not an afterthought
> - **Performance conscious** — CSS-only, no JS, GPU-accelerated

---

> [!note|card card-paper] **Your Vault, Elevated**
> This isn't a theme you "apply." It's a **design system you inhabit**. The more you use these patterns, the more your second brain feels like *yours* — not a default.
> 
> **Start small:** One sticky note today. One card tomorrow. Watch the compounding effect.

---

*Built with 💙 for your best thinking. — Aether UI v1.0*
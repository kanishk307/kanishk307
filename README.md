<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Hey, I'm Kanishk" src="./assets/hero-light.svg" width="100%" />
</picture>

<br />

### Stuff I'm building

A lot of my day-to-day work lives in private repos, so I'm highlighting what I'm actually shipping and researching here.

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://madebyhumans.diy">MadeByHumans.diy</a></strong> &nbsp;<code>live</code> <code>private repo</code>
      <p>A home for writers who want to prove their work is genuinely human-written.</p>
      <ul>
        <li><strong>Proof built as you write:</strong> Records how a piece comes together in the editor (with a replayable writing timelapse, offline queue, and no-signup try mode) and runs server-side writing-pattern checks that handle mobile swipe, autocorrect, and dictation without falsely flagging real writers.</li>
        <li><strong>Tamper-proof proof &amp; browser verification:</strong> Signs each article with cryptographic proof (Ed25519 + SHA-256 fingerprint) and optional Touch ID / Face ID hardware seals, with an in-browser verifier and live embeddable badges that revoke instantly if an article is removed.</li>
        <li><strong>Smart paste limits &amp; citations:</strong> Caps copy-pasting to keep writing authentic while still letting writers quote and cite real sources.</li>
        <li><strong>Writer studios &amp; editorial curation:</strong> Custom author portfolios, private Submission Desks and writing timelapses for editors, animated typing video exports, and a volume-adaptive ranking system that keeps the front page fresh.</li>
      </ul>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/commits-madebyhumans-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/commits-madebyhumans-light.svg" />
        <img alt="MadeByHumans cumulative commits" src="./assets/commits-madebyhumans-light.svg" width="100%" />
      </picture>
    </td>
    <td width="50%" valign="top">
      <strong>Veyga</strong> &nbsp;<code>chrome extension</code> <code>private repo</code>
      <p>A Chrome extension that fills out repetitive online forms and job applications for you in seconds.</p>
      <ul>
        <li><strong>4-stage cascading fill engine (local-first, AI last):</strong> Fills 75% to 85% of fields in under 50 ms at $0 cost using local rules and fast search, then uses a tiny on-device local AI model (which shuts itself down when idle to keep RAM near 0), and only calls cloud AI (Chrome built-in AI, your own API key, or a cloud router) for tricky custom questions, with automatic model fallback if a provider retires a model.</li>
        <li><strong>30-second setup from your favorite AI UI &amp; self-learning vault:</strong> Launch Gemini, ChatGPT, or Claude in 1 click to pull your background into an encrypted on-device vault (or drop in your resume). Every form you submit teaches Veyga your real answers so it gets faster and smarter over time.</li>
        <li><strong>Zero-guessing review HUD:</strong> Color-codes every field (Green for verified matches, Blue for AI drafts you can tweak in 1 click, Amber for missing facts left blank) so it never invents salaries, clearances, or credentials.</li>
        <li><strong>Built for messy real-world forms:</strong> Works across 10 major hiring portals (Workday, Greenhouse, Lever, Ashby, SmartRecruiters, Workable, iCIMS, and more), embedded iframes, and 1-click portal account creation without breaking when page layouts shift.</li>
      </ul>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/commits-veyga-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/commits-veyga-light.svg" />
        <img alt="Veyga cumulative commits" src="./assets/commits-veyga-light.svg" width="100%" />
      </picture>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td valign="top">
      <strong><a href="https://modello.fyi">Modello.fyi</a></strong> &nbsp;<code>live</code> <code>private repo</code>
      <p>Compare AI models and explore AI history without the jargon.</p>
      <ul>
        <li><strong>Hands-free auto-sync &amp; safety brakes:</strong> Pulls live benchmark and pricing data from 5+ sources every 30 minutes, automatically promotes new models as scores publish, archives outdated ones, and uses a built-in circuit breaker to block broken data before it hits the live site.</li>
        <li><strong>Lightweight, built to last:</strong> Lightweight Cloud Run and Cloud Storage architecture engineered to stay fast and low-cost without compromising on accuracy or long-term reliability.</li>
        <li><strong>Value Map &amp; Fits My Machine:</strong> Filter models by task, speed, and price, or pick your laptop or GPU to see which open-weight AI models will actually run smoothly on your own hardware.</li>
        <li><strong>Modello Chronicles &amp; reference library:</strong> Interactive timelines across 12 major AI labs (updated live without redeploying), a 370+ term AI glossary, and easy-to-read explainer articles.</li>
      </ul>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/commits-modello-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/commits-modello-light.svg" />
        <img alt="Modello cumulative commits" src="./assets/commits-modello-light.svg" width="100%" />
      </picture>
    </td>
  </tr>
</table>

### Questions I'm researching

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>Food ingredients &amp; "skimpflation"</strong> &nbsp;<code>private repo</code>
      <p><strong>The question:</strong> When ingredients like cocoa or eggs get expensive, do food brands quietly swap in cheaper ingredients instead of raising the price?</p>
      <ul>
        <li>Tracks ingredient-list changes across 5.4M+ USDA grocery food label snapshots (2020 to 2026) using a fast DuckDB pipeline.</li>
        <li>Matches recipe changes against official food price indexes with strict time-lag checks and placebo tests to avoid false signals.</li>
        <li>Compares how big name brands, store brands, and products with front-of-box claims respond when raw ingredient costs jump.</li>
      </ul>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/commits-food-ingredients-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/commits-food-ingredients-light.svg" />
        <img alt="Food ingredients cumulative commits" src="./assets/commits-food-ingredients-light.svg" width="100%" />
      </picture>
    </td>
    <td width="50%" valign="top">
      <strong>AI finance &amp; trading agents</strong> &nbsp;<code>private repo</code>
      <p><strong>The question:</strong> Can AI pick stocks without relying on memorized market history, and does a second AI acting as a risk checker stop it from trading too much?</p>
      <ul>
        <li>Runs blind memorization tests first to confirm the AI isn't simply recalling old stock prices from its training data.</li>
        <li>Tests 3 model sizes across solo picking, self-review, and a two-AI setup where a risk officer pushes back on risky trades.</li>
        <li>Models real-world trading costs and market impact at $1B to $10B portfolio scale to see which strategies hold up outside a toy simulation.</li>
      </ul>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./assets/commits-agentic-trading-dark.svg" />
        <source media="(prefers-color-scheme: light)" srcset="./assets/commits-agentic-trading-light.svg" />
        <img alt="AI finance cumulative commits" src="./assets/commits-agentic-trading-light.svg" width="100%" />
      </picture>
    </td>
  </tr>
</table>

<br />

**Say hi:** [LinkedIn](https://www.linkedin.com/in/kanishk-jain) · [kanishkj307@gmail.com](mailto:kanishkj307@gmail.com)

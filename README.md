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
      <strong><a href="https://modello.fyi">Modello.fyi</a></strong> &nbsp;<code>live</code> <code>private repo</code>
      <p>Compare AI models and explore AI history in plain English, without the jargon.</p>
      <ul>
        <li><strong>Self-updating data with safety brakes:</strong> Pulls live benchmark and pricing updates every 30 minutes, with a built-in circuit breaker that blocks sudden or broken data changes before they ever reach the live site.</li>
        <li><strong>Value Map &amp; Fits My Machine:</strong> Filter AI models by task, speed, and cost, or pick your laptop or GPU to see which open-weight models will actually run smoothly on your own hardware.</li>
        <li><strong>Modello Chronicles:</strong> Interactive timelines across 12 major AI labs built from real announcements, press clippings, and milestones, with live updates layered on top without redeploying the site.</li>
        <li><strong>Plain-English library:</strong> A 370+ term AI glossary and explainer articles with automated daily publishing and custom cover artwork.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://madebyhumans.diy">MadeByHumans.diy</a></strong> &nbsp;<code>live</code> <code>private repo</code>
      <p>A home for writers who want to prove their work is genuinely human-written.</p>
      <ul>
        <li><strong>Proof built as you write:</strong> Records how a piece comes together in the editor (with a replayable writing timelapse and a no-signup try mode) and runs server-side writing-pattern checks built to catch copy-pasting without falsely flagging real mobile or desktop writers.</li>
        <li><strong>Tamper-proof certificates &amp; live badges:</strong> Signs each verified article with cryptographic proof (Ed25519) so anyone can independently check its certificate or view a live verified badge embedded on external blogs.</li>
        <li><strong>Smart paste limits &amp; citations:</strong> Caps copy-pasting to keep writing authentic while still letting writers quote and cite real sources.</li>
        <li><strong>Writer studios &amp; editorial curation:</strong> Custom author portfolios, private pitch packets and writing timelapses for editors, and a time-weighted ranking system that keeps the front page fresh.</li>
      </ul>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td valign="top">
      <strong>Veyga</strong> &nbsp;<code>chrome extension</code> <code>private repo</code>
      <p>A Chrome extension that fills out repetitive online forms and job applications for you in seconds.</p>
      <ul>
        <li><strong>Cascading fill engine (local-first, AI-assisted):</strong> Tries fast, free local rules and your saved profile first, then falls back to AI (using your own API key) only for tricky or unfamiliar questions, with automatic model fallback if an AI provider retires a model.</li>
        <li><strong>Pulls context from your favorite UI &amp; learns over time:</strong> Bring in your background by pasting a resume, notes, or exporting structured context from your favorite AI chat UI into a private on-device vault. Every edit you make teaches Veyga your preferences so it gets faster and more accurate with each form.</li>
        <li><strong>Built for messy real-world forms:</strong> Works inside multi-step job portals and embedded forms (like Greenhouse, Lever, Ashby, Workable, and SmartRecruiters) without breaking when page layouts shift.</li>
        <li><strong>Clear review before you submit:</strong> Separates what was filled from your saved info, what was suggested, and which questions still need your answer so nothing gets sent by mistake.</li>
      </ul>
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
    </td>
    <td width="50%" valign="top">
      <strong>AI finance &amp; trading agents</strong> &nbsp;<code>private repo</code>
      <p><strong>The question:</strong> Can AI pick stocks without relying on memorized market history, and does a second AI acting as a risk checker stop it from trading too much?</p>
      <ul>
        <li>Runs blind memorization tests first to confirm the AI isn't simply recalling old stock prices from its training data.</li>
        <li>Tests 3 model sizes across solo picking, self-review, and a two-AI setup where a risk officer pushes back on risky trades.</li>
        <li>Models real-world trading costs and market impact at $1B to $10B portfolio scale to see which strategies hold up outside a toy simulation.</li>
      </ul>
    </td>
  </tr>
</table>

<br />

**Say hi:** [LinkedIn](https://www.linkedin.com/in/kanishk-jain) · [kanishkj307@gmail.com](mailto:kanishkj307@gmail.com)

#!/usr/bin/env python3
"""
tools/build_site.py - Static Site Generator for Awesome Python Reasoning
Compiles README.md into a high-performance, responsive Cloudflare Pages single-page app.
"""

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
PUBLIC_DIR = REPO_ROOT / "public"


def parse_readme(readme_path: Path):
    text = readme_path.read_text(encoding="utf-8")
    
    sections = []
    current_section = None
    current_desc = ""
    
    # Target sections to extract items from
    target_sections = {
        "Python Libraries": {"slug": "python-libraries", "icon": "🐍", "badge": "Library"},
        "Claude Code Skills": {"slug": "skills", "icon": "⚡", "badge": "Agent Skill"},
        "Curated Lists": {"slug": "curated-lists", "icon": "📚", "badge": "Curated List"},
        "LLM Reasoning Research": {"slug": "llm-reasoning", "icon": "🧠", "badge": "Research & Training"},
        "Neurosymbolic & Logic Reasoning": {"slug": "neurosymbolic", "icon": "🔬", "badge": "Neurosymbolic"},
        "Decision-Making Tools": {"slug": "decision-tools", "icon": "🎯", "badge": "Decision Support"},
        "Content & Learning Resources": {"slug": "content-resources", "icon": "📖", "badge": "Resource"},
    }
    
    # Line parser
    lines = text.splitlines()
    in_section = False
    
    bullet_regex = re.compile(r"^-\s+\[([^\]]+)\]\(([^)]+)\)\s*-\s*(.+)$")
    
    items = []
    
    for line in lines:
        if line.startswith("## "):
            sec_title = line[3:].strip()
            if sec_title in target_sections:
                in_section = True
                current_section = sec_title
                current_desc = ""
            else:
                in_section = False
                current_section = None
            continue
            
        if not in_section:
            continue
            
        m = bullet_regex.match(line.strip())
        if m:
            name, url, desc = m.groups()
            # Clean description of badges
            desc_clean = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", desc).strip()
            
            # Extract github repo path if applicable
            gh_repo = ""
            gh_match = re.search(r"github\.com/([^/]+/[^/]+?)(?:/|$)", url)
            if gh_match:
                gh_repo = gh_match.group(1).rstrip("/")
                
            sec_meta = target_sections[current_section]
            
            items.append({
                "name": name,
                "url": url,
                "description": desc_clean,
                "category": current_section,
                "category_slug": sec_meta["slug"],
                "badge": sec_meta["badge"],
                "icon": sec_meta["icon"],
                "github_repo": gh_repo,
            })
            
    return items, target_sections


def generate_html(items, categories):
    items_json = json.dumps(items, indent=2)
    categories_json = json.dumps(list(categories.keys()))
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Awesome Python Reasoning — Curated Catalog of Executable Thinking Tools</title>
  <meta name="description" content="Curated directory of Python libraries, agent skills, and neurosymbolic tools for structured reasoning and mental models.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg: #090d16;
      --card-bg: rgba(17, 24, 39, 0.7);
      --card-border: rgba(255, 255, 255, 0.08);
      --card-border-hover: rgba(56, 189, 248, 0.4);
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --primary: #38bdf8;
      --primary-glow: rgba(56, 189, 248, 0.2);
      --accent: #818cf8;
      --tag-bg: rgba(255, 255, 255, 0.06);
      --tag-border: rgba(255, 255, 255, 0.12);
      --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      line-height: 1.5;
      background-image: 
        radial-gradient(ellipse 80% 50% at 50% -20%, rgba(56, 189, 248, 0.15), transparent),
        radial-gradient(circle at 10% 20%, rgba(129, 140, 248, 0.08), transparent 40%);
    }}

    header {{
      padding: 3rem 1.5rem 2rem;
      max-width: 1200px;
      margin: 0 auto;
      width: 100%;
      text-align: center;
    }}

    .badge-top {{
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      background: rgba(56, 189, 248, 0.1);
      border: 1px solid rgba(56, 189, 248, 0.25);
      padding: 0.35rem 0.85rem;
      border-radius: 9999px;
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--primary);
      margin-bottom: 1.25rem;
      text-decoration: none;
      transition: all 0.2s ease;
    }}
    .badge-top:hover {{
      background: rgba(56, 189, 248, 0.2);
      border-color: var(--primary);
    }}

    h1 {{
      font-size: clamp(2.2rem, 5vw, 3.4rem);
      font-weight: 800;
      letter-spacing: -0.03em;
      margin-bottom: 1rem;
      background: linear-gradient(135deg, #ffffff 30%, #94a3b8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}

    .subtitle {{
      color: var(--text-muted);
      font-size: 1.15rem;
      max-width: 760px;
      margin: 0 auto 2.5rem;
      font-weight: 400;
    }}

    .controls-container {{
      max-width: 1100px;
      margin: 0 auto 2.5rem;
      padding: 0 1.5rem;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 1.25rem;
    }}

    .search-bar-wrap {{
      position: relative;
      width: 100%;
    }}

    .search-input {{
      width: 100%;
      padding: 1rem 1.25rem 1rem 3.25rem;
      background: rgba(17, 24, 39, 0.85);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      color: #fff;
      font-size: 1rem;
      font-family: inherit;
      backdrop-filter: blur(12px);
      transition: all 0.2s ease;
    }}

    .search-input:focus {{
      outline: none;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px var(--primary-glow);
    }}

    .search-icon {{
      position: absolute;
      left: 1.25rem;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      pointer-events: none;
    }}

    .categories-wrap {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
      justify-content: center;
    }}

    .cat-btn {{
      background: var(--tag-bg);
      border: 1px solid var(--tag-border);
      color: var(--text-muted);
      padding: 0.45rem 0.9rem;
      border-radius: 8px;
      font-size: 0.875rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.2s ease;
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }}

    .cat-btn:hover {{
      background: rgba(255, 255, 255, 0.1);
      color: var(--text);
    }}

    .cat-btn.active {{
      background: var(--primary);
      border-color: var(--primary);
      color: #04101e;
      font-weight: 600;
    }}

    .stats-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.875rem;
      color: var(--text-muted);
      padding: 0 0.5rem;
    }}

    main {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 0 1.5rem 4rem;
      width: 100%;
      flex-grow: 1;
    }}

    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 1.25rem;
    }}

    .card {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      padding: 1.4rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      backdrop-filter: blur(10px);
      transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
      position: relative;
    }}

    .card:hover {{
      transform: translateY(-2px);
      border-color: var(--card-border-hover);
      box-shadow: 0 12px 30px -10px rgba(56, 189, 248, 0.15);
    }}

    .card-top {{
      margin-bottom: 1rem;
    }}

    .card-meta {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.75rem;
    }}

    .card-badge {{
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      font-size: 0.75rem;
      font-weight: 600;
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      background: rgba(56, 189, 248, 0.1);
      color: var(--primary);
      border: 1px solid rgba(56, 189, 248, 0.2);
    }}

    .card-title {{
      font-size: 1.25rem;
      font-weight: 700;
      color: #fff;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      margin-bottom: 0.5rem;
      transition: color 0.15s ease;
    }}

    .card-title:hover {{
      color: var(--primary);
    }}

    .card-desc {{
      color: var(--text-muted);
      font-size: 0.925rem;
      line-height: 1.55;
    }}

    .card-bottom {{
      margin-top: 1.25rem;
      padding-top: 0.85rem;
      border-top: 1px solid rgba(255, 255, 255, 0.05);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}

    .card-actions {{
      display: flex;
      gap: 0.5rem;
    }}

    .action-btn {{
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--card-border);
      color: var(--text-muted);
      padding: 0.35rem 0.65rem;
      border-radius: 6px;
      font-size: 0.775rem;
      text-decoration: none;
      font-weight: 500;
      transition: all 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
    }}

    .action-btn:hover {{
      background: rgba(255, 255, 255, 0.12);
      color: #fff;
      border-color: rgba(255, 255, 255, 0.25);
    }}

    .star-badge {{
      height: 20px;
      vertical-align: middle;
      border-radius: 4px;
    }}

    footer {{
      border-top: 1px solid var(--card-border);
      padding: 2.5rem 1.5rem;
      text-align: center;
      color: var(--text-muted);
      font-size: 0.875rem;
      background: rgba(9, 13, 22, 0.9);
    }}

    .footer-links {{
      display: flex;
      gap: 1.5rem;
      justify-content: center;
      margin-bottom: 1rem;
    }}

    .footer-links a {{
      color: var(--text-muted);
      text-decoration: none;
      transition: color 0.15s ease;
    }}
    .footer-links a:hover {{
      color: var(--primary);
    }}

    .empty-state {{
      grid-column: 1 / -1;
      text-align: center;
      padding: 4rem 1rem;
      color: var(--text-muted);
    }}
  </style>
</head>
<body>

  <header>
    <a href="https://hummbl.io" class="badge-top">
      <span>HUMMBL AI Factory Ecosystem</span> &rarr;
    </a>
    <h1>Awesome Python Reasoning</h1>
    <p class="subtitle">
      A curated, executable directory of Python libraries, agent skills, and neurosymbolic engines for structured thinking, mental models, and machine reasoning.
    </p>
  </header>

  <div class="controls-container">
    <div class="search-bar-wrap">
      <svg class="search-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="11" cy="11" r="8"></circle>
        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
      </svg>
      <input type="text" id="searchInput" class="search-input" placeholder="Search by name, category, or capability (e.g., base120, logic, skills, deepseek)..." autofocus>
    </div>

    <div class="categories-wrap" id="categoryButtons">
      <button class="cat-btn active" data-cat="all">All Tools</button>
      <!-- Generated buttons inserted here -->
    </div>

    <div class="stats-bar">
      <span id="resultsCount">Showing all items</span>
      <span>Live Edge Index &bull; Zero Dependencies</span>
    </div>
  </div>

  <main>
    <div class="grid" id="itemsGrid">
      <!-- Items dynamically rendered here -->
    </div>
  </main>

  <footer>
    <div class="footer-links">
      <a href="https://hummbl.io" target="_blank" rel="noopener">HUMMBL Home</a>
      <a href="https://github.com/hummbl-io/awesome-python-reasoning" target="_blank" rel="noopener">GitHub Repository</a>
      <a href="https://github.com/hummbl-io/awesome-python-reasoning/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contribute a Tool</a>
      <a href="https://freemodels.hummbl.io" target="_blank" rel="noopener">Free Models Directory</a>
      <a href="https://papers.hummbl.io" target="_blank" rel="noopener">HUMMBL Papers</a>
    </div>
    <p>&copy; 2026 HUMMBL. Curated under CC0 1.0 Universal Public Domain Dedication.</p>
  </footer>

  <script>
    const ITEMS = {items_json};
    const CATEGORIES = {categories_json};

    let activeCategory = 'all';
    let searchQuery = '';

    const searchInput = document.getElementById('searchInput');
    const categoryButtonsContainer = document.getElementById('categoryButtons');
    const itemsGrid = document.getElementById('itemsGrid');
    const resultsCount = document.getElementById('resultsCount');

    // Populate category buttons
    CATEGORIES.forEach(cat => {{
      const btn = document.createElement('button');
      btn.className = 'cat-btn';
      btn.dataset.cat = cat;
      btn.textContent = cat;
      categoryButtonsContainer.appendChild(btn);
    }});

    // Handle Category Filter clicks
    categoryButtonsContainer.addEventListener('click', (e) => {{
      const btn = e.target.closest('.cat-btn');
      if (!btn) return;
      
      document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activeCategory = btn.dataset.cat;
      renderItems();
    }});

    // Handle Search input
    searchInput.addEventListener('input', (e) => {{
      searchQuery = e.target.value.toLowerCase().trim();
      renderItems();
    }});

    function renderItems() {{
      const filtered = ITEMS.filter(item => {{
        const matchesCategory = (activeCategory === 'all' || item.category === activeCategory);
        const matchesSearch = !searchQuery || 
          item.name.toLowerCase().includes(searchQuery) ||
          item.description.toLowerCase().includes(searchQuery) ||
          item.category.toLowerCase().includes(searchQuery);
        return matchesCategory && matchesSearch;
      }});

      resultsCount.textContent = `Showing ${{filtered.length}} of ${{ITEMS.length}} tools`;

      if (filtered.length === 0) {{
        itemsGrid.innerHTML = `
          <div class="empty-state">
            <h3>No reasoning tools match your criteria</h3>
            <p>Try modifying your search keywords or switching category filters.</p>
          </div>
        `;
        return;
      }}

      itemsGrid.innerHTML = filtered.map(item => {{
        const ghBadge = item.github_repo 
          ? `<img class="star-badge" src="https://img.shields.io/github/stars/${{item.github_repo}}?style=flat&color=38bdf8&labelColor=090d16" alt="Stars" loading="lazy">`
          : '';

        return `
          <div class="card">
            <div class="card-top">
              <div class="card-meta">
                <span class="card-badge">${{item.icon}} ${{item.badge}}</span>
                ${{ghBadge}}
              </div>
              <a href="${{item.url}}" class="card-title" target="_blank" rel="noopener">
                ${{item.name}}
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                  <polyline points="15 3 21 3 21 9"></polyline>
                  <line x1="10" y1="14" x2="21" y2="3"></line>
                </svg>
              </a>
              <p class="card-desc">${{item.description}}</p>
            </div>
            <div class="card-bottom">
              <span style="font-size: 0.775rem; color: var(--text-muted);">${{item.category}}</span>
              <div class="card-actions">
                <a href="${{item.url}}" class="action-btn" target="_blank" rel="noopener">Visit</a>
              </div>
            </div>
          </div>
        `;
      }}).join('');
    }}

    // Initial render
    renderItems();
  </script>
</body>
</html>
"""
    return html


def main():
    print(f"Reading {README_PATH}...")
    items, categories = parse_readme(README_PATH)
    print(f"Parsed {len(items)} items across {len(categories)} categories.")
    
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    
    # Save structured json
    data_path = PUBLIC_DIR / "items.json"
    data_path.write_text(json.dumps(items, indent=2), encoding="utf-8")
    print(f"Wrote {data_path} ({len(items)} items)")
    
    # Generate HTML
    html_content = generate_html(items, categories)
    index_path = PUBLIC_DIR / "index.html"
    index_path.write_text(html_content, encoding="utf-8")
    print(f"Wrote {index_path} ({len(html_content)} bytes)")


if __name__ == "__main__":
    main()

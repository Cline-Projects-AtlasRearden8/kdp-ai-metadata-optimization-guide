# Chapter 1: Researching Optimal KDP Categories

Your book's categories appear in two places on Amazon: the "Categories" field in your KDP dashboard and the browse nodes that determine where your book appears in Amazon's left-navigation menu. Getting this right is perhaps the single most impactful metadata decision you'll make.

## How KDP Categories Work

Amazon uses a hierarchical category system. When you select categories in KDP, you're actually assigning your book to browse nodes in Amazon's taxonomy. The first two categories you select are the most important — they appear on your book's product page under the "Product Details" section.

## The Category Research Workflow

Follow these steps to find your optimal categories using only free local AI tools.

### Step 1: Identify Your Core Genres

Before using AI, write down 2-3 primary genres your book belongs to. Be specific. Instead of "fiction," write "psychological thriller" or "cozy mystery." Instead of "nonfiction," write "personal finance" or "business startup."

### Step 2: Use Local LLM to Expand Your Genre List

Open your terminal and ensure Ollama is running:

```bash
ollama serve
```

Then pull a capable model (if you haven't already):

```bash
ollama pull llama3.2:3b
```

Now use this prompt to expand your genre list:

```
You are a KDP category research assistant. Given these book genres, expand them into the full hierarchy Amazon uses, and recommend the top 5 most specific browse nodes for each. For each recommendation, provide:
1. The full category path (from broad to specific)
2. The approximate number of books in that category (if known)
3. The estimated competition level (high/medium/low)
4. Whether the category accepts KDP publications

Be thorough and practical. Focus on categories where a new author can realistically rank on page 1 of results.

Book genres: [INSERT YOUR GENRES HERE]
```

Run this with your local LLM:

```bash
ollama run llama3.2:3b "You are a KDP category research assistant. Given these book genres, expand them into the full hierarchy Amazon uses, and recommend the top 5 most specific browse nodes for each..."
```

### Step 3: Validate Categories on Amazon

After receiving the AI's recommendations, visit Amazon and verify each category:

1. Search for books similar to yours
2. Check the "Product Details" section for the "Amazon Best Seller Rank" and category listings
3. Note which categories your top competitors use
4. Look for categories where competitors have Best Seller Rank under 100,000 in that sub-category

### Step 4: Score Each Category

For each potential category, score it on three dimensions (1-5 scale):

| Dimension | What to Look For | Score |
|-----------| :--- | :--- |
| **Relevance** | How closely does the category match your book's content? | |
| **Traffic** | How many readers browse this category? (Look at sales ranks of top books) | |
| **Competition** | How many books are competing in this sub-category? | |

A good target is categories scoring 4+ in relevance and traffic, with medium or low competition.

## Ready-Made Prompt Templates

Here are three prompt templates you can reuse for different books. Save these to a `prompts/` directory.

### Template 1: Fiction Category Research

```
You are a KDP category expert. I'm publishing a [GENRE] novel titled "[TITLE]" about [BRIEF_PLOT_SUMMARY]. 

Please recommend the top 5 most specific Amazon browse nodes for this book. For each:
1. Give the full category path (e.g., "Books > Literature & Fiction > Genre Fiction > Thrillers & Suspense")
2. Estimate the monthly search traffic (if you can determine it from Amazon's structure)
3. Rate competition level: "low" (fewer than 10K books), "medium" (10K-50K), "high" (50K+)
4. Note if this is a "front page" category where appearing on page 1 is realistic for a new author

Be specific and practical. Avoid overly broad categories like "Books > Literature & Fiction."
```

### Template 2: Nonfiction Category Research

```
You are a KDP category expert. I'm publishing a nonfiction book titled "[TITLE]" in the niche of [TOPIC]. The target audience is [DESCRIBE AUDIENCE, e.g., "new entrepreneurs in their first year of business"].

Please recommend the top 5 most specific Amazon browse nodes for this book. For each:
1. Give the full category path
2. Estimate competition level based on number of KDP-published books
3. Rate how realistic it is for a new author to rank on page 1 in this category
4. Indicate if the category is sub-topic specific (better) or very broad (avoid if possible)

Focus on finding niche sub-categories where a new author can gain visibility.
```

### Template 3: Category Cross-Reference

```
I'm considering these two categories for my [GENRE] book:
1. [CATEGORY_A_PATH]
2. [CATEGORY_B_PATH]

Please analyze the trade-offs between these two categories. Consider:
- Relative traffic (which likely has more potential readers)
- Competition level (which has fewer books)
- Realistic ranking potential for a new author without an existing platform
- Whether the categories are too similar (cannibalization risk)

Give a clear recommendation with supporting reasoning.
```

## Common Pitfalls to Avoid

| Pitfall | Why It Hurts | Better Alternative |
|---------|:--- | :--- |
| Choosing overly broad categories | Your book gets lost among thousands of others | Drill down to the most specific relevant sub-category |
| Choosing categories with zero traffic | Even #1 rank won't generate discoverability | Verify at least 100+ books in the category have visible sales ranks |
| Selecting more than 2 categories in KDP | Dilutes the impact of your category choice | Stick with exactly 2 primary categories in KDP; use keywords for additional reach |
| Not checking current competition | Amazon's category structure changes frequently | Always verify categories manually, even if using AI-assisted research |

## Exercise: Your Category Research

Complete this exercise and fill in your results:

1. My book's primary genres: _______________

2. AI-recommended categories (from the prompt above):
   - Category 1: _______________ (competition: ___, traffic estimate: ___)
   - Category 2: _______________ (competition: ___, traffic estimate: ___)
   - Category 3: _______________ (competition: ___, traffic estimate: ___)
   - Category 4: _______________ (competition: ___, traffic estimate: ___)
   - Category 5: _______________ (competition: ___, traffic estimate: ___)

3. My top 2 selected KDP categories (after Amazon validation):
   - Primary: _______________
   - Secondary: _______________

4. Competition verification on Amazon:
   - Primary category Best Seller Rank: _______________
   - Secondary category Best Seller Rank: _______________

5. Final category scores (1-5): Primary ___, Secondary

## Next Steps

Proceed to [Keyword Research](keyword-research.md) for discovering the right readers' search terms.

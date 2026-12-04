# Chapter 2: Keyword Research with Free Local AI

Keywords are the search terms readers type into Amazon when looking for books like yours. While categories determine where your book sits on the shelf, keywords determine whether it shows up when someone searches. This chapter shows you how to research high-impact keywords using only free, local AI tools.

## How Amazon Keywords Work

Amazon allows you to enter 7 backend keywords in KDP. These are not visible to readers on the product page, but they influence Amazon's search algorithm. Additionally, you can include searchable keywords in your title, subtitle, and description (which we'll cover in later chapters).

The difference between backend keywords and visible metadata:
- **Backend keywords** (7 slots): Invisible to readers, used by Amazon's A9 algorithm
- **Title/subtitle**: Visible, high-weight for ranking
- **Description**: Visible, can include natural keyword variation
- **Search terms in the "About the Author" section**: Another opportunity for discoverability

## The Keyword Research Workflow

Follow these steps to find 7-10 high-impact keywords using only your local LLM.

### Step 1: Brainstorm Seed Keywords

Before using AI, write down 10-15 terms that readers might type when looking for your book. Think about:

- Specific features of your book (e.g., "time travel romance," "small-town mystery")
- Reader demographics (e.g., "cozy mystery for stay-at-home moms")
- Problem/solution framing (e.g., "how to start a vegetable garden")
- Popular tropes and themes (e.g., "enemies to lovers," "unreliable narrator")

### Step 2: Use Local LLM to Expand and Score Keywords

Ensure Ollama is running and your model is loaded:

```bash
ollama serve
ollama run llama3.2:3b
```

Now use this prompt to expand your seed keyword list and score each for traffic and competition:

```
You are a KDP keyword research assistant. I'm publishing a [GENRE] book. Here are my seed keywords: [INSERT YOUR SEED KEYWORDS].

For each keyword, please provide:
1. Monthly search volume estimate (based on Amazon's search behavior)
2. Competition level: "low" (fewer than 3K books ranking for this term), "medium" (3K-10K), "high" (10K+)
3. Relevance score 1-10 (how well does this keyword match the book's actual content?)
4. Suggested 3-5 related long-tail variations (e.g., if "romance" is a keyword, variations might include "romance series," "romance with happy ending," etc.)

Prioritize keywords with low-medium competition and high relevance. Return the top 10 keywords ranked by your recommended priority.
```

Run this with your local LLM:

```bash
ollama run llama3.2:3b "You are a KDP keyword research assistant. I'm publishing a [GENRE] book. Here are my seed keywords: [INSERT YOUR SEED KEYWORDS]. For each keyword, provide monthly search volume estimate, competition level, relevance score 1-10, and 3-5 related long-tail variations. Prioritize low-medium competition and high relevance. Return the top 10 keywords ranked by priority."
```

### Step 3: Validate Keywords on Amazon

After receiving the AI's recommendations, validate each keyword on Amazon:

1. Open Amazon in a private/incognito window
2. Type each keyword into the search bar
3. Observe the autocomplete suggestions (what Amazon suggests shows popular related searches)
4. Check the first page of results: how many books have the keyword in their title/subtitle?
5. Note the Best Seller Rank of the #1 result — if it's under 50,000, the keyword has active traffic

### Step 4: Select Your 7 Backend Keywords

From the AI's ranked list, choose your 7 KDP backend keywords. Follow these guidelines:

- **Priority order**: Place your most important keywords in the first 3 slots
- **Variety**: Mix specific terms with broader theme keywords
- **No duplicates**: Each of the 7 slots should be unique
- **Include 1-2 long-tail phrases** (2-3 word combinations) for specificity
- **Avoid**: Single-word terms that are extremely competitive (unless they're core to your book)

### Step 5: Document Your Keywords

Fill in this worksheet (save as `keywords-worksheet.md` or similar):

| Slot | Keyword | Competition | Relevance | Long-Tail Variations |
|------|---------|-------------|-----------|----------------------|
| 1 | _______________ | _________ | _________ | ___________________ |
| 2 | _______________ | _________ | _________ | ___________________ |
| 3 | _______________ | _________ | _________ | ___________________ |
| 4 | _______________ | _________ | _________ | ___________________ |
| 5 | _______________ | _________ | _________ | ___________________ |
| 6 | _______________ | _________ | _________ | ___________________ |
| 7 | _______________ | _________ | _________ | ___________________ |

## Ready-Made Prompt Templates

Save these to your `prompts/` directory for reuse with different books.

### Template 1: Keyword Expansion

```
You are a KDP keyword research assistant. I'm publishing a [GENRE] book titled "[TITLE]" about [BRIEF_DESCRIPTION].

Here are my seed keywords: [INSERT SEED KEYWORDS].

Please expand this list into 15-20 keywords with the following columns:
- Keyword phrase
- Competition level: low/medium/high (based on number of KDP books ranking for this term)
- Relevance: 1-10 scale (how well does this match the book's actual content and theme?)
- Monthly search potential: estimate based on Amazon autocomplete frequency
- Long-tail variation 1, 2, 3

Return the data as a markdown table. Prioritize keywords where competition is "low" or "medium" and relevance is 8+.

Also suggest which 7 would make the best KDP backend keywords, and explain your reasoning.
```

### Template 2: Backend Keyword Selection

```
I have a list of 20 potential KDP backend keywords ranked by relevance and competition:
[INSERT YOUR 20 KEYWORDS WITH RANKINGS AND SCORES]

Please select the optimal 7 backend keywords for KDP. Consider:
1. Search volume potential (which terms readers actually type)
2. Competition feasibility (which terms where a new author can rank)
3. Theme coverage (do the 7 keywords collectively cover the book's main themes without excessive overlap)
4. Placement strategy (which should go in slots 1-3 vs 4-7)

Return the 7 selected keywords in a markdown table with their recommended slot position and a brief justification for each placement.
```

### Template 3: Long-Tail Keyword Discovery

```
My book is a [GENRE] about [CORE_THEME]. I want to target readers who search for specific sub-topics.

Please generate 10 long-tail keyword phrases (3-5 words each) that readers might use when looking for this type of book. For each, explain:
1. Who this keyword targets (reader type or intent)
2. Why it's a good opportunity (lower competition than broad terms)
3. How it complements the core keywords

Format as a markdown table with columns: Keyphrase, Target Reader, Opportunity Reason.
```

## Common Pitfalls to Avoid

| Pitfall | Why It Hurts | Better Alternative |
|---------|:--- | :--- |
| Stuffing all 7 backend keywords with broad terms | Amazon may ignore all of them or rank you for irrelevant searches | Mix 1-2 broad terms with 5-6 specific long-tail phrases |
| Choosing keywords without checking competition | You might select terms where established authors dominate page 1 | Always validate on Amazon: check autocomplete, first page results, and sales ranks |
| Ignoring long-tail keywords (3+ words) | Long-tails have less traffic but much higher conversion rate | Include at least 3 long-tail phrases among your 7 backend keywords |
| Changing backend keywords frequently without testing | Makes it hard to track what's working and what isn't | Set a review schedule (every 3-6 months or when sales shift) |

## Exercise: Your Keyword Research

Complete this exercise and fill in your results:

1. My book's seed keywords: _______________________________________________

2. AI-recommended keywords (top 15-20 from the prompt above):
   - [Keyword 1]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 2]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 3]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 4]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 5]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 6]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 7]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 8]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 9]: Competition ___, Relevance ___, Search potential ____
   - [Keyword 10]: Competition ___, Relevance ___, Search potential ___

3. My selected 7 KDP backend keywords (in priority order):
   - Slot 1: _______________
   - Slot 2: _______________
   - Slot 3: _______________
   - Slot 4: _______________
   - Slot 5: _______________
   - Slot 6: _______________
   - Slot 7: _______________

4. Amazon validation results for my top 3 keywords:
   - Keyword 1: Autocomplete yes/no, #1 BSR ________
   - Keyword 2: Autocomplete yes/no, #1 BSR ________
   - Keyword 3: Autocomplete yes/no, #1 BSR ________

5. Long-tail variations I'll also use:
   - _______________ (targets: _______________)
   - _______________ (targets: _______________)
   - _______________ (targets: _______________)

---
*Tip: Re-run keyword research every 3-6 months or if you notice a significant shift in your sales. Reader search behavior changes, and new trends emerge regularly.*

# Chapter 3: Prompt Engineering for Local LLMs

The difference between an average AI output and a great one often comes down to the prompt. This chapter gives you ready-to-use prompt templates and teaches you how to adapt them for your specific KDP needs. All prompts in this guide are designed to work with local LLMs running via Ollama (Llama 3.2, Mistral, Phi-3, and similar models).

## Prompt Engineering Basics for KDP

Before using the templates, understand these three principles that make prompts work better with local LLMs:

### 1. Context is Everything

Local LLMs perform better when given clear role assignments and context. Always start your prompts with a role definition:

> "You are a KDP category expert with 10 years of experience helping indie authors optimize their metadata..."

vs.

> "Please help me with KDP categories."

The first version gives the model a persona and domain knowledge context, leading to far better results.

### 2. Structure Outputs You Can Parse

Local LLMs respond well to structured output requests. Ask for markdown tables, JSON, or specific formats you can copy-paste directly:

> "Return the data as a markdown table with columns: Category, Competition, Traffic Estimate. Include exactly 5 rows."

vs.

> "Give me some category suggestions."

The structured request gives you immediately usable output.

### 3. Iterate Locally, No Cost

One of the biggest advantages of local AI: you can iterate freely. Don't like the output? Tweak the prompt and run it again. Zero cost per attempt means you can refine until it's perfect.

## Ready-Made Prompt Templates

Save all of these to your `prompts/` directory. Each template is designed to work with any local LLM via Ollama.

### Prompt Template 1: Category Research (Fiction)

```
ROLE: You are a KDP category expert with 10 years of experience helping indie authors optimize their metadata for maximum discoverability.

TASK: Given a book's genre and description, recommend the top 5 most specific Amazon browse nodes.

BOOK DETAILS:
- Genre: [GENRE]
- Title: [TITLE]
- Brief description: [ONE_SENTENCE_PLOT_SUMMARY]
- Target audience: [WHO_READERS_ARE, e.g., "women 30-50 who enjoy emotional family sagas"]

REQUIREMENTS:
1. Recommend exactly 5 browse nodes, ranked by priority
2. For each, provide the full category path (e.g., "Books > Literature & Fiction > Genre Fiction > Thrillers & Suspense")
3. Rate competition level: "low" (fewer than 10K KDP books), "medium" (10K-50K), "high" (50K+)
4. Estimate monthly traffic potential: "very high" (page 1 gets regular sales), "high", "medium", "low"
5. Note "page 1 realistic for new author: yes/no" for each category
6. Avoid any category broader than "Books > [GENRE] > [SUB-GENRE]"

OUTPUT FORMAT: Markdown table with columns: Priority, Category Path, Competition, Traffic, Page 1 Realistic

EXAMPLE OUTPUT:
| Priority | Category Path | Competition | Traffic | Page 1 Realistic |
|----------|---------------|-------------|---------|------------------|
| 1 | Books > Literature & Fiction > Genre Fiction > Thrillers & Suspense | medium | high | yes |
| 2 | Books > Comics & Graphic Novels > Manga > Fantasy | low | medium | yes |

Now recommend categories for my book:
```

### Prompt Template 2: Category Research (Nonfiction)

```
ROLE: You are a KDP nonfiction category specialist. Your expertise includes both Amazon's browse node structure and niche market analysis.

TASK: Recommend the top 5 most specific Amazon browse nodes for a nonfiction book.

BOOK DETAILS:
- Topic: [MAIN_TOPIC, e.g., "personal finance for beginners"]
- Title: [TITLE]
- Target audience: [WHO_READERS_ARE, e.g., "millennials struggling with student loan debt"]
- Book's unique angle: [WHAT_MAKES_YOUR_BOOK_DIFFERENT, e.g., "includes printable budget worksheets"]
- Author's platform size: [e.g., "substack newsletter of 2K subscribers", or "no existing platform"]

REQUIREMENTS:
1. Recommend exactly 5 browse nodes, ranked by priority for a new author
2. For each, provide the full category path
3. Rate competition level: "low" (fewer than 5K KDP books in sub-category), "medium" (5K-20K), "high" (20K+)
4. Indicate "realistic for new author without platform: yes/no"
5. Prioritize sub-topic specific categories over broad general ones
6. Flag any category where the top 3 competitors have BSR under 10,000

OUTPUT FORMAT: Markdown table with columns: Priority, Category Path, Competition, Realistic for New Author

Now recommend categories for my book:
```

### Prompt Template 3: Keyword Expansion

```
ROLE: You are a KDP keyword research specialist. Your understanding of Amazon's search algorithm and KDP backend keyword optimization is comprehensive.

TASK: Expand a given list of seed keywords into a comprehensive keyword research table.

SEED KEYWORDS: [INSERT YOUR 10-15 SEED KEYWORDS]

REQUIREMENTS:
1. Generate 20-25 total keywords including the original seeds
2. For each keyword, provide:
   - Keyword phrase
   - Competition level: low/medium/high
   - Relevance score: 1-10 (how well does this match the book's core theme?)
   - Search potential: "very high" (many readers type this), "high", "medium", "low"
   - 2 long-tail variations (3-5 word phrases)
3. Rank all 25 keywords by recommended priority (considering both relevance AND competition)
4. Select the optimal 7 for KDP backend keywords and explain your selection logic
5. Identify 3 "avoid" keywords that are too competitive or irrelevant

OUTPUT FORMAT: Markdown table with columns: Keyword, Competition, Relevance 1-10, Search Potential, Long-Tail V1, Long-Tail V2

OPTIMAL 7 BACKEND KEYWORDS (with slot recommendations and justification):
[TABLE OR LIST]

AVOID THESE KEYWORDS AND WHY:
[LIST WITH EXPLANATIONS]

Now expand my seed keywords:
```

### Prompt Template 4: Book Description Generation

```
ROLE: You are a copywriter specializing in Amazon book descriptions that convert browsers to buyers. You write in a warm, engaging style that highlights the book's best features without hype.

TASK: Generate a compelling book description based on the provided details.

BOOK DETAILS:
- Title: [TITLE]
- Genre: [GENRE]
- Main conflict/premise: [2-3 SENTENCES ABOUT THE CORE CONFLICT OR WHAT THE BOOK IS ABOUT]
- Target reader: [WHO THE BOOK IS FOR]
- Key selling points: [3-4 BULLET POINTS ABOUT WHAT MAKES THE BOOK APPEALING, e.g., "twist ending," "spicy romance," "practical step-by-step guidance"]
- Tone: [e.g., "humorous," "serious," "hopeful," "mysterious"]

REQUIREMENTS:
1. Write 150-200 words maximum (Amazon displays only the first portion without "Read more" expansion)
2. Include the main hook in the first 2 sentences
3. End with a call-to-action or emotional resonance line
4. Do NOT include the word "ASIN" or any Amazon-specific internal identifiers
5. Use the target tone throughout
6. Do NOT reveal major spoilers in the first 100 words

OUTPUT FORMAT: Plain text description only (no markdown, no formatting labels)

Optional: Also provide a 25-word "short description" for use in certain KDP promotional fields.

Now write a description for my book:
```

### Prompt Template 5: A/B Description Testing

```
ROLE: You are a conversion rate optimization expert testing book descriptions for Amazon KDP.

TASK: Generate two different description variants for A/B testing.

BOOK DETAILS (same as Prompt Template 4):
- Title: [TITLE]
- Genre: [GENRE]
- Main conflict/premise: [2-3 SENTENCES]
- Target reader: [WHO THE BOOK IS FOR]
- Key selling points: [3-4 BULLET POINTS]
- Tone: [e.g., "humorous," "serious," "hopeful," "mysterious"]

REQUIREMENTS:
1. Generate Variant A: A description emphasizing [SPECIFIC_ANGLE, e.g., "the emotional journey"] 
2. Generate Variant B: A description emphasizing [DIFFERENT_ANGLE, e.g., "the plot twist/ending"]
3. Both variants should be 150-200 words
4. Both should use the same tone
5. Both should include the same key selling points
6. Format as a markdown table with columns: Variant A, Variant B
7. Add a brief analysis of the different approach each takes

OUTPUT FORMAT:
| Variant A | Variant B |
|-----------|-----------|
[description text split across columns]

Analysis of the different approaches:
[brief analysis]

Now generate A/B test descriptions for my book:
```

## Prompt Customization Framework

Each template above follows a fill-in-the-blank pattern. To adapt any template for your book:

1. **Replace the bracketed placeholders** ([LIKE_THIS]) with your book-specific information
2. **Adjust the competition thresholds** if your local LLM's estimates don't match your Amazon verification
3. **Add or remove requirements** based on what output format you need
4. **Test iteratively**: Run the prompt, check the output, refine the prompt

## Local LLM Model Recommendations

Not all local models are equal for KDP tasks. Here's what works well:

| Model Size | Best For | approximate VRAM needed |
|------------|----------|-------------------------|
| Llama 3.2 3B | Keyword research, category analysis, prompt templates | 4GB |
| Llama 3.2 3B Instruct | Description writing, A/B testing, structured output | 4GB |
| Mistral 7B Instruct | Complex analysis, multi-step reasoning | 8GB |
| Phi-3 Mini | Quick iterations, simple prompts | 3GB |
| Llama 3.1 8B Instruct | Best all-around quality, more nuanced output | 10GB |

**Practical tip**: If you have 8GB RAM or more, start with Llama 3.2 3B or Mistral 7B. If you have 4-8GB, Llama 3.2 3B will handle most prompts adequately.

## Verifying Prompt Outputs

Always verify AI outputs before using them:

1. **Check for accuracy**: Does the category path actually exist on Amazon? Does the competition level match what you see?
2. **Check for relevance**: Do the keywords actually relate to your book, or is the AI hallucinating connections?
3. **Check the format**: Can you copy-paste the output directly, or do you need to reformatting?
4. **Run multiple iterations**: If the first output isn't perfect, tweak the prompt and run again. Local AI is free to iterate.

## Exercise: Test a Prompt Now

Ready to test your first prompt? Make sure Ollama is running, then:

```bash
ollama serve
ollama run llama3.2:3b
```

Copy Prompt Template 1 (Fiction Category Research) from above, replace the placeholders with your book's information, and run:

```bash
ollama run llama3.2:3b "YOUR_PROMPT_HERE"
```

Fill in the results:

My book's categories:
1. _______________
2. _______________
3. _______________
4. _______________
5. _______________

---
*Tip: Keep a `prompts/` directory in your project with your customized templates. Over time, you'll build a personal library of prompts that produce the best results for your specific genres and topics.*

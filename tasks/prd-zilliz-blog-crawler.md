# PRD: Zilliz Blog Crawler

## Introduction

A Python CLI tool that performs a one-time bulk crawl of all blog articles on [zilliz.com/blog](https://zilliz.com/blog) and converts each article into a clean Markdown file. The blog contains ~760 articles across 76 paginated pages. The tool should be configurable for rate limiting and concurrency, and output one `.md` file per article into a local directory.

## Goals

- Crawl all ~760 blog articles from https://zilliz.com/blog (all 76 pages)
- Convert each article's title and body content into clean Markdown
- Save each article as an individual `.md` file in an output directory
- Provide CLI flags for configurable delay and concurrency
- Handle errors gracefully (retry failed requests, log failures)

## User Stories

### US-001: Discover all blog article URLs
**Description:** As a user, I want the crawler to automatically discover all blog post URLs across all paginated listing pages so that no articles are missed.

**Acceptance Criteria:**
- [ ] Crawler fetches the blog listing page and detects total page count
- [ ] Iterates through all paginated pages to collect every article URL
- [ ] Outputs total number of discovered article URLs to the console
- [ ] Handles pagination edge cases (empty pages, last page)

### US-002: Fetch and parse a single blog article
**Description:** As a user, I want each blog article page fetched and its main content extracted so that I get clean readable text without nav, footer, or sidebar clutter.

**Acceptance Criteria:**
- [ ] Fetches individual article page HTML
- [ ] Extracts the article title
- [ ] Extracts the main article body content (excluding navigation, sidebar, footer, ads)
- [ ] Preserves headings, paragraphs, lists, code blocks, bold/italic formatting
- [ ] Converts extracted HTML content to clean Markdown

### US-003: Save articles as Markdown files
**Description:** As a user, I want each article saved as a separate `.md` file with a filename derived from the URL slug so that files are easy to find and organize.

**Acceptance Criteria:**
- [ ] Each article saved as `<url-slug>.md` in the output directory (e.g., `zilliz-global-cluster.md`)
- [ ] Output directory is created automatically if it doesn't exist
- [ ] Output directory defaults to `./output` but is configurable via CLI flag
- [ ] Files are UTF-8 encoded
- [ ] Article title is the first `# Heading` in the Markdown file

### US-004: Configure rate limiting and concurrency
**Description:** As a user, I want to control the crawl speed via CLI flags so that I can balance speed vs. politeness.

**Acceptance Criteria:**
- [ ] `--delay` flag sets seconds between requests (default: 1.0)
- [ ] `--concurrency` flag sets max concurrent requests (default: 3)
- [ ] Defaults are polite enough to avoid getting blocked
- [ ] Values are validated (delay >= 0, concurrency >= 1)

### US-005: Handle errors and report progress
**Description:** As a user, I want the crawler to handle failures gracefully and show progress so that I know what's happening and can re-run for failures.

**Acceptance Criteria:**
- [ ] Retries failed HTTP requests up to 3 times with exponential backoff
- [ ] Logs failed URLs to a `failed.log` file in the output directory
- [ ] Prints progress to console (e.g., `[142/760] Crawling: article-slug...`)
- [ ] Prints summary on completion (total, succeeded, failed)
- [ ] Non-zero exit code if any articles failed

## Functional Requirements

- FR-1: The CLI entry point is a Python script runnable via `python crawl.py` (or similar)
- FR-2: The crawler must discover all article URLs by paginating through `https://zilliz.com/blog?page=N` (or however pagination works on the site)
- FR-3: For each article URL, fetch the page and extract the main content area (title + body)
- FR-4: Convert extracted HTML to Markdown using a library like `markdownify` or `html2text`
- FR-5: Save each article as `<slug>.md` in the output directory
- FR-6: Provide the following CLI flags:
  - `--output-dir` (default: `./output`) — where to save markdown files
  - `--delay` (default: `1.0`) — seconds between requests
  - `--concurrency` (default: `3`) — max concurrent requests
- FR-7: Skip articles that already exist in the output directory (to support resuming interrupted crawls)
- FR-8: Log all failed URLs to `<output-dir>/failed.log` with the error reason

## Non-Goals

- No recurring/scheduled crawling — this is a one-time export tool
- No metadata extraction (author, date, tags) or frontmatter generation
- No image downloading — images will remain as remote URLs in the Markdown
- No database or structured data storage
- No web UI or API server
- No support for crawling non-blog pages on zilliz.com

## Technical Considerations

- **Python 3.10+** as the runtime
- Use `httpx` or `aiohttp` for async HTTP requests to support concurrency
- Use `beautifulsoup4` for HTML parsing and content extraction
- Use `markdownify` or `html2text` for HTML-to-Markdown conversion
- Use `argparse` or `click` for CLI argument parsing
- The blog may use client-side rendering for some content — if simple HTTP fetching doesn't capture article content, fall back to inspecting API endpoints or network requests that the page makes
- Respect `robots.txt` by default

## Success Metrics

- All discoverable blog articles are saved as individual Markdown files
- Markdown files are clean and readable (no HTML artifacts, no nav/footer content)
- Crawl completes without manual intervention
- Failed articles (if any) are logged and can be retried

## Open Questions

- Does the blog listing use standard query-param pagination (`?page=N`) or infinite scroll / API-based loading?
- Is the article body rendered server-side in the HTML, or is it loaded via a client-side API call?
- Are there any articles behind authentication or gating?

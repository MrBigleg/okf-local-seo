---
type: Concept
title: "Search Console MCP Server"
description: "A Search Console MCP Server is a Model Context Protocol bridge that exposes Google Search Console API methods as tools to LLM agents, allowing them to query site analytics, inspect indexing status, and manage sitemaps."
tags: [concept, mcp, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-search-console-api-and-mcp-setup
    resource: /references/google-search-console-api-and-mcp-setup.md
    title: "google-search-console-api-and-mcp-setup"
  - id: google-search-console
    resource: /references/google-search-console.md
    title: "Google Search Console"
  - id: claude-code-gsc-seo-reporting
    resource: /references/claude-code-gsc-seo-reporting.md
    title: "claude-code-gsc-seo-reporting"
---

# Search Console MCP Server

## Definition

A **Search Console MCP Server** is a Model Context Protocol (MCP) compliant bridge that exposes Google Search Console API methods as tools to LLM agents (such as Claude), allowing them to query site analytics, inspect indexing status, and manage sitemaps.

## How It Works

The MCP server acts as an intermediary running locally or in a container. It:
1.  Loads credentials (typically a Google Cloud Service Account JSON key).
2.  Exposes standard JSON-RPC tools to the LLM client (e.g., `inspect_url`, `query_performance`, `list_sitemaps`).
3.  Translates natural language agent prompts into structured Search Console API requests.
4.  Returns formatted data payloads (e.g., search queries, impressions, click rates) directly back into the LLM's context window.

## Why It Matters

Instead of requiring humans to log into GSC, apply filters, export CSVs, and paste them into chat consoles, a Search Console MCP server allows coding and auditing agents to inspect search console data in real-time. This is critical for building automated site health checks, programmatic keyword opportunity scanners, and custom on-demand SEO reports.

## Examples

-   **`ahonn/mcp-server-gsc`**: A Node.js/TypeScript MCP server that facilitates bulk performance queries and "Quick Wins" detection.
-   **`AminForou/mcp-gsc`**: A Python-based server with a large suite of tools (19+) supporting Service Account and OAuth connections.

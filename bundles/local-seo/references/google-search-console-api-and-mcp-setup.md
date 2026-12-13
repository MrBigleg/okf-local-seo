---
type: Reference
title: "Google Search Console API and MCP Setup"
description: "Developer-level details for programmatically connecting websites to Google Search Console, covering the Search Console API and Google Site Verification API and setup configurations for community MCP servers that let AI agents query GSC properties."
resource: https://developers.google.com/search/apis/indexing-api/v3/getting-started
publisher: "External publisher"
published: "2026-07-09"
accessed: 2026-07-09
confidence: high
scope: "Primary source summary for Google Search Console API and MCP Setup."
tags: [reference, google-search-console, mcp, seo, source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-search-console-api-and-mcp-setup
    resource: https://developers.google.com/search/apis/indexing-api/v3/getting-started
    title: "Google Search Console API and MCP Setup"
---

# Google Search Console API and MCP Setup

## Summary

This source outlines developer-level technical details for programmatically connecting websites/domains to Google Search Console (GSC). It defines the distinct APIs required (Search Console API and Google Site Verification API) and provides setup configurations for community Model Context Protocol (MCP) servers allowing AI agents to directly query GSC properties.

## Key Claims

- Google Search Console API and Google Site Verification API must be used in tandem to automate site registration and ownership verification.
- Search Console API's `sites.add` endpoint adds a property to an account but does not perform the validation of ownership.
- Site Verification API (`webResource.getToken` and `webResource.insert`) must be used to request verification tokens (HTML tag, HTML file, or DNS TXT record) and confirm ownership.
- AI assistants can connect directly to GSC using Model Context Protocol (MCP) servers such as `mcp-server-gsc` or `mcp-gsc` via a Google Cloud Service Account with "Full" or "Owner" permissions.

## Entities Mentioned

- [Google Search Console](/references/google-search-console.md) — Google's search presence and index monitoring tool.
- Google Cloud Platform — Hosting and credentials infrastructure for enabling Search Console APIs.
- Claude Desktop — Client application configured to load GSC tools via MCP.
- ahonn — Developer of the TypeScript GSC MCP server (`mcp-server-gsc`).
- AminForou — Developer of the Python GSC MCP server (`mcp-gsc`).

## Concepts Introduced

- [Google Site Verification API](/seo/google-site-verification-api.md) — Programmatic verification of website/domain ownership.
- [Search Console MCP Server](/seo/search-console-mcp-server.md) — Standardized bridge connecting Search Console APIs to AI assistants using the Model Context Protocol.

## Notes

- Desktop clients like Claude Desktop do not inherit shell path variables; absolute paths for tools (`npx`, `python`) and key files (`credentials.json`) must be specified in the `claude_desktop_config.json`.

---
name: confluence-editing
description: Edits an existing Confluence page without damaging macros, panels, or inline comments. Use before any change to a Confluence page.
---

# Confluence editing

- **Change confined to one heading:** use `confluence_update_page_section` with `content_format="storage"`. It replaces only that section, and leaves macros, panels and inline comments elsewhere intact.
- **Change that spans several sections:** use the full-body `confluence_update_page`.
- Either way, re-fetch the page version right before you save, and re-fetch the page after you save to check the result.
- The section tool is a deferred MCP tool. Load its schema with ToolSearch first.

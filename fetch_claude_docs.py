#!/usr/bin/env python3
"""
Script to fetch Claude documentation and organize it in the repository.
This script downloads documentation from docs.claude.com and saves it in the claude-docs folder.
"""

import os
import sys
import time
import requests
from pathlib import Path
from urllib.parse import urlparse

# Base URL for Claude documentation
BASE_URL = "https://docs.claude.com/en/docs"

# Documentation structure: (url_path, local_path)
DOCS_TO_FETCH = [
    # Agent Skills
    ("agents-and-tools/agent-skills/overview.md", "agents-and-tools/agent-skills/overview.md"),
    ("agents-and-tools/agent-skills/best-practices.md", "agents-and-tools/agent-skills/best-practices.md"),
    ("agents-and-tools/agent-skills/creating-skills.md", "agents-and-tools/agent-skills/creating-skills.md"),
    ("agents-and-tools/agent-skills/skill-structure.md", "agents-and-tools/agent-skills/skill-structure.md"),
    ("agents-and-tools/agent-skills/testing-skills.md", "agents-and-tools/agent-skills/testing-skills.md"),
    ("agents-and-tools/agent-skills/publishing-skills.md", "agents-and-tools/agent-skills/publishing-skills.md"),

    # Agents and Tools Overview
    ("agents-and-tools/overview.md", "agents-and-tools/overview.md"),
    ("agents-and-tools/agents.md", "agents-and-tools/agents.md"),
    ("agents-and-tools/tools.md", "agents-and-tools/tools.md"),

    # MCP Servers
    ("mcp-servers/overview.md", "mcp-servers/overview.md"),
    ("mcp-servers/getting-started.md", "mcp-servers/getting-started.md"),
    ("mcp-servers/creating-servers.md", "mcp-servers/creating-servers.md"),
    ("mcp-servers/available-servers.md", "mcp-servers/available-servers.md"),
    ("mcp-servers/configuration.md", "mcp-servers/configuration.md"),

    # Claude Code
    ("claude-code/overview.md", "claude-code/overview.md"),
    ("claude-code/getting-started.md", "claude-code/getting-started.md"),
    ("claude-code/features.md", "claude-code/features.md"),
    ("claude-code/configuration.md", "claude-code/configuration.md"),
    ("claude-code/hooks.md", "claude-code/hooks.md"),
    ("claude-code/slash-commands.md", "claude-code/slash-commands.md"),
    ("claude-code/mcp-integration.md", "claude-code/mcp-integration.md"),
]

def fetch_doc(url_path, local_path, base_dir="claude-docs", retry_count=3):
    """
    Fetch a documentation file and save it locally.

    Args:
        url_path: Path relative to BASE_URL
        local_path: Local path relative to base_dir
        base_dir: Base directory for saving docs
        retry_count: Number of retries for failed requests
    """
    full_url = f"{BASE_URL}/{url_path}"
    full_local_path = Path(base_dir) / local_path

    # Create directory if it doesn't exist
    full_local_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Fetching: {full_url}")

    for attempt in range(retry_count):
        try:
            response = requests.get(full_url, timeout=10)

            if response.status_code == 200:
                # Save the content
                with open(full_local_path, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                print(f"  ✓ Saved to: {full_local_path}")
                return True
            elif response.status_code == 404:
                print(f"  ✗ Not found (404): {full_url}")
                return False
            else:
                print(f"  ✗ Error {response.status_code}: {full_url}")
                if attempt < retry_count - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                    print(f"  Retrying... (attempt {attempt + 2}/{retry_count})")
        except requests.exceptions.RequestException as e:
            print(f"  ✗ Request failed: {e}")
            if attempt < retry_count - 1:
                time.sleep(2 ** attempt)
                print(f"  Retrying... (attempt {attempt + 2}/{retry_count})")

    return False

def create_index(base_dir="claude-docs"):
    """Create an index/README file for the documentation."""
    index_content = """# Claude Documentation

This directory contains imported documentation from [docs.claude.com](https://docs.claude.com).

## Contents

### Agents and Tools
- [Overview](agents-and-tools/overview.md)
- [Agents](agents-and-tools/agents.md)
- [Tools](agents-and-tools/tools.md)

#### Agent Skills
- [Overview](agents-and-tools/agent-skills/overview.md)
- [Best Practices](agents-and-tools/agent-skills/best-practices.md)
- [Creating Skills](agents-and-tools/agent-skills/creating-skills.md)
- [Skill Structure](agents-and-tools/agent-skills/skill-structure.md)
- [Testing Skills](agents-and-tools/agent-skills/testing-skills.md)
- [Publishing Skills](agents-and-tools/agent-skills/publishing-skills.md)

### MCP Servers
- [Overview](mcp-servers/overview.md)
- [Getting Started](mcp-servers/getting-started.md)
- [Creating Servers](mcp-servers/creating-servers.md)
- [Available Servers](mcp-servers/available-servers.md)
- [Configuration](mcp-servers/configuration.md)

### Claude Code
- [Overview](claude-code/overview.md)
- [Getting Started](claude-code/getting-started.md)
- [Features](claude-code/features.md)
- [Configuration](claude-code/configuration.md)
- [Hooks](claude-code/hooks.md)
- [Slash Commands](claude-code/slash-commands.md)
- [MCP Integration](claude-code/mcp-integration.md)

## Last Updated
This documentation was last fetched on: {date}

## Updating
To update this documentation, run:
```bash
python3 fetch_claude_docs.py
```
"""

    from datetime import datetime
    index_content = index_content.format(date=datetime.now().strftime("%Y-%m-%d"))

    index_path = Path(base_dir) / "README.md"
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(index_content)
    print(f"\n✓ Created index: {index_path}")

def main():
    """Main function to fetch all documentation."""
    print("=" * 60)
    print("Claude Documentation Fetcher")
    print("=" * 60)
    print()

    success_count = 0
    fail_count = 0

    for url_path, local_path in DOCS_TO_FETCH:
        if fetch_doc(url_path, local_path):
            success_count += 1
        else:
            fail_count += 1
        time.sleep(0.5)  # Be nice to the server

    print()
    print("=" * 60)
    print(f"Fetch complete: {success_count} succeeded, {fail_count} failed")
    print("=" * 60)

    # Create index file
    create_index()

    if fail_count > 0:
        print(f"\n⚠️  {fail_count} files could not be fetched.")
        print("These may not exist in the documentation yet.")

    return 0 if fail_count == 0 else 1

if __name__ == "__main__":
    sys.exit(main())

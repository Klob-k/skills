# Claude Documentation Import Guide

This guide helps you import Claude documentation into this repository.

## Status

The repository structure has been set up in the `claude-docs/` folder with the following organization:

```
claude-docs/
├── README.md                    # Index of all documentation
├── agents-and-tools/
│   ├── agent-skills/
│   ├── overview.md
│   ├── agents.md
│   └── tools.md
├── mcp-servers/
│   ├── overview.md
│   ├── getting-started.md
│   ├── creating-servers.md
│   ├── available-servers.md
│   └── configuration.md
└── claude-code/
    ├── overview.md
    ├── getting-started.md
    ├── features.md
    ├── configuration.md
    ├── hooks.md
    ├── slash-commands.md
    └── mcp-integration.md
```

## Import Methods

Due to network restrictions preventing automated fetching, here are alternative methods to import the documentation:

### Method 1: Manual Browser Copy-Paste (Recommended)

1. Open the documentation URL in your browser
2. If it's a GitHub repository, view the raw markdown file
3. Copy the content
4. Use the import helper:

```bash
./import_doc.sh <url>
```

Then paste the content when prompted.

### Method 2: Direct File Creation

If you prefer, copy the content directly from your browser and save it to the appropriate location:

1. Navigate to the documentation page in your browser
2. Copy the markdown content
3. Save it to the corresponding file in `claude-docs/`

### Method 3: Clone from Source (If Available)

If Claude documentation is available as a Git repository, you can clone it:

```bash
# Example (adjust URL as needed):
git clone <claude-docs-repo-url> temp-docs
cp -r temp-docs/relevant-path/* claude-docs/
rm -rf temp-docs
```

### Method 4: Use Curl from Your Local Machine

If you can access docs.claude.com from your local machine (outside this environment), you can fetch the docs:

```bash
# Run this on your local machine:
curl -o overview.md https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview.md

# Then copy the file into the repository
```

## Documentation URLs to Import

### Agent Skills
- https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview.md
- https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices.md
- https://docs.claude.com/en/docs/agents-and-tools/agent-skills/creating-skills.md
- https://docs.claude.com/en/docs/agents-and-tools/agent-skills/skill-structure.md
- https://docs.claude.com/en/docs/agents-and-tools/agent-skills/testing-skills.md
- https://docs.claude.com/en/docs/agents-and-tools/agent-skills/publishing-skills.md

### Agents and Tools
- https://docs.claude.com/en/docs/agents-and-tools/overview.md
- https://docs.claude.com/en/docs/agents-and-tools/agents.md
- https://docs.claude.com/en/docs/agents-and-tools/tools.md

### MCP Servers
- https://docs.claude.com/en/docs/mcp-servers/overview.md
- https://docs.claude.com/en/docs/mcp-servers/getting-started.md
- https://docs.claude.com/en/docs/mcp-servers/creating-servers.md
- https://docs.claude.com/en/docs/mcp-servers/available-servers.md
- https://docs.claude.com/en/docs/mcp-servers/configuration.md

### Claude Code
- https://docs.claude.com/en/docs/claude-code/overview.md
- https://docs.claude.com/en/docs/claude-code/getting-started.md
- https://docs.claude.com/en/docs/claude-code/features.md
- https://docs.claude.com/en/docs/claude-code/configuration.md
- https://docs.claude.com/en/docs/claude-code/hooks.md
- https://docs.claude.com/en/docs/claude-code/slash-commands.md
- https://docs.claude.com/en/docs/claude-code/mcp-integration.md

## Alternative: GitHub Documentation

Check if Claude has public documentation repositories on GitHub:
- Search for "anthropics claude-docs" or "anthropics mcp" on GitHub
- Look for official Anthropic repositories

## Scripts Provided

- **fetch_claude_docs.py**: Automated fetcher (may not work due to network restrictions)
- **import_doc.sh**: Helper script for manual import of single documents

## Next Steps

1. Choose an import method above
2. Start importing the documentation files
3. Verify the content is properly formatted
4. Update the README.md if you add additional documents

## Need Help?

If you encounter issues:
1. Check if the documentation URLs have changed
2. Look for an official Claude documentation repository
3. Contact Anthropic support for documentation access

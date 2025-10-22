#!/bin/bash
# Manual documentation import helper
# Usage: ./import_doc.sh <doc-url>
# Example: ./import_doc.sh https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview.md

if [ $# -eq 0 ]; then
    echo "Usage: $0 <documentation-url>"
    echo "Example: $0 https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview.md"
    exit 1
fi

URL="$1"
BASE_URL="https://docs.claude.com/en/docs/"

# Extract the relative path from the URL
REL_PATH="${URL#$BASE_URL}"

# Create the local path
LOCAL_PATH="claude-docs/$REL_PATH"

# Create the directory if it doesn't exist
mkdir -p "$(dirname "$LOCAL_PATH")"

echo "Fetching: $URL"
echo "Saving to: $LOCAL_PATH"

# Try to fetch with curl
if curl -f -L -H "User-Agent: Mozilla/5.0" -H "Accept: text/html,application/xhtml+xml" -o "$LOCAL_PATH" "$URL"; then
    echo "✓ Successfully saved to $LOCAL_PATH"
    exit 0
else
    echo "✗ Failed to fetch documentation"
    echo ""
    echo "Alternative: Please manually copy the content from your browser:"
    echo "1. Open $URL in your browser"
    echo "2. View the page source or copy the markdown content"
    echo "3. Save it to: $LOCAL_PATH"
    echo ""
    echo "Or paste the content here and press Ctrl+D when done:"
    cat > "$LOCAL_PATH"
    echo "✓ Content saved to $LOCAL_PATH"
    exit 0
fi

# Skill Authoring Best Practices

This guide provides best practices for creating effective skills that Claude can discover and use successfully.

## Core Design Principle: Progressive Disclosure

Progressive disclosure is the core design principle that makes Agent Skills flexible and scalable. Skills use a three-level loading system to manage context efficiently:

1. **Metadata (name + description)** - Always in context (~100 words)
2. **SKILL.md body** - When skill triggers (<5k words)
3. **Bundled resources** - As needed by Claude (Unlimited*)

*Unlimited because scripts can be executed without reading into context window.

This architecture ensures that Claude only loads detailed instructions when they're relevant to the task, minimizing token usage while maintaining access to extensive capabilities.

## The Development Process

The most effective Skill development process involves Claude itself. Think of it as a collaboration between two instances:

- **Claude A**: Works with you to create and refine the Skill
- **Claude B**: Tests the Skill in real-world usage

### Why This Works

1. **Claude A helps design instructions** that other Claude instances will find clear and actionable
2. **Claude B validates effectiveness** by actually using the Skill
3. **Iteration happens naturally** as you observe Claude B's behavior and refine instructions

### Workflow

1. Start a conversation with Claude to create the Skill (Claude A)
2. Package the Skill and test it in a fresh conversation (Claude B)
3. Observe how Claude B uses the Skill
4. Return to Claude A to refine based on observations
5. Repeat until the Skill performs consistently well

## Writing Effective Skill Metadata

### Name

- Use lowercase with hyphens (e.g., `pdf-editor`, `brand-guidelines`)
- Be specific about what the skill does
- Keep it short but descriptive

### Description

The description is critical because it determines when Claude loads the skill. Write descriptions that:

- Clearly state what the skill does
- Specify when it should be used
- Use third-person perspective (e.g., "This skill should be used when..." not "Use this skill when...")
- Include keywords that users might mention when they need the skill

**Example:**
```yaml
---
name: pdf-editor
description: This skill should be used when working with PDF files, including rotating pages, merging documents, extracting text, or manipulating PDF content. Relevant when users mention PDFs or need to process PDF documents.
---
```

## Writing Clear Instructions

### Use Imperative Form

Write instructions using imperative/infinitive form (verb-first), not second person:

- **Good**: "To rotate a PDF, use the scripts/rotate_pdf.py script"
- **Avoid**: "You should use scripts/rotate_pdf.py to rotate PDFs"
- **Avoid**: "If you need to rotate a PDF, you can use..."

### Be Specific and Direct

- State exact file paths: "Use `scripts/helper.py`" not "Use the helper script"
- Include command examples: Show exactly how to invoke tools
- Specify expected workflows: Outline the steps Claude should follow

### Structure for Clarity

1. **Start with purpose**: What is this skill for?
2. **When to use**: When should this skill be triggered?
3. **How to use**: Step-by-step procedures
4. **Available resources**: List scripts, references, and assets with usage instructions

## Organizing Bundled Resources

### Scripts (`scripts/`)

**When to include:**
- Tasks that require deterministic reliability
- Code that Claude would otherwise rewrite repeatedly
- Operations that benefit from tested, proven implementations

**Best practices:**
- Include clear docstrings explaining parameters and return values
- Name files descriptively (e.g., `rotate_pdf.py` not `utils.py`)
- Keep scripts focused on single responsibilities
- Test thoroughly before packaging

### References (`references/`)

**When to include:**
- Documentation Claude should reference while working
- Database schemas and API specifications
- Company policies or domain knowledge
- Detailed workflow guides

**Best practices:**
- Keep each reference file focused on one topic
- Use descriptive filenames (e.g., `api_docs.md`, `database_schema.md`)
- For large files (>10k words), include grep search patterns in SKILL.md
- **Avoid duplication**: Don't repeat information from SKILL.md
- Prefer references files over long SKILL.md sections

### Assets (`assets/`)

**When to include:**
- Templates that will be copied or modified
- Images, logos, or brand materials
- Boilerplate code structures
- Fonts or other binary resources

**Best practices:**
- Organize by type (e.g., `assets/templates/`, `assets/images/`)
- Use clear naming conventions
- Include only what's actually needed
- Document usage in SKILL.md

## Iterating on Skills

### Observe Usage Patterns

Watch how Claude actually uses your Skill:

- **Unexpected exploration**: Does Claude load resources you didn't expect?
- **Missed connections**: Does Claude fail to use available resources?
- **Overreliance**: Does Claude lean too heavily on certain sections?
- **Ignored content**: Are some instructions consistently overlooked?

### Common Refinements

1. **Add emphasis**: Use "IMPORTANT" or "YOU MUST" for critical instructions
2. **Simplify structure**: Break complex sections into clear steps
3. **Move content**: Shift detailed info from SKILL.md to references
4. **Add examples**: Show concrete usage patterns
5. **Improve discovery**: Update description keywords

### Testing Strategies

1. **Fresh conversations**: Test each iteration in a new Claude session
2. **Varied prompts**: Try different ways users might invoke the skill
3. **Edge cases**: Test with unusual inputs or scenarios
4. **Real tasks**: Use the Skill for actual work, not just demos

## Tips for Different Skill Types

### Workflow Skills

For skills that guide multi-step processes:

- Number the steps clearly
- Include decision points ("If X, then do Y, otherwise do Z")
- Specify validation steps ("After completing X, verify Y")
- Link to relevant reference files for details

### Tool Integration Skills

For skills that integrate external tools:

- Document authentication requirements
- Show complete command examples
- Explain expected output formats
- Include error handling guidance

### Domain Expertise Skills

For skills that provide specialized knowledge:

- Structure information hierarchically
- Use references for detailed documentation
- Include examples of common scenarios
- Link related concepts clearly

### Document Generation Skills

For skills that create files:

- Provide templates in assets/
- Specify formatting requirements
- Show expected output structure
- Include validation criteria

## Performance Optimization

### Keep SKILL.md Lean

- Target <5k words for the main SKILL.md file
- Move detailed content to references/
- Use concise, direct language
- Remove redundant information

### Optimize Resource Loading

- Place frequently needed info in SKILL.md
- Put rarely needed details in references/
- Use assets/ for binary files and templates
- Let Claude decide when to load references

### Token Efficiency

- Avoid repeating information across files
- Use clear headings for easy scanning
- Structure content for progressive disclosure
- Test token usage during development

## Common Pitfalls to Avoid

1. **Overloading SKILL.md**: Keep it focused on essential instructions
2. **Vague descriptions**: Be specific about when the skill applies
3. **Missing examples**: Show concrete usage patterns
4. **Unclear resource paths**: Always use exact file paths
5. **Untested scripts**: Verify all code before packaging
6. **Duplicate information**: Choose SKILL.md OR references, not both
7. **Second-person voice**: Use imperative form consistently
8. **Ignoring iteration**: Skills improve through testing and refinement

## Quality Checklist

Before packaging your skill:

- [ ] Description clearly states what the skill does and when to use it
- [ ] SKILL.md uses imperative form consistently
- [ ] All resource paths are exact and correct
- [ ] Scripts are tested and documented
- [ ] References are organized and non-redundant
- [ ] Assets are necessary and properly organized
- [ ] Tested in fresh Claude conversations
- [ ] Works with varied user prompts
- [ ] Validates using `package_skill.py`

## Validation and Packaging

Always use the packaging script to validate your skill:

```bash
scripts/package_skill.py <path/to/skill-folder>
```

The script automatically checks:
- YAML frontmatter format and required fields
- Skill naming conventions
- Directory structure
- Description quality
- File organization

Only create the final package after passing all validation checks.

## Resources

- [Agent Skills Engineering Blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- [Skills Repository](https://github.com/anthropics/skills)
- [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks/tree/main/skills)
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Creating custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)

## Source

This guide is compiled from official Anthropic resources including the Skills repository, Claude Cookbooks, and Anthropic engineering documentation.

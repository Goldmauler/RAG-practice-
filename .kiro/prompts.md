# Kiro AI Prompts - Desktop Clutter Organizer

## Project Overview Prompt

```
I need to build a Python automation script called "Desktop Clutter Organizer" that:
1. Scans the user's desktop folder
2. Categorizes files by their extensions (images, documents, videos, etc.)
3. Creates organized folders for each category
4. Moves files into appropriate folders
5. Provides a summary report
6. Supports dry-run mode to preview changes
7. Generates an undo script to reverse changes
```

## Key Development Prompts Used

### Initial Structure

```
Create a Python script with:
- FileCategory class for mapping extensions to categories
- DesktopOrganizer class for main logic
- Support for Windows, macOS, and Linux paths
- Command-line arguments using argparse
```

### Error Handling

```
Add comprehensive error handling for:
- File permission issues
- Files in use by other processes
- Duplicate filenames in destination
- Missing directories
```

### Configuration System

```
Implement a JSON-based configuration system that allows:
- Custom file extension mappings
- Ignore patterns for specific files
- Custom category definitions
- Logging preferences
```

### Undo Functionality

```
Generate an undo script after each organization that:
- Records original and destination paths
- Can restore files to their original locations
- Is timestamped for tracking multiple operations
```

## Testing Prompts

```
Generate unit tests for:
- File categorization logic
- Path handling across different OS
- Dry-run mode verification
- Undo script generation
```

## Documentation Prompts

```
Create comprehensive README.md with:
- Clear problem statement
- Installation instructions
- Usage examples
- Feature list with emoji icons
- Configuration guide
- Project structure
```

---

_These prompts document how Kiro AI assisted in developing this project._

#!/usr/bin/env python3
"""
Desktop Clutter Organizer
========================
"I hate manually organizing my messy desktop, so I built this."

A Python automation script that intelligently organizes your cluttered 
desktop files into categorized folders.

Author: Vimal (Goldmauler)
License: MIT
"""

import os
import sys
import json
import shutil
import logging
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from collections import defaultdict

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('organizer.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class FileCategory:
    """Defines file categories and their associated extensions."""
    
    CATEGORIES: Dict[str, Tuple[str, List[str]]] = {
        'Images': ('📷', [
            '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', 
            '.ico', '.tiff', '.tif', '.raw', '.heic', '.heif'
        ]),
        'Documents': ('📄', [
            '.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', 
            '.xlsx', '.ppt', '.pptx', '.odp', '.ods', '.pages', '.numbers',
            '.keynote', '.md', '.tex', '.log'
        ]),
        'Music': ('🎵', [
            '.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a',
            '.aiff', '.ape', '.opus'
        ]),
        'Videos': ('🎬', [
            '.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm',
            '.m4v', '.mpeg', '.mpg', '.3gp', '.vob'
        ]),
        'Archives': ('📦', [
            '.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz',
            '.iso', '.dmg', '.cab'
        ]),
        'Code': ('💻', [
            '.py', '.js', '.ts', '.html', '.css', '.java', '.cpp', '.c',
            '.h', '.hpp', '.cs', '.go', '.rs', '.rb', '.php', '.swift',
            '.kt', '.scala', '.r', '.m', '.vue', '.jsx', '.tsx'
        ]),
        'Data': ('📊', [
            '.csv', '.sql', '.db', '.sqlite', '.sqlite3', '.json', '.xml',
            '.yaml', '.yml', '.parquet', '.feather', '.hdf5', '.pickle'
        ]),
        'Design': ('🎨', [
            '.psd', '.ai', '.sketch', '.fig', '.xd', '.indd', '.cdr',
            '.eps', '.afdesign', '.afphoto'
        ]),
        'Scripts': ('📝', [
            '.bat', '.sh', '.ps1', '.cmd', '.vbs', '.bash', '.zsh',
            '.fish', '.awk', '.sed'
        ]),
        'Executables': ('🔧', [
            '.exe', '.msi', '.app', '.deb', '.rpm', '.apk', '.appimage',
            '.run', '.bin'
        ]),
        'eBooks': ('📚', [
            '.epub', '.mobi', '.azw', '.azw3', '.fb2', '.djvu', '.cbr', '.cbz'
        ]),
        'Fonts': ('🔤', [
            '.ttf', '.otf', '.woff', '.woff2', '.eot', '.fon'
        ]),
        'Torrents': ('🌐', [
            '.torrent', '.magnet'
        ]),
        '3D_Models': ('🎮', [
            '.obj', '.stl', '.fbx', '.blend', '.3ds', '.dae', '.gltf', '.glb'
        ]),
    }
    
    @classmethod
    def get_category(cls, extension: str) -> Tuple[str, str]:
        """
        Get the category name and emoji for a file extension.
        
        Args:
            extension: File extension (e.g., '.jpg')
            
        Returns:
            Tuple of (category_name, emoji)
        """
        ext = extension.lower()
        for category, (emoji, extensions) in cls.CATEGORIES.items():
            if ext in extensions:
                return category, emoji
        return 'Others', '🗃️'


class DesktopOrganizer:
    """Main class for organizing desktop clutter."""
    
    def __init__(
        self,
        target_path: Optional[str] = None,
        dry_run: bool = False,
        verbose: bool = False,
        config_path: Optional[str] = None
    ):
        """
        Initialize the Desktop Organizer.
        
        Args:
            target_path: Path to organize (defaults to Desktop)
            dry_run: If True, only preview changes without moving files
            verbose: If True, show detailed output
            config_path: Path to custom configuration file
        """
        self.target_path = Path(target_path) if target_path else self._get_desktop_path()
        self.dry_run = dry_run
        self.verbose = verbose
        self.config = self._load_config(config_path)
        self.stats = defaultdict(int)
        self.moved_files: List[Dict] = []
        self.errors: List[str] = []
        
    def _get_desktop_path(self) -> Path:
        """Get the user's desktop path based on OS."""
        if sys.platform == 'win32':
            return Path(os.path.expanduser('~')) / 'Desktop'
        elif sys.platform == 'darwin':
            return Path(os.path.expanduser('~')) / 'Desktop'
        else:
            # Linux - check for XDG desktop directory
            xdg_desktop = os.environ.get('XDG_DESKTOP_DIR')
            if xdg_desktop:
                return Path(xdg_desktop)
            return Path(os.path.expanduser('~')) / 'Desktop'
    
    def _load_config(self, config_path: Optional[str]) -> Dict:
        """Load configuration from file or use defaults."""
        default_config = {
            'ignore_patterns': ['desktop.ini', 'Thumbs.db', '.DS_Store'],
            'ignore_folders': True,
            'create_date_folders': False,
            'custom_categories': {}
        }
        
        if config_path and Path(config_path).exists():
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    default_config.update(custom_config)
                    logger.info(f"Loaded custom configuration from {config_path}")
            except Exception as e:
                logger.warning(f"Failed to load config: {e}. Using defaults.")
        
        return default_config
    
    def _should_ignore(self, file_path: Path) -> bool:
        """Check if a file should be ignored."""
        # Ignore folders if configured
        if file_path.is_dir() and self.config['ignore_folders']:
            return True
        
        # Check ignore patterns
        for pattern in self.config['ignore_patterns']:
            if file_path.name.lower() == pattern.lower():
                return True
            if pattern.startswith('*') and file_path.name.endswith(pattern[1:]):
                return True
        
        return False
    
    def _get_unique_path(self, dest_path: Path) -> Path:
        """Generate a unique file path if file already exists."""
        if not dest_path.exists():
            return dest_path
        
        counter = 1
        stem = dest_path.stem
        suffix = dest_path.suffix
        parent = dest_path.parent
        
        while True:
            new_name = f"{stem}_{counter}{suffix}"
            new_path = parent / new_name
            if not new_path.exists():
                return new_path
            counter += 1
    
    def scan_files(self) -> List[Path]:
        """Scan target directory for files to organize."""
        if not self.target_path.exists():
            raise FileNotFoundError(f"Target path does not exist: {self.target_path}")
        
        files = []
        for item in self.target_path.iterdir():
            if not self._should_ignore(item) and item.is_file():
                files.append(item)
        
        return files
    
    def categorize_files(self, files: List[Path]) -> Dict[str, List[Path]]:
        """Categorize files by their extensions."""
        categorized = defaultdict(list)
        
        for file in files:
            extension = file.suffix
            category, _ = FileCategory.get_category(extension)
            categorized[category].append(file)
        
        return dict(categorized)
    
    def organize(self) -> Dict:
        """
        Main method to organize files.
        
        Returns:
            Dictionary containing organization results and statistics
        """
        print("\n" + "=" * 50)
        print("🗂️  Desktop Clutter Organizer")
        print("=" * 50 + "\n")
        
        if self.dry_run:
            print("⚠️  [DRY RUN MODE - No files will be moved]\n")
        
        print(f"📁 Scanning: {self.target_path}\n")
        
        try:
            # Scan files
            files = self.scan_files()
            
            if not files:
                print("✨ No files to organize! Desktop is already clean.\n")
                return {'status': 'clean', 'files_processed': 0}
            
            print(f"📋 Found {len(files)} files to organize\n")
            
            # Categorize files
            categorized = self.categorize_files(files)
            
            # Process each category
            for category, category_files in sorted(categorized.items()):
                self._process_category(category, category_files)
            
            # Generate report
            self._print_summary()
            
            # Generate undo script if not dry run
            if not self.dry_run and self.moved_files:
                self._generate_undo_script()
            
            return {
                'status': 'success',
                'files_processed': len(files),
                'categories_created': len(categorized),
                'moved_files': self.moved_files,
                'errors': self.errors
            }
            
        except Exception as e:
            logger.error(f"Error during organization: {e}")
            return {'status': 'error', 'error': str(e)}
    
    def _process_category(self, category: str, files: List[Path]):
        """Process files for a specific category."""
        _, emoji = FileCategory.get_category(files[0].suffix) if files else ('', '🗃️')
        
        # Get emoji for category
        for cat, (em, _) in FileCategory.CATEGORIES.items():
            if cat == category:
                emoji = em
                break
        
        print(f"{emoji} {category} ({len(files)} files)")
        
        # Create category folder
        category_folder = self.target_path / category
        
        if not self.dry_run:
            category_folder.mkdir(exist_ok=True)
        
        # Move files
        for file in files:
            try:
                dest_path = category_folder / file.name
                dest_path = self._get_unique_path(dest_path)
                
                if self.verbose:
                    print(f"   → {file.name}")
                
                if not self.dry_run:
                    shutil.move(str(file), str(dest_path))
                    self.moved_files.append({
                        'original': str(file),
                        'destination': str(dest_path)
                    })
                    logger.info(f"Moved: {file.name} → {category}/{dest_path.name}")
                
                self.stats[category] += 1
                
            except Exception as e:
                error_msg = f"Failed to move {file.name}: {e}"
                self.errors.append(error_msg)
                logger.error(error_msg)
        
        print()
    
    def _print_summary(self):
        """Print organization summary."""
        print("\n" + "-" * 40)
        print("📊 Summary")
        print("-" * 40)
        
        total_files = sum(self.stats.values())
        print(f"   Total files processed: {total_files}")
        print(f"   Categories created: {len(self.stats)}")
        
        if self.errors:
            print(f"   ⚠️  Errors: {len(self.errors)}")
        
        print()
        
        if self.dry_run:
            print("💡 Run without --dry-run to actually move files")
        else:
            print("✅ Organization complete!")
        
        print()
    
    def _generate_undo_script(self):
        """Generate a script to undo the organization."""
        if not self.moved_files:
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        undo_file = self.target_path / f"undo_organize_{timestamp}.py"
        
        script_content = '''#!/usr/bin/env python3
"""
Undo Script - Generated by Desktop Clutter Organizer
Run this script to restore files to their original locations.
"""

import shutil
from pathlib import Path

moves = {moves}

def undo():
    print("Undoing organization...")
    for move in moves:
        src = Path(move['destination'])
        dest = Path(move['original'])
        if src.exists():
            shutil.move(str(src), str(dest))
            print(f"Restored: {{src.name}}")
    print("Done!")

if __name__ == '__main__':
    undo()
'''.format(moves=json.dumps(self.moved_files, indent=4))
        
        with open(undo_file, 'w') as f:
            f.write(script_content)
        
        print(f"📝 Undo script generated: {undo_file.name}")


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description='🗂️ Desktop Clutter Organizer - Organize your messy desktop automatically!',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python organize.py                    # Organize desktop with default settings
  python organize.py --dry-run          # Preview changes without moving files
  python organize.py --path Downloads   # Organize a specific folder
  python organize.py --verbose          # Show detailed output
        '''
    )
    
    parser.add_argument(
        '--path', '-p',
        type=str,
        help='Path to organize (defaults to Desktop)'
    )
    
    parser.add_argument(
        '--dry-run', '-d',
        action='store_true',
        help='Preview changes without moving files'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show detailed output'
    )
    
    parser.add_argument(
        '--config', '-c',
        type=str,
        help='Path to custom configuration file'
    )
    
    parser.add_argument(
        '--stats', '-s',
        action='store_true',
        help='Show detailed statistics after organization'
    )
    
    args = parser.parse_args()
    
    # Create and run organizer
    organizer = DesktopOrganizer(
        target_path=args.path,
        dry_run=args.dry_run,
        verbose=args.verbose,
        config_path=args.config
    )
    
    result = organizer.organize()
    
    # Exit with appropriate code
    if result.get('status') == 'error':
        sys.exit(1)
    sys.exit(0)


# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


if __name__ == '__main__':
    main()

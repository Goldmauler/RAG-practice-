#!/usr/bin/env python3
"""
Unit tests for Desktop Clutter Organizer
"""

import os
import sys
import json
import tempfile
import shutil
import unittest
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from organize import FileCategory, DesktopOrganizer


class TestFileCategory(unittest.TestCase):
    """Tests for FileCategory class."""
    
    def test_image_extensions(self):
        """Test that image extensions are correctly categorized."""
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg']
        for ext in image_extensions:
            category, emoji = FileCategory.get_category(ext)
            self.assertEqual(category, 'Images', f"Extension {ext} should be categorized as Images")
    
    def test_document_extensions(self):
        """Test that document extensions are correctly categorized."""
        doc_extensions = ['.pdf', '.doc', '.docx', '.txt', '.xlsx']
        for ext in doc_extensions:
            category, emoji = FileCategory.get_category(ext)
            self.assertEqual(category, 'Documents', f"Extension {ext} should be categorized as Documents")
    
    def test_code_extensions(self):
        """Test that code extensions are correctly categorized."""
        code_extensions = ['.py', '.js', '.html', '.css', '.java', '.cpp']
        for ext in code_extensions:
            category, emoji = FileCategory.get_category(ext)
            self.assertEqual(category, 'Code', f"Extension {ext} should be categorized as Code")
    
    def test_unknown_extension(self):
        """Test that unknown extensions are categorized as 'Others'."""
        category, emoji = FileCategory.get_category('.xyz123')
        self.assertEqual(category, 'Others')
        self.assertEqual(emoji, '🗃️')
    
    def test_case_insensitivity(self):
        """Test that extension matching is case-insensitive."""
        category1, _ = FileCategory.get_category('.JPG')
        category2, _ = FileCategory.get_category('.jpg')
        self.assertEqual(category1, category2)


class TestDesktopOrganizer(unittest.TestCase):
    """Tests for DesktopOrganizer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()
        
        # Create some test files
        self.test_files = {
            'image.jpg': 'Images',
            'document.pdf': 'Documents',
            'script.py': 'Code',
            'music.mp3': 'Music',
            'video.mp4': 'Videos',
            'archive.zip': 'Archives',
            'random.xyz': 'Others'
        }
        
        for filename in self.test_files:
            file_path = Path(self.test_dir) / filename
            file_path.write_text(f"Test content for {filename}")
    
    def tearDown(self):
        """Clean up test fixtures."""
        shutil.rmtree(self.test_dir)
    
    def test_scan_files(self):
        """Test that files are correctly scanned."""
        organizer = DesktopOrganizer(target_path=self.test_dir)
        files = organizer.scan_files()
        self.assertEqual(len(files), len(self.test_files))
    
    def test_categorize_files(self):
        """Test that files are correctly categorized."""
        organizer = DesktopOrganizer(target_path=self.test_dir)
        files = organizer.scan_files()
        categorized = organizer.categorize_files(files)
        
        # Check that expected categories exist
        self.assertIn('Images', categorized)
        self.assertIn('Documents', categorized)
        self.assertIn('Code', categorized)
    
    def test_dry_run_no_changes(self):
        """Test that dry run doesn't move any files."""
        organizer = DesktopOrganizer(target_path=self.test_dir, dry_run=True)
        result = organizer.organize()
        
        # Files should still be in original location
        for filename in self.test_files:
            file_path = Path(self.test_dir) / filename
            self.assertTrue(file_path.exists(), f"{filename} should still exist after dry run")
    
    def test_organize_moves_files(self):
        """Test that organize actually moves files."""
        organizer = DesktopOrganizer(target_path=self.test_dir, dry_run=False)
        result = organizer.organize()
        
        # Check that category folders were created
        self.assertTrue((Path(self.test_dir) / 'Images').exists())
        self.assertTrue((Path(self.test_dir) / 'Documents').exists())
        
        # Check that files were moved
        self.assertTrue((Path(self.test_dir) / 'Images' / 'image.jpg').exists())
        self.assertTrue((Path(self.test_dir) / 'Documents' / 'document.pdf').exists())
    
    def test_ignore_patterns(self):
        """Test that ignore patterns work correctly."""
        # Create a file that should be ignored
        desktop_ini = Path(self.test_dir) / 'desktop.ini'
        desktop_ini.write_text('test')
        
        organizer = DesktopOrganizer(target_path=self.test_dir)
        files = organizer.scan_files()
        
        # desktop.ini should not be in the list
        file_names = [f.name for f in files]
        self.assertNotIn('desktop.ini', file_names)
    
    def test_unique_path_generation(self):
        """Test that duplicate files get unique names."""
        # Create a duplicate scenario
        organizer = DesktopOrganizer(target_path=self.test_dir)
        
        test_file = Path(self.test_dir) / 'test.txt'
        test_file.write_text('test')
        
        unique_path = organizer._get_unique_path(test_file)
        self.assertNotEqual(unique_path, test_file)
        self.assertTrue('test_1.txt' in str(unique_path))
    
    def test_config_loading(self):
        """Test that configuration is loaded correctly."""
        # Create a custom config
        config_path = Path(self.test_dir) / 'test_config.json'
        config_data = {
            'ignore_patterns': ['*.tmp', '*.bak'],
            'ignore_folders': True
        }
        config_path.write_text(json.dumps(config_data))
        
        organizer = DesktopOrganizer(
            target_path=self.test_dir,
            config_path=str(config_path)
        )
        
        self.assertIn('*.tmp', organizer.config['ignore_patterns'])


class TestIntegration(unittest.TestCase):
    """Integration tests for the full workflow."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = tempfile.mkdtemp()
        
        # Create a variety of test files
        test_files = [
            'photo1.jpg', 'photo2.png', 'screenshot.gif',
            'report.pdf', 'notes.txt', 'spreadsheet.xlsx',
            'main.py', 'index.html', 'styles.css',
            'song.mp3', 'movie.mp4', 'backup.zip'
        ]
        
        for filename in test_files:
            file_path = Path(self.test_dir) / filename
            file_path.write_text(f"Content of {filename}")
    
    def tearDown(self):
        """Clean up test fixtures."""
        shutil.rmtree(self.test_dir)
    
    def test_full_organization_workflow(self):
        """Test the complete organization workflow."""
        organizer = DesktopOrganizer(target_path=self.test_dir, dry_run=False)
        result = organizer.organize()
        
        # Verify result structure
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['files_processed'], 12)
        
        # Verify folder structure
        expected_folders = ['Images', 'Documents', 'Code', 'Music', 'Videos', 'Archives']
        for folder in expected_folders:
            folder_path = Path(self.test_dir) / folder
            self.assertTrue(folder_path.exists(), f"Folder {folder} should exist")
        
        # Verify files are in correct locations
        self.assertTrue((Path(self.test_dir) / 'Images' / 'photo1.jpg').exists())
        self.assertTrue((Path(self.test_dir) / 'Code' / 'main.py').exists())
        self.assertTrue((Path(self.test_dir) / 'Music' / 'song.mp3').exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)

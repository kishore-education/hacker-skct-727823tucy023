# S Kishore | 727823tucy023 | metadata_extractor | 2026-03-28
"""
Helper module for metadata extraction operations
Provides utility functions for file analysis
"""

import os
from pathlib import Path
from datetime import datetime


def get_file_size_formatted(size_bytes):
    """Convert bytes to human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def get_file_age(timestamp):
    """Calculate file age in days from timestamp."""
    try:
        file_time = datetime.fromtimestamp(timestamp)
        age = (datetime.now() - file_time).days
        return age
    except:
        return None


def safe_metadata_read(filepath):
    """Safely read file metadata with error handling."""
    try:
        path = Path(filepath)
        return {
            "path": str(path),
            "name": path.name,
            "size": path.stat().st_size,
            "success": True
        }
    except Exception as e:
        return {"path": str(filepath), "error": str(e), "success": False}


def filter_by_extension(metadata_list, extension):
    """Filter metadata results by file extension."""
    return [item for item in metadata_list 
            if item.get('file_extension') == extension and 'error' not in item]


def calculate_statistics(metadata_list):
    """Calculate basic statistics from metadata."""
    file_items = [item for item in metadata_list if 'error' not in item]
    
    if not file_items:
        return {"total": 0, "files": 0, "directories": 0}
    
    total_size = sum(item.get('file_size', 0) for item in file_items)
    file_count = sum(1 for item in file_items if item.get('is_file'))
    dir_count = sum(1 for item in file_items if item.get('is_directory'))
    
    return {
        "total_items": len(file_items),
        "files": file_count,
        "directories": dir_count,
        "total_size": total_size,
        "average_size": total_size / file_count if file_count > 0 else 0
    }

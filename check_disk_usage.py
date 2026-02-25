#!/usr/bin/env python3
"""
Script kiểm tra dung lượng file và thư mục trên toàn bộ máy tính
Sắp xếp từ lớn đến nhỏ
"""

import os
import sys
from pathlib import Path
from typing import List, Tuple
import argparse
import time
from threading import Thread, Event


def get_size(path: str) -> int:
    """Tính tổng dung lượng của file hoặc thư mục"""
    total = 0
    try:
        if os.path.isfile(path):
            total = os.path.getsize(path)
        elif os.path.isdir(path):
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total += os.path.getsize(filepath)
                    except (OSError, PermissionError):
                        pass
    except (OSError, PermissionError):
        pass
    return total


def format_size(size: int) -> str:
    """Chuyển đổi bytes sang đơn vị dễ đọc"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} PB"


class ProgressTracker:
    """Lớp theo dõi và hiển thị tiến trình"""

    def __init__(self):
        self.current_path = ""
        self.total_scanned = 0
        self.total_size = 0
        self.stop_event = Event()
        self.display_thread = None

    def update(self, path: str, size: int = 0):
        """Cập nhật thông tin tiến trình"""
        self.current_path = path
        self.total_scanned += 1
        self.total_size += size

    def start_display(self):
        """Bắt đầu hiển thị progress"""
        self.stop_event.clear()
        self.display_thread = Thread(target=self._display_loop, daemon=True)
        self.display_thread.start()

    def stop_display(self):
        """Dừng hiển thị progress"""
        self.stop_event.set()
        if self.display_thread:
            self.display_thread.join()
        # Xóa dòng cuối
        sys.stdout.write('\r' + ' ' * 120 + '\r')
        sys.stdout.flush()

    def _display_loop(self):
        """Vòng lặp hiển thị tiến trình"""
        spinner = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        i = 0

        while not self.stop_event.is_set():
            # Cắt đường dẫn nếu quá dài
            display_path = self.current_path
            if len(display_path) > 60:
                display_path = '...' + display_path[-57:]

            # Hiển thị progress
            msg = f"\r{spinner[i % len(spinner)]} Đang quét: {display_path:<60} | Đã quét: {self.total_scanned:,} | Tổng: {format_size(self.total_size)}"
            sys.stdout.write(msg[:120])  # Giới hạn độ dài
            sys.stdout.flush()

            i += 1
            time.sleep(0.1)


def scan_directory(root_path: str, depth: int = 1, min_size: int = 0, progress: ProgressTracker = None) -> List[Tuple[str, int]]:
    """
    Quét thư mục và lấy danh sách file/folder với dung lượng

    Args:
        root_path: Đường dẫn gốc để quét
        depth: Độ sâu quét (1 = chỉ quét cấp đầu tiên)
        min_size: Kích thước tối thiểu (bytes) để hiển thị
        progress: Đối tượng theo dõi tiến trình
    """
    results = []

    try:
        items = os.listdir(root_path)
    except PermissionError:
        return results
    except Exception as e:
        return results

    for item in items:
        item_path = os.path.join(root_path, item)

        try:
            # Cập nhật progress
            if progress:
                progress.update(item_path)

            size = get_size(item_path)

            if size >= min_size:
                results.append((item_path, size))
                if progress:
                    progress.update(item_path, size)

            # Nếu là thư mục và còn độ sâu, tiếp tục quét
            if os.path.isdir(item_path) and depth > 1:
                sub_results = scan_directory(item_path, depth - 1, min_size, progress)
                results.extend(sub_results)

        except (OSError, PermissionError) as e:
            continue

    return results


def main():
    parser = argparse.ArgumentParser(
        description='Kiểm tra dung lượng file và thư mục',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ sử dụng:
  # Quét thư mục home
  python check_disk_usage.py ~/

  # Quét toàn bộ hệ thống (cần sudo trên Linux/Mac)
  sudo python check_disk_usage.py /

  # Quét với độ sâu 2 cấp, chỉ hiển thị mục >= 100MB
  python check_disk_usage.py ~/ --depth 2 --min-size 100MB

  # Lưu kết quả vào file
  python check_disk_usage.py ~/ --output results.txt
        """
    )

    parser.add_argument(
        'path',
        nargs='?',
        default='/',
        help='Đường dẫn gốc để quét (mặc định: /)'
    )

    parser.add_argument(
        '--depth',
        type=int,
        default=1,
        help='Độ sâu quét thư mục (mặc định: 1)'
    )

    parser.add_argument(
        '--min-size',
        default='0',
        help='Kích thước tối thiểu để hiển thị (vd: 100MB, 1GB)'
    )

    parser.add_argument(
        '--limit',
        type=int,
        default=50,
        help='Số lượng kết quả tối đa hiển thị (mặc định: 50)'
    )

    parser.add_argument(
        '--output',
        '-o',
        help='Lưu kết quả vào file'
    )

    args = parser.parse_args()

    # Chuyển đổi min_size
    min_size = 0
    size_str = args.min_size.upper()
    if size_str.endswith('KB'):
        min_size = int(float(size_str[:-2]) * 1024)
    elif size_str.endswith('MB'):
        min_size = int(float(size_str[:-2]) * 1024 * 1024)
    elif size_str.endswith('GB'):
        min_size = int(float(size_str[:-2]) * 1024 * 1024 * 1024)
    elif size_str.endswith('TB'):
        min_size = int(float(size_str[:-2]) * 1024 * 1024 * 1024 * 1024)
    else:
        try:
            min_size = int(size_str)
        except ValueError:
            print(f"Định dạng min-size không hợp lệ: {args.min_size}")
            sys.exit(1)

    # Expand path
    root_path = os.path.expanduser(args.path)

    if not os.path.exists(root_path):
        print(f"Đường dẫn không tồn tại: {root_path}")
        sys.exit(1)

    print(f"Đang quét: {root_path}")
    print(f"Độ sâu: {args.depth}")
    print(f"Kích thước tối thiểu: {format_size(min_size)}")
    print("-" * 80)
    print()

    # Tạo progress tracker
    progress = ProgressTracker()
    progress.start_display()

    try:
        # Quét và lấy kết quả
        results = scan_directory(root_path, args.depth, min_size, progress)
    finally:
        # Dừng hiển thị progress
        progress.stop_display()

    print("\n✓ Hoàn thành quét!")
    print(f"  Đã quét: {progress.total_scanned:,} mục")
    print(f"  Tổng dung lượng: {format_size(progress.total_size)}")
    print()

    # Sắp xếp theo dung lượng giảm dần
    results.sort(key=lambda x: x[1], reverse=True)

    # Giới hạn số lượng kết quả
    results = results[:args.limit]

    # Hiển thị kết quả
    output_lines = []
    header = f"{'Dung lượng':<15} {'Đường dẫn'}"
    output_lines.append(header)
    output_lines.append("-" * 80)

    for path, size in results:
        line = f"{format_size(size):<15} {path}"
        output_lines.append(line)

    output_lines.append("-" * 80)
    output_lines.append(f"Tổng số mục: {len(results)}")

    # In ra màn hình
    for line in output_lines:
        print(line)

    # Lưu vào file nếu cần
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write('\n'.join(output_lines))
        print(f"\nĐã lưu kết quả vào: {args.output}")


if __name__ == '__main__':
    main()
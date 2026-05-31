"""Generate a formatted Excel file from JSON test case data.

Usage:
    python generate_excel.py <input_json> <output_xlsx>

Requirements:
    pip install openpyxl

Cross-platform: Works on Windows, macOS, and Linux.
Fonts are automatically chosen per platform.
"""

import json
import sys
import os
import platform

def _get_cjk_font() -> str:
    """Return an appropriate CJK font name for the current OS."""
    system = platform.system()
    if system == "Windows":
        return "微软雅黑"
    elif system == "Darwin":
        return "PingFang SC"
    else:
        return "Noto Sans CJK SC"


def generate_excel(input_path: str, output_path: str):
    if not os.path.exists(input_path):
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    metadata = data.get("metadata", {})
    test_cases = data.get("test_cases", [])

    if not test_cases:
        print("Warning: No test cases found in input JSON. Creating empty file.")

    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, Alignment, Border, Side, PatternFill, numbers
        from openpyxl.utils import get_column_letter
    except ImportError:
        print("Error: openpyxl is required. Install with: pip install openpyxl")
        sys.exit(1)

    wb = Workbook()

    # --- Sheet 1: Summary ---
    ws_summary = wb.active
    ws_summary.title = "概览"

    header_font = Font(name=_get_cjk_font(), size=12, bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell_alignment = Alignment(vertical="center", wrap_text=True)
    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    summary_data = [
        ("项目名称", metadata.get("project_name", "")),
        ("生成来源", metadata.get("source", "")),
        ("设计方法", "、".join(metadata.get("methods", []))),
        ("覆盖维度", "、".join(metadata.get("dimensions", []))),
        ("总用例数", metadata.get("total_cases", len(test_cases))),
    ]

    priority_dist = metadata.get("priority_distribution", {})
    if priority_dist:
        summary_data.append(
            ("优先级分布", " / ".join(f"{k}: {v}" for k, v in priority_dist.items()))
        )

    for i, (label, value) in enumerate(summary_data, 1):
        ws_summary.cell(row=i, column=1, value=label).font = Font(
            name=_get_cjk_font(), size=11, bold=True
        )
        ws_summary.cell(row=i, column=2, value=str(value)).font = Font(
            name=_get_cjk_font(), size=11
        )
        ws_summary.cell(row=i, column=2).alignment = cell_alignment

    ws_summary.column_dimensions["A"].width = 14
    ws_summary.column_dimensions["B"].width = 60

    # --- Sheet 2: Test Cases ---
    ws = wb.create_sheet("测试用例")

    headers = ["用例编号", "测试模块", "测试项/子项", "前置条件", "测试步骤", "预期结果", "优先级", "用例类型"]
    col_widths = [16, 14, 30, 30, 45, 45, 10, 14]

    for col_idx, (header, width) in enumerate(zip(headers, col_widths), 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = thin_border
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    # Priority colors
    priority_fills = {
        "高": PatternFill(start_color="FCE4EC", end_color="FCE4EC", fill_type="solid"),
        "中": PatternFill(start_color="FFF3E0", end_color="FFF3E0", fill_type="solid"),
        "低": PatternFill(start_color="E8F5E9", end_color="E8F5E9", fill_type="solid"),
    }

    for row_idx, tc in enumerate(test_cases, 2):
        values = [
            tc.get("用例编号", ""),
            tc.get("测试模块", ""),
            tc.get("测试项/子项", ""),
            tc.get("前置条件", ""),
            tc.get("测试步骤", ""),
            tc.get("预期结果", ""),
            tc.get("优先级", ""),
            tc.get("用例类型", ""),
        ]

        priority = tc.get("优先级", "")
        row_fill = priority_fills.get(priority)

        for col_idx, value in enumerate(values, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.font = Font(name=_get_cjk_font(), size=10)
            cell.alignment = cell_alignment
            cell.border = thin_border
            if row_fill and col_idx == 7:
                cell.fill = row_fill

    # Freeze header row
    ws.freeze_panes = "A2"

    # Auto-filter
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(test_cases) + 1}"

    wb.save(output_path)
    print(f"Excel file generated: {output_path}")
    print(f"  Summary sheet + {len(test_cases)} test cases")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python generate_excel.py <input_json> <output_xlsx>")
        sys.exit(1)

    generate_excel(sys.argv[1], sys.argv[2])

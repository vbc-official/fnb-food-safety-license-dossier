#!/usr/bin/env python3
"""Python runner and input validator for fnb-food-safety-license-dossier."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "301",
  "slug": "fnb-food-safety-license-dossier",
  "title": "Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)",
  "description": "Hướng dẫn chuẩn bị đầy đủ hồ sơ pháp lý, thiết kế mặt bằng bếp một chiều, tập huấn kiến thức ATTP và chuẩn bị đón đoàn thẩm định thực tế để xin cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP cho nhà hàng, quán ăn, bếp ăn tập thể.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin pháp nhân cơ sở",
      "detail": "Giấy chứng nhận đăng ký doanh nghiệp hoặc Hộ kinh doanh (có ngành nghề dịch vụ ăn uống/chế biến thực phẩm), địa chỉ kinh doanh."
    },
    {
      "field": "Mặt bằng & công suất phục vụ",
      "detail": "Bản vẽ sơ đồ mặt bằng khu vực chế biến, kho, khu ăn uống, nhà vệ sinh và số suất ăn dự kiến phục vụ mỗi ngày."
    },
    {
      "field": "Danh sách nhân sự trực tiếp",
      "detail": "Danh sách chủ cơ sở và nhân viên trực tiếp tiếp xúc thực phẩm, tình trạng giấy khám sức khỏe và xác nhận kiến thức ATTP."
    },
    {
      "field": "Nguồn gốc nguyên liệu & nước",
      "detail": "Hợp đồng cung cấp nguyên liệu chính, hóa đơn chứng từ, kết quả xét nghiệm nước sử dụng (nếu dùng nước giếng hoặc nguồn riêng)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định cơ quan có thẩm quyền cấp phép và đối tượng áp dụng",
      "actions": [
        "Phân loại mô hình kinh doanh (Hộ kinh doanh hay Doanh nghiệp, phục vụ tại chỗ hay bếp ăn công nghiệp/cơ sở sản xuất) để xác định cơ quan tiếp nhận (Ban Quản lý ATTP, Chi cục ATVSTP tỉnh/thành phố hoặc UBND quận/huyện).",
        "Kiểm tra xem cơ sở có thuộc diện được miễn Giấy chứng nhận theo Điều 12 Nghị định 15/2018/NĐ-CP (như kinh doanh thức ăn đường phố, cơ sở đã có HACCP/ISO 22000) hay bắt buộc phải xin cấp."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa mặt bằng bếp theo nguyên tắc một chiều",
      "actions": [
        "Bố trí dây chuyền bếp theo trình tự một chiều: Khu tiếp nhận nguyên liệu -> Kho bảo quản -> Khu sơ chế -> Khu chế biến nấu nướng -> Khu chia suất/ra món, tránh nhiễm chéo giữa thực phẩm sống và chín.",
        "Kiểm tra vật liệu nền, tường, trần không thấm nước, dễ vệ sinh; trang bị bẫy mỡ, lưới chắn côn trùng, tủ bảo quản có nhiệt kế và bồn rửa tay riêng cho nhân viên."
      ]
    },
    {
      "stepTitle": "Hoàn thiện hồ sơ sức khỏe và xác nhận kiến thức ATTP của nhân sự",
      "actions": [
        "Tổ chức cho chủ cơ sở và toàn bộ nhân viên trực tiếp chế biến, phục vụ đi khám sức khỏe theo Thông tư 14/2013/TT-BYT (loại trừ các bệnh truyền nhiễm theo quy định).",
        "Lập danh sách nhân sự được chủ cơ sở xác nhận đã tập huấn kiến thức ATTP (hoặc thi sát hạch lấy giấy xác nhận tùy địa phương) và lưu hồ sơ bản sao có đóng dấu."
      ]
    },
    {
      "stepTitle": "Soạn thảo bộ hồ sơ nộp qua Cổng dịch vụ công hoặc một cửa",
      "actions": [
        "Soạn Đơn đề nghị cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP theo mẫu quy định và Bản thuyết minh về cơ sở vật chất, trang thiết bị, dụng cụ bảo đảm điều kiện ATTP.",
        "Đính kèm bản sao Giấy phép kinh doanh, sơ đồ mặt bằng, danh sách xác nhận kiến thức ATTP và giấy khám sức khỏe, nộp hồ sơ và theo dõi lịch hẹn thẩm định."
      ]
    },
    {
      "stepTitle": "Tổng duyệt hiện trường và đón đoàn thẩm định thực tế",
      "actions": [
        "Thực hiện rà soát trước ngày thẩm định: dán nhãn phân biệt thớt/dao sống - chín, cập nhật sổ kiểm thực 3 bước, tủ lưu mẫu 24h (nếu thuộc diện), hóa đơn nguồn gốc nguyên liệu.",
        "Cử đại diện nắm rõ quy trình tiếp đoàn thẩm định, ghi nhận biên bản, khắc phục ngay các lỗi nhỏ (nếu có) trong thời hạn quy định để nhận Giấy chứng nhận."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc bếp 1 chiều bắt buộc: Thực phẩm sống -> Sơ chế -> Chế biến nhiệt -> Thành phẩm; không để lối đi thực phẩm chín cắt ngang lối thu gom rác thải hoặc thực phẩm sống.",
    "Thời hạn hiệu lực Giấy chứng nhận ATTP là 03 năm kể từ ngày cấp; hồ sơ xin cấp lại phải nộp trước khi hết hạn tối thiểu 06 tháng.",
    "Quy định tủ bảo quản nhiệt độ chuẩn: Ngăn mát duy trì 0 đến 5 độ C, ngăn đông duy trì dưới -18 độ C và có nhiệt kế theo dõi ghi chép hằng ngày."
  ],
  "pitfalls": [
    "Thiếu bồn rửa tay riêng biệt có xà phòng/dung dịch sát khuẩn tại khu vực chế biến hoặc đặt nhà vệ sinh mở cửa thông thẳng vào khu bếp.",
    "Nhân viên thiếu giấy khám sức khỏe còn hạn (quá 12 tháng) hoặc không xuất trình được hóa đơn chứng từ chứng minh nguồn gốc thịt, thủy hải sản, gia vị.",
    "Kê khai diện tích và công suất trong Bản thuyết minh không khớp với thực tế mặt bằng khi đoàn thẩm định xuống đo đạc kiểm tra."
  ],
  "checklist": [
    "Bộ hồ sơ đề nghị cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP hoàn chỉnh (Đơn đề nghị, Bản thuyết minh CSVC, Sơ đồ mặt bằng 1 chiều).",
    "Hồ sơ nhân sự hợp lệ gồm Giấy khám sức khỏe còn hạn và Danh sách xác nhận tập huấn kiến thức ATTP.",
    "Bộ sổ theo dõi ATTP tại quán: Sổ kiểm thực 3 bước, Sổ theo dõi nhiệt độ tủ bảo quản, Sổ vệ sinh định kỳ.",
    "Checklist tự kiểm tra (Mock Audit) 25 điểm trước khi đón đoàn thẩm định liên ngành."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

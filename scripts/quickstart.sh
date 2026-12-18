#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="301"
SKILL_SLUG="fnb-food-safety-license-dossier"
REPO_URL="https://github.com/vbc-official/fnb-food-safety-license-dossier.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin pháp nhân cơ sở" "Giấy chứng nhận đăng ký doanh nghiệp hoặc Hộ kinh doanh (có ngành nghề dịch vụ ăn uống/chế biến thực phẩm), địa chỉ kinh doanh."
  printf '  - %s: %s\n' "Mặt bằng & công suất phục vụ" "Bản vẽ sơ đồ mặt bằng khu vực chế biến, kho, khu ăn uống, nhà vệ sinh và số suất ăn dự kiến phục vụ mỗi ngày."
  printf '  - %s: %s\n' "Danh sách nhân sự trực tiếp" "Danh sách chủ cơ sở và nhân viên trực tiếp tiếp xúc thực phẩm, tình trạng giấy khám sức khỏe và xác nhận kiến thức ATTP."
  printf '  - %s: %s\n' "Nguồn gốc nguyên liệu & nước" "Hợp đồng cung cấp nguyên liệu chính, hóa đơn chứng từ, kết quả xét nghiệm nước sử dụng (nếu dùng nước giếng hoặc nguồn riêng)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ hồ sơ đề nghị cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP hoàn chỉnh (Đơn đề nghị, Bản thuyết minh CSVC, Sơ đồ mặt bằng 1 chiều)."
  printf '%s\n' "2. [ ] Hồ sơ nhân sự hợp lệ gồm Giấy khám sức khỏe còn hạn và Danh sách xác nhận tập huấn kiến thức ATTP."
  printf '%s\n' "3. [ ] Bộ sổ theo dõi ATTP tại quán: Sổ kiểm thực 3 bước, Sổ theo dõi nhiệt độ tủ bảo quản, Sổ vệ sinh định kỳ."
  printf '%s\n' "4. [ ] Checklist tự kiểm tra (Mock Audit) 25 điểm trước khi đón đoàn thẩm định liên ngành."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac

import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}

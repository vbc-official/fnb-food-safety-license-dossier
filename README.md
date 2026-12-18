# Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-food-safety-license-dossier` | **Giấy phép:** MIT

Hướng dẫn chuẩn bị đầy đủ hồ sơ pháp lý, thiết kế mặt bằng bếp một chiều, tập huấn kiến thức ATTP và chuẩn bị đón đoàn thẩm định thực tế để xin cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP cho nhà hàng, quán ăn, bếp ăn tập thể.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Mở mới nhà hàng, quán ăn, quán cafe có pha chế/chế biến, bếp ăn tập thể hoặc cơ sở sản xuất chế biến thực phẩm.
- Giấy chứng nhận cơ sở đủ điều kiện ATTP sắp hết hạn (hiệu lực 3 năm) cần làm thủ tục cấp lại trước 6 tháng.
- Chủ cơ sở cần rà soát lại điều kiện cơ sở vật chất, trang thiết bị bếp và hồ sơ nhân sự trước khi cơ quan chức năng kiểm tra đột xuất hoặc thẩm định.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-food-safety-license-dossier` để thực hiện: Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật An toàn thực phẩm số 55/2010/QH12 và Nghị định 15/2018/NĐ-CP quy định chi tiết thi hành một số điều của Luật ATTP.
- Nghị định 155/2018/NĐ-CP sửa đổi, bổ sung một số quy định liên quan đến điều kiện đầu tư kinh doanh thuộc phạm vi quản lý nhà nước của Bộ Y tế.
- Nghị định 115/2018/NĐ-CP và Nghị định 124/2021/NĐ-CP quy định xử phạt vi phạm hành chính về an toàn thực phẩm.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin pháp nhân cơ sở** | Giấy chứng nhận đăng ký doanh nghiệp hoặc Hộ kinh doanh (có ngành nghề dịch vụ ăn uống/chế biến thực phẩm), địa chỉ kinh doanh. |
| **Mặt bằng & công suất phục vụ** | Bản vẽ sơ đồ mặt bằng khu vực chế biến, kho, khu ăn uống, nhà vệ sinh và số suất ăn dự kiến phục vụ mỗi ngày. |
| **Danh sách nhân sự trực tiếp** | Danh sách chủ cơ sở và nhân viên trực tiếp tiếp xúc thực phẩm, tình trạng giấy khám sức khỏe và xác nhận kiến thức ATTP. |
| **Nguồn gốc nguyên liệu & nước** | Hợp đồng cung cấp nguyên liệu chính, hóa đơn chứng từ, kết quả xét nghiệm nước sử dụng (nếu dùng nước giếng hoặc nguồn riêng). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin pháp nhân cơ sở": "<Giấy chứng nhận đăng ký doanh nghiệp hoặc Hộ kin>",
  "Mặt bằng & công suất phục vụ": "<Bản vẽ sơ đồ mặt bằng khu vực chế biến, kho, khu>",
  "Danh sách nhân sự trực tiếp": "<Danh sách chủ cơ sở và nhân viên trực tiếp tiếp >",
  "Nguồn gốc nguyên liệu & nước": "<Hợp đồng cung cấp nguyên liệu chính, hóa đơn chứ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định cơ quan có thẩm quyền cấp phép và đối tượng áp dụng
  - Phân loại mô hình kinh doanh (Hộ kinh doanh hay Doanh nghiệp, phục vụ tại chỗ hay bếp ăn công nghiệp/cơ sở sản xuất) để xác định cơ quan tiếp nhận (Ban Quản lý ATTP, Chi cục ATVSTP tỉnh/thành phố hoặc UBND quận/huyện).
  - Kiểm tra xem cơ sở có thuộc diện được miễn Giấy chứng nhận theo Điều 12 Nghị định 15/2018/NĐ-CP (như kinh doanh thức ăn đường phố, cơ sở đã có HACCP/ISO 22000) hay bắt buộc phải xin cấp.

### Bước 2: Chuẩn hóa mặt bằng bếp theo nguyên tắc một chiều
  - Bố trí dây chuyền bếp theo trình tự một chiều: Khu tiếp nhận nguyên liệu -> Kho bảo quản -> Khu sơ chế -> Khu chế biến nấu nướng -> Khu chia suất/ra món, tránh nhiễm chéo giữa thực phẩm sống và chín.
  - Kiểm tra vật liệu nền, tường, trần không thấm nước, dễ vệ sinh; trang bị bẫy mỡ, lưới chắn côn trùng, tủ bảo quản có nhiệt kế và bồn rửa tay riêng cho nhân viên.

### Bước 3: Hoàn thiện hồ sơ sức khỏe và xác nhận kiến thức ATTP của nhân sự
  - Tổ chức cho chủ cơ sở và toàn bộ nhân viên trực tiếp chế biến, phục vụ đi khám sức khỏe theo Thông tư 14/2013/TT-BYT (loại trừ các bệnh truyền nhiễm theo quy định).
  - Lập danh sách nhân sự được chủ cơ sở xác nhận đã tập huấn kiến thức ATTP (hoặc thi sát hạch lấy giấy xác nhận tùy địa phương) và lưu hồ sơ bản sao có đóng dấu.

### Bước 4: Soạn thảo bộ hồ sơ nộp qua Cổng dịch vụ công hoặc một cửa
  - Soạn Đơn đề nghị cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP theo mẫu quy định và Bản thuyết minh về cơ sở vật chất, trang thiết bị, dụng cụ bảo đảm điều kiện ATTP.
  - Đính kèm bản sao Giấy phép kinh doanh, sơ đồ mặt bằng, danh sách xác nhận kiến thức ATTP và giấy khám sức khỏe, nộp hồ sơ và theo dõi lịch hẹn thẩm định.

### Bước 5: Tổng duyệt hiện trường và đón đoàn thẩm định thực tế
  - Thực hiện rà soát trước ngày thẩm định: dán nhãn phân biệt thớt/dao sống - chín, cập nhật sổ kiểm thực 3 bước, tủ lưu mẫu 24h (nếu thuộc diện), hóa đơn nguồn gốc nguyên liệu.
  - Cử đại diện nắm rõ quy trình tiếp đoàn thẩm định, ghi nhận biên bản, khắc phục ngay các lỗi nhỏ (nếu có) trong thời hạn quy định để nhận Giấy chứng nhận.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc bếp 1 chiều bắt buộc: Thực phẩm sống -> Sơ chế -> Chế biến nhiệt -> Thành phẩm; không để lối đi thực phẩm chín cắt ngang lối thu gom rác thải hoặc thực phẩm sống.
- Thời hạn hiệu lực Giấy chứng nhận ATTP là 03 năm kể từ ngày cấp; hồ sơ xin cấp lại phải nộp trước khi hết hạn tối thiểu 06 tháng.
- Quy định tủ bảo quản nhiệt độ chuẩn: Ngăn mát duy trì 0 đến 5 độ C, ngăn đông duy trì dưới -18 độ C và có nhiệt kế theo dõi ghi chép hằng ngày.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Thiếu bồn rửa tay riêng biệt có xà phòng/dung dịch sát khuẩn tại khu vực chế biến hoặc đặt nhà vệ sinh mở cửa thông thẳng vào khu bếp.
- [!] Nhân viên thiếu giấy khám sức khỏe còn hạn (quá 12 tháng) hoặc không xuất trình được hóa đơn chứng từ chứng minh nguồn gốc thịt, thủy hải sản, gia vị.
- [!] Kê khai diện tích và công suất trong Bản thuyết minh không khớp với thực tế mặt bằng khi đoàn thẩm định xuống đo đạc kiểm tra.

### Checklist đầu ra bắt buộc
- [ ] Bộ hồ sơ đề nghị cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP hoàn chỉnh (Đơn đề nghị, Bản thuyết minh CSVC, Sơ đồ mặt bằng 1 chiều).
- [ ] Hồ sơ nhân sự hợp lệ gồm Giấy khám sức khỏe còn hạn và Danh sách xác nhận tập huấn kiến thức ATTP.
- [ ] Bộ sổ theo dõi ATTP tại quán: Sổ kiểm thực 3 bước, Sổ theo dõi nhiệt độ tủ bảo quản, Sổ vệ sinh định kỳ.
- [ ] Checklist tự kiểm tra (Mock Audit) 25 điểm trước khi đón đoàn thẩm định liên ngành.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-food-safety-license-dossier.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-food-safety-license-dossier` (Windows) hoặc `~/.gemini/config/plugins/fnb-food-safety-license-dossier` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-food-safety-license-dossier/` vào `.agents/skills/fnb-food-safety-license-dossier` hoặc `.claude/skills/fnb-food-safety-license-dossier`.

### Cấu trúc tệp trong Repository
```text
fnb-food-safety-license-dossier/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-food-safety-license-dossier/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).

<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-food-safety-license-dossier.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-food-safety-license-dossier'
)

$ErrorActionPreference = 'Stop'
$SkillId = '301'
$SkillSlug = 'fnb-food-safety-license-dossier'
$RepoUrl = 'https://github.com/vbc-official/fnb-food-safety-license-dossier.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin pháp nhân cơ sở'; Detail = 'Giấy chứng nhận đăng ký doanh nghiệp hoặc Hộ kinh doanh (có ngành nghề dịch vụ ăn uống/chế biến thực phẩm), địa chỉ kinh doanh.' },
    @{ Field = 'Mặt bằng & công suất phục vụ'; Detail = 'Bản vẽ sơ đồ mặt bằng khu vực chế biến, kho, khu ăn uống, nhà vệ sinh và số suất ăn dự kiến phục vụ mỗi ngày.' },
    @{ Field = 'Danh sách nhân sự trực tiếp'; Detail = 'Danh sách chủ cơ sở và nhân viên trực tiếp tiếp xúc thực phẩm, tình trạng giấy khám sức khỏe và xác nhận kiến thức ATTP.' },
    @{ Field = 'Nguồn gốc nguyên liệu & nước'; Detail = 'Hợp đồng cung cấp nguyên liệu chính, hóa đơn chứng từ, kết quả xét nghiệm nước sử dụng (nếu dùng nước giếng hoặc nguồn riêng).' }
)
$Checklist = @(
    'Bộ hồ sơ đề nghị cấp Giấy chứng nhận cơ sở đủ điều kiện ATTP hoàn chỉnh (Đơn đề nghị, Bản thuyết minh CSVC, Sơ đồ mặt bằng 1 chiều).',
    'Hồ sơ nhân sự hợp lệ gồm Giấy khám sức khỏe còn hạn và Danh sách xác nhận tập huấn kiến thức ATTP.',
    'Bộ sổ theo dõi ATTP tại quán: Sổ kiểm thực 3 bước, Sổ theo dõi nhiệt độ tủ bảo quản, Sổ vệ sinh định kỳ.',
    'Checklist tự kiểm tra (Mock Audit) 25 điểm trước khi đón đoàn thẩm định liên ngành.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập hồ sơ xin Giấy chứng nhận cơ sở đủ điều kiện An toàn thực phẩm (ATTP)'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}

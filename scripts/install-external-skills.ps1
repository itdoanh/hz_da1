# install-external-skills.ps1 — Tai AI Skills tu GitHub ve .cursor/skills va .github/skills
# Cach chay: powershell -ExecutionPolicy Bypass -File scripts\install-external-skills.ps1
# An toan: khong ghi de skill da co; chay lai nhieu lan duoc. Khong dung sparse-checkout (de tranh thu muc rong).
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
$tmp = Join-Path $env:TEMP ("hz-skills-" + [guid]::NewGuid().ToString('N').Substring(0,8))
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

# Danh sach da kiem chung cau truc repo that (2026-12):
# anthropics/skills: skills/<ten>
# jakubkrehel/skills: skills/<ten>
# hueyexe/frontend-agent-skills: <ten> o root repo
# github/awesome-copilot: skills/<ten>
# spencerpauly/awesome-cursor-skills: resources/<ten>
$targets = @(
  @{ Repo='anthropics/skills';                  Path='skills/frontend-design';               Name='frontend-design' },
  @{ Repo='jakubkrehel/skills';                 Path='skills/better-interface';              Name='better-interface' },
  @{ Repo='jakubkrehel/skills';                 Path='skills/better-typography';             Name='better-typography' },
  @{ Repo='jakubkrehel/skills';                 Path='skills/better-colors';                 Name='better-colors' },
  @{ Repo='jakubkrehel/skills';                 Path='skills/better-layout';                 Name='better-layout' },
  @{ Repo='jakubkrehel/skills';                 Path='skills/better-accessibility';          Name='better-accessibility' },
  @{ Repo='hueyexe/frontend-agent-skills';      Path='forms-inputs-checkout';                Name='forms-inputs-checkout' },
  @{ Repo='hueyexe/frontend-agent-skills';      Path='information-architecture-navigation'; Name='information-architecture-navigation' },
  @{ Repo='hueyexe/frontend-agent-skills';      Path='interaction-patterns-components';     Name='interaction-patterns-components' },
  @{ Repo='hueyexe/frontend-agent-skills';      Path='ui-visual-composition';                Name='ui-visual-composition' },
  @{ Repo='hueyexe/frontend-agent-skills';      Path='accessibility-inclusive-design';       Name='accessibility-inclusive-design' },
  @{ Repo='github/awesome-copilot';             Path='skills/premium-frontend-ui';           Name='premium-frontend-ui' },
  @{ Repo='spencerpauly/awesome-cursor-skills'; Path='resources/using-ui-stack';             Name='using-ui-stack' },
  @{ Repo='spencerpauly/awesome-cursor-skills'; Path='resources/fixing-broken-links';        Name='fixing-broken-links' }
)

$destRoots = @((Join-Path $root '.cursor\skills'), (Join-Path $root '.github\skills'))
foreach ($d in $destRoots) { New-Item -ItemType Directory -Force -Path $d | Out-Null }

$cloned = @{}
function Ensure-Clone($repo) {
  if ($cloned.ContainsKey($repo)) { return $cloned[$repo] }
  $dir = Join-Path $tmp ($repo -replace '/','__')
  Write-Host "Clone $repo ..." -ForegroundColor Cyan
  git clone --depth 1 "https://github.com/$repo.git" $dir 2>&1 | Out-Null
  $cloned[$repo] = $dir
  return $dir
}

foreach ($t in $targets) {
  $repoDir = Ensure-Clone $t.Repo
  if (-not (Test-Path $repoDir)) { Write-Warning "Khong clone duoc $($t.Repo) - kiem tra mang/Git."; continue }
  $src = Join-Path $repoDir ($t.Path -replace '/', '\')
  if (-not (Test-Path (Join-Path $src 'SKILL.md'))) {
    Write-Warning "Khong tim thay SKILL.md tai $($t.Repo)/$($t.Path) - cai thu cong theo docs/05 Phan B."
    continue
  }
  foreach ($destRoot in $destRoots) {
    $dest = Join-Path $destRoot $t.Name
    if ((Test-Path $dest) -and (Test-Path (Join-Path $dest 'SKILL.md'))) {
      Write-Host "Bo qua (da ton tai): $dest" -ForegroundColor Yellow; continue
    }
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse -Force -LiteralPath $src -Destination $dest
    if (Test-Path (Join-Path $dest 'SKILL.md')) {
      Write-Host "Da cai: $dest" -ForegroundColor Green
    } else {
      Write-Warning "Copy that bai: $dest"
    }
  }
}
Write-Host "`nHoan tat. Mo lai Cursor/VS Code roi go '/' trong chat Agent de kiem tra skills (docs/05 Phan E)."
Write-Host "Thu muc tam: $tmp (xoa tay neu can)"

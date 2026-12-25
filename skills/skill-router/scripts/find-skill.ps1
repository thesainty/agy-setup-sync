param(
  [string]$Query = "",
  [int]$Top = 5,
  [switch]$Rebuild
)

$ErrorActionPreference = "Stop"
$SkillRoot = Join-Path $env:USERPROFILE ".gemini\config\skills"
$PluginsRoot = Join-Path $env:USERPROFILE ".gemini\config\plugins"
$CatalogPath = Join-Path $PSScriptRoot "..\catalog.json"

function Get-SkillFrontmatter([string]$FilePath) {
  $lines = Get-Content -Path $FilePath -TotalCount 45 -Encoding UTF8 -ErrorAction SilentlyContinue
  if (-not $lines) { return $null }
  $name = ""
  $desc = ""
  $inFm = $false
  $inDesc = $false
  foreach ($l in $lines) {
    if ($l.Trim() -eq "---") {
      if (-not $inFm) { $inFm = $true; continue } else { break }
    }
    if (-not $inFm) { continue }
    if ($l -match '^\s*name:\s*(.+)$') {
      $name = $Matches[1].Trim().Trim('"').Trim("'")
      $inDesc = $false
    }
    elseif ($l -match '^\s*description:\s*(.*)$') {
      $val = $Matches[1].Trim()
      if ($val -in @(">", ">-", "|", "|-", "")) {
        $inDesc = $true
      } else {
        $desc = $val.Trim('"').Trim("'")
        $inDesc = $false
      }
    }
    elseif ($inDesc) {
      if ($l -match '^\s{2,}(.+)$') {
        $desc = ($desc + " " + $Matches[1].Trim()).Trim()
      } else {
        $inDesc = $false
      }
    }
  }
  if (-not $name) {
    $name = Split-Path (Split-Path $FilePath -Parent) -Leaf
  }
  return [PSCustomObject]@{
    name = $name
    description = $desc
    path = $FilePath
  }
}

function Build-Catalog {
  $items = New-Object System.Collections.Generic.List[object]
  $seen = @{}

  if (Test-Path $SkillRoot) {
    Get-ChildItem -Path $SkillRoot -Directory -ErrorAction SilentlyContinue | ForEach-Object {
      if ($_.Name -eq "skill-router") { return }
      $md = Join-Path $_.FullName "SKILL.md"
      if (Test-Path $md) {
        $meta = Get-SkillFrontmatter $md
        if ($meta -and -not $seen.ContainsKey($meta.name)) {
          $seen[$meta.name] = $true
          $items.Add($meta)
        }
      }
    }
  }

  if (Test-Path $PluginsRoot) {
    Get-ChildItem -Path $PluginsRoot -Directory -ErrorAction SilentlyContinue | ForEach-Object {
      $pSkills = Join-Path $_.FullName "skills"
      if (Test-Path $pSkills) {
        Get-ChildItem -Path $pSkills -Directory -ErrorAction SilentlyContinue | ForEach-Object {
          $md = Join-Path $_.FullName "SKILL.md"
          if (Test-Path $md) {
            $meta = Get-SkillFrontmatter $md
            if ($meta -and -not $seen.ContainsKey($meta.name)) {
              $seen[$meta.name] = $true
              $items.Add($meta)
            }
          }
        }
      }
    }
  }

  $payload = [PSCustomObject]@{
    count = $items.Count
    built_at = (Get-Date).ToString("o")
    skills = $items
  }
  $json = $payload | ConvertTo-Json -Depth 4
  [System.IO.File]::WriteAllText($CatalogPath, $json, [System.Text.UTF8Encoding]::new($false))
  return $payload
}

$currentSkillFolders = if (Test-Path $SkillRoot) { (Get-ChildItem -Path $SkillRoot -Directory -ErrorAction SilentlyContinue).Count } else { 0 }
$needBuild = $Rebuild -or (-not (Test-Path $CatalogPath))
if (-not $needBuild) {
  $cat = Get-Content -Path $CatalogPath -Raw -Encoding UTF8 | ConvertFrom-Json
  if ([math]::Abs($cat.count - $currentSkillFolders) -gt 60 -or ((Get-Date) - (Get-Item $CatalogPath).LastWriteTime).TotalDays -gt 3) {
    $needBuild = $true
  }
}
if ($needBuild) {
  $cat = Build-Catalog
}

if (-not $Query.Trim()) {
  Write-Output "Catalog ready: $($cat.count) skills indexed at $CatalogPath"
  exit 0
}

# Stopwords to ignore
$stop = @("the","a","an","to","for","of","in","on","at","by","with","and","or","is","are","be","my","me","i","we","you","can","want","need","make","create","build","help","please","pls","this","that","it","from","into","about","how","do","use","using","some","all","new")

# Expand common synonyms so natural prompts match exact skill terms
$synMap = @{
  "reel" = @("reels","instagram","ig-reel","video-edit","9:16","captions","tiktok","short")
  "reels" = @("reel","instagram","ig-reel","video-edit","9:16","captions","tiktok","short")
  "subtitle" = @("subtitles","caption","captions","captions-overlay","video-edit","ffmpeg")
  "subtitles" = @("subtitle","caption","captions","captions-overlay","video-edit","ffmpeg")
  "ppt" = @("pptx","powerpoint","slides","slide","deck","presentation","ppt-master")
  "powerpoint" = @("pptx","ppt","slides","deck","presentation","ppt-master")
  "slides" = @("pptx","ppt","presentation","deck","ppt-master")
  "word" = @("docx","document")
  "excel" = @("xlsx","spreadsheet")
  "autocad" = @("dwg","dxf","omnicad","cad","drafting","floorplan")
  "cad" = @("dwg","dxf","omnicad","autocad","3d","parametric")
  "house" = @("architectural","floorplan","interior","building")
  "room" = @("interior","floorplan","furniture","sh3d")
  "furniture" = @("cabinet","desk","shelf","joinery","woodworking","custom")
  "website" = @("web","frontend","nextjs","react","html","css","ui","landing")
  "app" = @("mobile","flutter","react-native","expo","ios","android","ui","ux")
  "animation" = @("motion","gsap","framer-motion","hyperframes","animate","3d")
  "animations" = @("motion","gsap","framer-motion","hyperframes","animate")
  "youtube" = @("yt","shorts","retention","thumbnail","script")
  "instagram" = @("ig","reel","carousel","caption","story")
  "cleanup" = @("maintenance","cache","disk","storage","pc")
  "logo" = @("brand","svg","icon","mark","logo-design")
  "diagram" = @("architecture","flowchart","svg","archify","diagram-design")
  "humanize" = @("humanizer","ai-writing","rewrite","natural")
  "clone" = @("replica","reverse-engineer","rebuild")
}

$qLower = $Query.ToLowerInvariant()
$rawTokens = [regex]::Matches($qLower, '[a-z0-9][a-z0-9\-\+\.#]*') | ForEach-Object { $_.Value }
$tokens = New-Object System.Collections.Generic.HashSet[string]
$expanded = New-Object System.Collections.Generic.HashSet[string]

foreach ($t in $rawTokens) {
  if ($t.Length -ge 2 -and ($stop -notcontains $t)) {
    [void]$tokens.Add($t)
    if ($synMap.ContainsKey($t)) {
      foreach ($s in $synMap[$t]) { [void]$expanded.Add($s) }
    }
  }
}

$scored = foreach ($sk in $cat.skills) {
  $nameL = $sk.name.ToLowerInvariant()
  $descL = if ($sk.description) { $sk.description.ToLowerInvariant() } else { "" }
  $score = 0.0

  # Exact whole-word name mention in query
  if ($qLower -match "(^|[^a-z0-9])$([regex]::Escape($nameL))([^a-z0-9]|$)") { $score += 25.0 }

  foreach ($t in $tokens) {
    $esc = [regex]::Escape($t)
    if ($nameL -eq $t) { $score += 15.0 }
    elseif ($nameL -match "(^|-)$esc(-|$)") { $score += 10.0 }
    elseif ($nameL.Contains($t)) { $score += 6.0 }

    if ($descL -match "\b$esc\b") { $score += 4.0 }
    elseif ($descL.Contains($t)) { $score += 2.0 }
  }

  foreach ($e in $expanded) {
    if ($tokens.Contains($e)) { continue }
    $esc = [regex]::Escape($e)
    if ($nameL -match "(^|-)$esc(-|$)") { $score += 4.5 }
    elseif ($nameL.Contains($e)) { $score += 2.5 }
    if ($descL -match "\b$esc\b") { $score += 1.5 }
  }

  if ($score -gt 0) {
    [PSCustomObject]@{
      Score = [math]::Round($score, 1)
      Name = $sk.name
      Path = $sk.path
      Description = if ($sk.description.Length -gt 140) { $sk.description.Substring(0, 140) + "..." } else { $sk.description }
    }
  }
}

$results = $scored | Sort-Object Score -Descending | Select-Object -First $Top
if (-not $results) {
  Write-Output "No matching skills found for: $Query"
  exit 0
}

Write-Output "Top $($results.Count) matching skills (out of $($cat.count) indexed):"
foreach ($r in $results) {
  Write-Output ("[{0,4}] {1} -> {2}" -f $r.Score, $r.Name, $r.Path)
  if ($r.Description) { Write-Output ("       {0}" -f $r.Description) }
}

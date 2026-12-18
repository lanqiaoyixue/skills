# skills

## [个人学习教练](personal-learning-coach/SKILL.md)

支持学习路径规划、错误模拟、理解检查和费曼复述等六种学习模式。

### 在 Windows 上安装

在 PowerShell 中进入这个仓库的根目录，执行以下命令。若已安装，请先对比本地修改。

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$HOME\.codex" }
$dest = Join-Path $root 'skills\personal-learning-coach'
if (Test-Path $dest) { throw "已存在 $dest，请先检查本地版本" }
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Copy-Item .\personal-learning-coach\SKILL.md $dest
```

重启 Codex 后，在新对话中试试这句话。

> 用 $personal-learning-coach 教我计算 Buck 电感。先让我自己推导，再帮我检查单位和假设。

## [硬件设计导师](hardware-design-coach/SKILL.md)

支持原理图审查、选型推导、PCB 检查和样机调试。可独立使用，计算练习需要 Python 3。

- [Buck 计算练习](hardware-design-coach/references/buck.md)
- [审图与调试清单](hardware-design-coach/references/review.md)

在仓库根目录用 PowerShell 安装，已有版本请先对比。

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$HOME\.codex" }
$dest = Join-Path $root 'skills/hardware-design-coach'
if (Test-Path $dest) { throw "已存在 $dest，请先检查本地版本" }
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Copy-Item ./hardware-design-coach $dest -Recurse
```

重启 Codex 后在新对话试用。

> 用 $hardware-design-coach 带我算 24 V 转 10 V 的 Buck 电感。先让我自己算，再帮我检查。不要修改原理图。

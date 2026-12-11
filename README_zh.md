# journey-tactic-skill

为中国省市的单地、多城旅行制作中文攻略。技能会一次收集偏好，联网核实景点、餐饮、住宿和交通，把可编辑的 TeX 源文件和同名 PDF 放在调用它的工作区根目录。

将整个目录放入所用 agent 的技能目录，或直接请 agent 阅读 [SKILL.md](SKILL.md)。例如：`用 journey-tactic-skill 帮我规划<目的地>的<季节>旅行。`

规划需要联网。TeX 编译需要 Python 3、XeLaTeX、ctex、Fandol 字体以及 geometry、xcolor、hyperref 宏包。首次生成时，agent 会自动编译 PDF。自行修改攻略后，将下方尖括号占位符替换为实际值，在当前目录运行以下命令即可重新生成 PDF。

```sh
python3 "<技能根目录>/scripts/build.py" "<攻略主文件名>.tex"
```

缺少 XeLaTeX 或所需宏包时，agent 会额外生成可离线阅读的 HTML，并使用 Chrome、Edge 或 Chromium 导出同名 PDF。修改 HTML 后也可重新编译：

```sh
python3 "<技能根目录>/scripts/build_html.py" "<攻略主文件名>.html"
```

[English](README.md)

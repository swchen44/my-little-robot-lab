from pathlib import Path
import json,html,re
import mistune
root=Path(__file__).resolve().parents[1]
site=root/'site';site.mkdir(exist_ok=True)
md=mistune.create_markdown(escape=True,plugins=['table','strikethrough','url','task_lists'])
pages=[('overview','總計畫','docs/MASTER_PLAN.md'),('media','機器人電影院','docs/learning/MEDIA.md'),('robots','機器人圖鑑與 BOM','docs/research/ROBOTS_BOM.md'),('curriculum','學習計畫與教案','docs/learning/CURRICULUM.md'),('simulation','模擬器研究','docs/research/SIMULATION.md'),('roadmap','六個月技術路線','docs/research/ROADMAP.md'),('research-doc','研究題庫文件','docs/research/RESEARCH_BACKLOG.md'),('portfolio','升學與安全','docs/learning/PORTFOLIO_SAFETY.md'),('experiment-doc','結案模板','docs/templates/EXPERIMENT.md'),('todo-doc','TODO 文件','TODO.md'),('versions','版本紀錄','CHANGELOG.md'),('maintain','維護指南','CONTRIBUTING.md')]
data=json.loads((root/'data/lab.json').read_text()); assert len(data['topics'])==32 and len(data['routes'])==5 and len(data['tasks'])==16
nav=[('home','首頁'),('routes','五條學習路線'),('lab','互動實驗室'),('topics','研究題目選擇器'),('tasks','TODO Dashboard')]+[(a,b) for a,b,_ in pages]
nav_html=''.join(f'<a href="#{a}">{b}</a>' for a,b in nav)
# Keep original sources in deployed website, accessible offline.
for a,b,p in pages:
 f=site/'sources'/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text((root/p).read_text(),encoding='utf-8')
sections=[]
for i,(a,b,p) in enumerate(pages,1):
 rendered=md((root/p).read_text());rendered=rendered.replace('<table>','<div class="table-wrap" tabindex="0" role="region" aria-label="可橫向捲動的表格"><table>').replace('</table>','</table></div>');rendered=rendered.replace('<h1>','<h2>').replace('</h1>','</h2>')
 sections.append(f'<section class="doc searchable" id="{a}" data-title="{b}"><div class="eyebrow">RESEARCH NOTES / {i:02}</div><p class="meta"><a href="sources/{p}">原始 Markdown ↗</a> · 研究草案</p>{rendered}</section>')
# HTML embedded data works when opened via file:// (no fetch required).
jsdata=json.dumps(data,ensure_ascii=False).replace('<','\\u003c')
template=(root/'tools/template.html').read_text()
output=template.replace('@@NAV@@',nav_html).replace('@@DOCS@@','\n'.join(sections)).replace('@@DATA@@',jsdata)
(site/'index.html').write_text(output,encoding='utf-8')
(site/'.nojekyll').touch();print(f'Built {len(pages)} documents, {len(data["topics"])} research topics, {len(data["tasks"])} tasks')

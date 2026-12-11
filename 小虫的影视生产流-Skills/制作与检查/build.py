"""Refresh indexes from maintained skill sources; never regenerate role rules."""
from pathlib import Path
import hashlib
import json

PACKAGE = Path(__file__).resolve().parents[1]
WORKSPACE = PACKAGE.parent
BASE = WORKSPACE / '影视生产系统规范/规范整合稿_2026-09-05'

ROLES = [
    ('control', '总控'),
    ('production-control', '生产控制部'),
    ('professional-control', '专业控制部'),
    ('registry', '资料与资产登记部'),
    ('consultant', '专业顾问单元'),
    ('capability-builder', '专业能力建设单元'),
    ('library', '共享能力库'),
    ('preproduction-control', '前期准备分控'),
    ('script-breakdown', '剧本与资产拆解'),
    ('asset-priority', '资产生产优先级编排'),
    ('project-style', '项目风格锁定'),
    ('asset-control', '资产生产分控'),
    ('character-assets', '人物资产制作执行单元'),
    ('scene-assets', '场景资产制作执行单元'),
    ('prop-assets', '道具与载具资产制作执行单元'),
    ('creature-assets', '生物、怪物与形态变体资产制作执行单元'),
    ('vfx-assets', 'VFX资产制作执行单元'),
    ('voice-assets', '角色声音资产制作执行单元'),
    ('shot-control', '影视镜头生产分控'),
    ('scene-design', '场戏设计综合执行'),
    ('shot-design', '分镜与镜头设计综合执行'),
    ('video-prompt', '视频生成综合执行'),
]

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')

def dump(path, obj):
    write(path, json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def main():
    # SKILL.md and runtime.md are maintained sources. The old scaffolding
    # templates predated authorized revisions and could silently undo them.
    frozen = json.loads((BASE/'修订依据/正式冻结记录.json').read_text(encoding='utf-8-sig'))
    for item in frozen['files']:
        if hashlib.sha256((BASE/item['path']).read_bytes()).hexdigest() != item['sha256']:
            raise RuntimeError('冻结正文校验不符：' + item['path'])
    skills = PACKAGE/'skills'
    expected = {'xcflow-' + row[0] for row in ROLES}
    actual = {p.parent.name for p in skills.glob('xcflow-*/SKILL.md')}
    if actual != expected:
        raise RuntimeError('岗位入口集合不符：' + str(sorted(actual ^ expected)))
    if not (skills/'xcflow-control/references/runtime.md').is_file():
        raise RuntimeError('缺少当前运行与衔接说明')
    role_index = []
    for suffix, role in ROLES:
        name = 'xcflow-' + suffix
        path = skills/name/'SKILL.md'
        body = path.read_text(encoding='utf-8-sig')
        parts = body.split('---', 2)
        if len(parts) != 3 or parts[0].strip():
            raise RuntimeError('岗位入口缺少 frontmatter：' + name)
        fields = dict(line.split(':', 1) for line in parts[1].splitlines() if ':' in line and not line.startswith(' '))
        if fields.get('name', '').strip() != name:
            raise RuntimeError('岗位入口名称不符：' + name)
        description = json.loads(fields['description'].strip())
        if not isinstance(description, str) or not description.strip():
            raise RuntimeError('岗位描述为空：' + name)
        role_index.append({'name': name, 'role': role, 'path': f'../../{name}/SKILL.md', 'description': description})
    table = '# 小虫的影视生产流｜实际岗位入口\n\n' + '\n'.join(
        f'- [{x["role"]}](../../{x["name"]}/SKILL.md) · `{x["name"]}`' for x in role_index) + '\n'
    write(skills/'xcflow-control/references/roles.md', table)
    dump(skills/'xcflow-control/references/roles.json', role_index)
    binding_path = skills/'xcflow-control/references/bindings.json'
    bindings = json.loads(binding_path.read_text(encoding='utf-8-sig')) if binding_path.exists() else {}
    bindings.update({
        'system': '小虫的影视生产流', 'workspace': '../../../..',
        'normative_root': '../../../../影视生产系统规范/规范整合稿_2026-09-05',
        'library_root': '../../../../共享能力库', 'frozen_files': frozen['files']})
    dump(binding_path, bindings)
    production_index = [dict(row, path=f"../skills/{row['name']}/SKILL.md") for row in role_index]
    dump(PACKAGE/'制作与检查/岗位清单.json', production_index)
    print(json.dumps({'skills_verified': len(role_index), 'frozen_files_verified': len(frozen['files']),
                      'role_rules_preserved': True, 'package': str(PACKAGE)}, ensure_ascii=False))

if __name__=='__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    main()

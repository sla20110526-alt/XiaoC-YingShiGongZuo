"""Verify the current release inventory; refresh only during an authorized release."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import os
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = '跨电脑接入/完整文件清单.json'
EXCLUDED_DIRS = {'.git', '.xcflow-local', '__pycache__'}
EXCLUDED_NAMES = {'.git', '.DS_Store', 'Thumbs.db', '.env'}
# Machine-specific receipts and reviews with off-repository project evidence.
LOCAL_REPORTS = {
    '小虫的影视生产流-Skills/检查与联调记录/' + name
    for name in (
        '资产设计与Prompt落实-2026-12-09.md',
        '全流程核查与跨次生成连续性-2026-12-09.md',
        '人物表演设计落实-2026-12-09.md',
        '分镜设计思路与镜头语言落实-2026-12-09.md',
        '视频分层装配与三岗意图传递-2026-12-10.md',
        '全流程复查与问题清单-2026-12-10.md',
    )
}


def excluded(path):
    return (any(part in EXCLUDED_DIRS for part in path.parts)
            or path.as_posix() in LOCAL_REPORTS
            or path.name in EXCLUDED_NAMES or path.name.startswith('.env.')
            or path.name.endswith(('.pyc', '.xcflow-writing')))


def release_files(root):
    """Use the same scope for a Git checkout and a downloaded archive."""
    root = Path(root).resolve()
    found = {}
    for directory, dirs, names in os.walk(root, followlinks=False):
        base = Path(directory)
        for name in list(dirs):
            p = base / name
            if excluded(p.relative_to(root)):
                dirs.remove(name)
            elif p.is_symlink() or not p.resolve().is_relative_to(root):
                raise ValueError('发布目录不能指向仓库外或符号链接：' + str(p))
        for name in names:
            p = base / name
            rel = p.relative_to(root).as_posix()
            if rel == MANIFEST or excluded(PurePosixPath(rel)):
                continue
            if p.is_symlink() or not p.resolve().is_relative_to(root):
                raise ValueError('发布文件不能指向仓库外或符号链接：' + rel)
            found[rel] = p
    return found


def check(root=ROOT):
    root = Path(root).resolve()
    manifest = json.loads((root / MANIFEST).read_text(encoding='utf-8-sig'))
    actual = release_files(root)
    errors, listed = [], set()
    for item in manifest['files']:
        rel = item['path']
        path = PurePosixPath(rel)
        if path.is_absolute() or '..' in path.parts or '\\' in rel or ':' in rel:
            errors.append('清单路径无效：' + rel)
            continue
        if rel in listed:
            errors.append('清单路径重复：' + rel)
            continue
        listed.add(rel)
        p = actual.get(rel)
        if p is None:
            errors.append('清单文件缺失或不在发布范围：' + rel)
            continue
        data = p.read_bytes()
        if len(data) != item['bytes'] or hashlib.sha256(data).hexdigest() != item['sha256']:
            errors.append('清单校验值不符：' + rel)
    errors.extend('发布文件未列入清单：' + rel for rel in sorted(set(actual) - listed))
    if manifest.get('release_files_excluding_this_manifest') != len(manifest['files']):
        errors.append('清单数量字段与条目数不符')
    return {'release': manifest['release'], 'files': len(manifest['files']),
            'actual_files': len(actual), 'errors': errors}


def refresh(root=ROOT, release=None):
    root = Path(root).resolve()
    target = root / MANIFEST
    original = target.read_bytes()
    manifest = json.loads(original.decode('utf-8-sig'))
    rows = []
    for rel, p in sorted(release_files(root).items()):
        data = p.read_bytes()
        rows.append({'path': rel, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
    manifest.update({'schema_version': 2, 'files': rows,
                     'release_files_excluding_this_manifest': len(rows),
                     'inventory_scope': '仓库完整发布文件，排除本清单自身、.git、.xcflow-local、__pycache__、*.pyc、.DS_Store、Thumbs.db、.env、.env.*、*.xcflow-writing 及六份仅供本机使用的项目复查与安装回执。其余新增文件仍须入清单。',
                     'source_comparison_note': 'source_comparison 及其计数保留接入和既往修订的来源对照；当前发布内容以 files 的实际字节与校验值为准。'})
    if release:
        manifest['release'] = release
    text = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
    if b'\r\n' in original:
        text = text.replace('\n', '\r\n')
    data = text.encode('utf-8')
    if original != data:
        temp = target.with_name(target.name + '.xcflow-writing')
        with temp.open('xb') as f:
            f.write(data)
        os.replace(temp, target)
    return check(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['check', 'refresh'])
    parser.add_argument('--release', help='Release identifier for an authorized refresh')
    args = parser.parse_args()
    if args.action == 'check' and args.release:
        parser.error('--release is only valid with refresh')
    result = check() if args.action == 'check' else refresh(release=args.release)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result['errors'] else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError) as e:
        print('发布清单未通过：' + str(e))
        raise SystemExit(1)

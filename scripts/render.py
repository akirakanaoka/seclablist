"""Render the directory from data/ using only the Python standard library."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'


def read(name):
    return json.loads((DATA / (name + '.json')).read_text(encoding='utf-8'))


def render():
    schools, labs, people, entries = map(read, ['institutions', 'labs', 'researchers', 'entries'])
    sections = {'lab_site': [], 'other': []}
    seen = {}
    for row in entries:
        eid, inst = row['id'], row['institution']
        if eid in seen or not row['researchers'] or not row['url'].startswith(('https://', 'http://')):
            raise ValueError(eid)
        if 'parent' in row and seen[row['parent']]['institution'] != inst:
            raise ValueError(eid)
        if 'duplicate_of' in row and row['duplicate_of'] not in seen:
            raise ValueError(eid)
        seen[eid] = row
        f = row.get('format', {})
        prefix = f.get('prefix', '* [')
        suffix = f.get('suffix', '')
        sep = f.get('separator', ' ')
        label = schools[inst] + sep if sep else ''
        names = '、'.join(people[r] + ('\t' if f.get('tab_before_title') == r else '')
                         + ('' if f.get('no_title') else '先生') for r in row['researchers'])
        if row['unit']:
            lab = labs[row['unit']]
            if lab['institution'] != inst:
                raise ValueError(eid)
            label += lab['name']
            if not f.get('separate_line') and not f.get('omit_researcher_names'):
                label += f.get('gap', '　') + '（' + names + '）'
        else:
            label += names
        line = prefix + label + '](' + row['url'] + ')' + suffix
        if f.get('separate_line'):
            line += '\n    - ' + names
        if not row['visible']:
            pad = f.get('comment_padding', '')
            line = '<!--' + pad + line + pad + '-->'
        sections[row['section']].append(line)
    doc = (DATA / 'README.template.md').read_text(encoding='utf-8')
    for key, lines in sections.items():
        doc = doc.replace('{{' + key + '}}', '\n'.join(lines))
    return doc.encode('utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='replace README.md after reviewing data changes')
    args = parser.parse_args()
    target = ROOT / 'README.md'
    result = render()
    if args.write:
        target.write_bytes(result)
    elif target.read_bytes().replace(b'\r\n', b'\n') != result:
        raise SystemExit('README.md differs from rendered data')
    else:
        print('README.md matches rendered data')

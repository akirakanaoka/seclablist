"""Render the directory from data/ using only the Python standard library."""
import argparse
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
METADATA = 'README.metadata'
JST = timezone(timedelta(hours=9))

# Compare by the base kana first; use the original reading to break ties
# for voiced sounds, semi-voiced sounds and small kana.
SMALL_KANA = str.maketrans('ぁぃぅぇぉっゃゅょゎゕゖ', 'あいうえおつやゆよわかけ')
KANA_ROWS = (
    ('あ行', 'あいうえお'),
    ('か行', 'かきくけこ'),
    ('さ行', 'さしすせそ'),
    ('た行', 'たちつてと'),
    ('な行', 'なにぬねの'),
    ('は行', 'はひふへほ'),
    ('ま行', 'まみむめも'),
    ('や行', 'やゆよ'),
    ('ら行', 'らりるれろ'),
    ('わ行', 'わゐゑをん'),
)
KANA_GROUP = {kana: heading for heading, kana_row in KANA_ROWS for kana in kana_row}
# A prolonged vowel is compared as its corresponding vowel.
KANA_VOWEL = dict(zip(
    'あかさたなはまやらわいきしちにひみりゐうくすつぬふむゆるえけせてねへめれゑおこそとのほもよろを',
    'あ'*10 + 'い'*9 + 'う'*9 + 'え'*9 + 'お'*10,
))


def read(name):
    return json.loads((DATA / (name + '.json')).read_text(encoding='utf-8'))


def write_json(name, obj):
    (DATA / (name + '.json')).write_text(
        json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8'
    )


def base_kana(reading):
    """Normalize hiragana for the primary five-row/character ordering."""
    plain = ''.join(c for c in unicodedata.normalize('NFD', reading)
                    if not unicodedata.combining(c)).translate(SMALL_KANA)
    result = []
    for char in plain:
        if char == 'ー' and result:
            char = KANA_VOWEL.get(result[-1], char)
        result.append(char)
    return ''.join(result)


def gojuon_key(reading):
    return base_kana(reading), reading


def validate(schools, readings, labs, people, entries):
    if schools.keys() != readings.keys():
        missing = sorted(schools.keys() - readings.keys())
        extra = sorted(readings.keys() - schools.keys())
        raise ValueError(f'Institution readings must match institutions.json: missing={missing}, extra={extra}')
    for inst, reading in readings.items():
        if not isinstance(reading, str) or not re.fullmatch(r'[ぁ-ゖー]+', reading):
            raise ValueError(f'{inst}: reading must be in hiragana')
        if base_kana(reading)[0] not in KANA_GROUP:
            raise ValueError(f'{inst}: invalid initial kana')
    if len(set(schools.values())) != len(schools):
        raise ValueError('Duplicate institution names')

    seen = {}
    for row in entries:
        eid, inst = row['id'], row['institution']
        if eid in seen or not row['researchers'] or not row['url'].startswith(('https://', 'http://')):
            raise ValueError(eid)
        if inst not in schools or row['section'] not in ('lab_site', 'other'):
            raise ValueError(eid)
        if 'parent' in row and seen[row['parent']]['institution'] != inst:
            raise ValueError(eid)
        if 'duplicate_of' in row and row['duplicate_of'] not in seen:
            raise ValueError(eid)
        if any(r not in people for r in row['researchers']):
            raise ValueError(eid)
        if row['unit'] and labs[row['unit']]['institution'] != inst:
            raise ValueError(eid)
        seen[eid] = row


def named_researchers(row):
    """Only count IDs whose names are actually shown in the public list."""
    if row.get('format', {}).get('omit_researcher_names') and row['unit']:
        return []
    return row['researchers']


def entry_line(row, labs, people):
    # Historical formatting (indentation/spacing/HTML comments) is no longer
    # needed. Retain decisions about whether to show names and honorifics.
    fmt = row.get('format', {})
    names = '、'.join(people[r] + ('' if fmt.get('no_title') else '先生')
                     for r in named_researchers(row))
    if row['unit']:
        label = labs[row['unit']]['name']
        if names and not fmt.get('separate_line'):
            label += '（' + names + '）'
    else:
        label = names
    line = '- [' + label + '](' + row['url'] + ')'
    if row['section'] == 'other':
        line += '〔教員紹介等〕'
    if row['unit'] and names and fmt.get('separate_line'):
        line += '\n  - ' + names
    return line


def directory_parts(schools, readings, labs, people, entries):
    validate(schools, readings, labs, people, entries)
    grouped = defaultdict(list)
    for row in entries:
        if row['visible']:
            grouped[row['institution']].append(row)

    by_kana = defaultdict(list)
    for inst in sorted(grouped, key=lambda i: (gojuon_key(readings[i]), schools[i], i)):
        by_kana[KANA_GROUP[base_kana(readings[inst])[0]]].append(inst)

    blocks = []
    jumps = []
    for heading, _ in KANA_ROWS:
        if heading not in by_kana:
            continue
        jumps.append(f'[{heading}](#{heading})')
        blocks.append('## ' + heading)
        for inst in by_kana[heading]:
            # Stable sort: existing data order within each link category.
            rows = sorted(grouped[inst], key=lambda row: row['section'] != 'lab_site')
            blocks.append('### ' + schools[inst] + '\n\n' +
                          '\n'.join(entry_line(row, labs, people) for row in rows))

    visible = [row for rows in grouped.values() for row in rows]
    n_people = len({r for row in visible for r in named_researchers(row)})
    statistics = (f'**掲載機関：{len(grouped)}機関 ／ 掲載項目：{len(visible)}件'
                  f' ／ 氏名掲載教員：{n_people}名（重複除外）**')
    return statistics, ' ｜ '.join(jumps), '\n\n'.join(blocks)


def render(update_metadata=False):
    schools, readings, labs, people, entries = map(
        read, ['institutions', 'institution_readings', 'labs', 'researchers', 'entries']
    )
    stats, index, directory = directory_parts(schools, readings, labs, people, entries)
    doc = (DATA / 'README.template.md').read_text(encoding='utf-8')
    for key, value in [('statistics', stats), ('index', index), ('directory', directory)]:
        doc = doc.replace('{{' + key + '}}', value)
    # Hash the rendered content without the date so CI remains deterministic
    # on later days, and no-op re-renders do not reset the update date.
    fingerprint = sha256(doc.encode('utf-8')).hexdigest()
    try:
        metadata = read(METADATA)
    except FileNotFoundError:
        metadata = {}
    if metadata.get('content_sha256') != fingerprint:
        if not update_metadata:
            raise SystemExit('README metadata is out of date; run python scripts/render.py --write')
        metadata = {'last_updated': datetime.now(JST).date().isoformat(),
                    'content_sha256': fingerprint}
        write_json(METADATA, metadata)
    last_updated = metadata['last_updated']
    if date.fromisoformat(last_updated).isoformat() != last_updated:
        raise ValueError('Invalid last_updated')
    return doc.replace('{{last_updated}}', last_updated).encode('utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true',
                        help='regenerate README and update its metadata if content changed')
    args = parser.parse_args()
    target = ROOT / 'README.md'
    result = render(update_metadata=args.write)
    if args.write:
        target.write_bytes(result)
    elif target.read_bytes().replace(b'\r\n', b'\n') != result:
        raise SystemExit('README.md differs from rendered data')
    else:
        print('README.md matches rendered data')

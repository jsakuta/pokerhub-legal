"""日本語のページで、語の途中で折り返さないための印（<wbr>）を、文節の切れ目に入れる。

CSS の word-break: keep-all と組で使う（keep-all で語の途中の折り返しを止め、<wbr> の位置でだけ折る）。
word-break: auto-phrase は iOS の Safari が対応していない（2026-12 時点）ため、HTML の側に印を入れる。
文節の切れ目は BudouX（pip install budoux==0.7.0）で判定する。開き括弧の直後と、閉じ括弧・句読点の直前には入れない。

使い方: python ja_wbr.py <フォルダかHTMLファイル>...
<html lang="ja"> のページの <body> だけを書き換える。すでに <wbr> のあるファイルは飛ばす。
"""
import pathlib
import re
import sys

import budoux

PARSER = budoux.load_default_japanese_parser()
CJK = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uff00-\uffef]')
SKIP_OPEN = ('<script', '<style', '<pre', '<code', '<textarea')
SKIP_CLOSE = ('</script', '</style', '</pre', '</code', '</textarea')


def mark(text):
    segs = re.split(r'(&[#\w]+;)', text)  # 文字参照は切らない
    for i, seg in enumerate(segs):
        if i % 2 == 0 and CJK.search(seg):
            phrases = PARSER.parse(seg)
            assert ''.join(phrases) == seg
            segs[i] = '<wbr>'.join(phrases)
    out = ''.join(segs)
    out = re.sub(r'([（「『【〔(“])<wbr>', r'\1', out)
    return re.sub(r'<wbr>([）」』】〕)”、。・])', r'\1', out)


def process(path):
    s = path.read_text(encoding='utf-8')
    if not re.search(r'<html[^>]*\blang="ja"', s) or '<wbr>' in s or '<body' not in s:
        return 0
    head, body = s.split('<body', 1)
    parts = re.split(r'(<[^>]+>)', body)
    depth = 0
    for i, t in enumerate(parts):
        if t.startswith('<'):
            low = t.lower()
            if low.startswith(SKIP_OPEN):
                depth += 1
            elif low.startswith(SKIP_CLOSE):
                depth = max(0, depth - 1)
        elif depth == 0 and CJK.search(t):
            parts[i] = mark(t)
    out = head + '<body' + ''.join(parts)
    assert out.replace('<wbr>', '') == s
    path.write_text(out, encoding='utf-8')
    return out.count('<wbr>')


def main(args):
    for arg in args:
        p = pathlib.Path(arg)
        for f in sorted(p.rglob('*.html') if p.is_dir() else [p]):
            n = process(f)
            if n:
                print(f'{f}: {n}')


if __name__ == '__main__':
    main(sys.argv[1:])

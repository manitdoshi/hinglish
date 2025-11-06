import argparse, os, random
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--in_dir', default='data/raw')
    ap.add_argument('--out_dir', default='data/processed')
    ap.add_argument('--train_ratio', type=float, default=0.9)
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    texts = []
    for p in Path(args.in_dir).glob('*.txt'):
        texts += [l.strip() for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]

    random.shuffle(texts)
    n = len(texts)
    k = int(n * args.train_ratio)
    Path(os.path.join(args.out_dir, 'train.txt')).write_text('\n'.join(texts[:k]), encoding='utf-8')
    Path(os.path.join(args.out_dir, 'val.txt')).write_text('\n'.join(texts[k:]), encoding='utf-8')
    print(f'Prepared splits with total={n}, train={k}, val={n-k}')

if __name__ == '__main__':
    main()
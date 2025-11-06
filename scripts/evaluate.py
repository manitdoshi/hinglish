import argparse
from jiwer import wer, cer

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pred', required=True)
    ap.add_argument('--gold', required=True)
    args = ap.parse_args()

    pred = [l.strip() for l in open(args.pred, encoding='utf-8') if l.strip()]
    gold = [l.strip() for l in open(args.gold, encoding='utf-8') if l.strip()]

    assert len(pred) == len(gold), 'Mismatched lengths'
    print('WER:', wer(gold, pred))
    print('CER:', cer(' '.join(gold), ' '.join(pred)))

if __name__ == '__main__':
    main()
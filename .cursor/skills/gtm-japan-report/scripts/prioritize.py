#!/usr/bin/env python3
"""
prioritize.py — セグメント優先順位付けの補助スクリプト

セグメントごとの「市場魅力度」「勝てる度(適合度)」の因子スコア(1〜5)と重みから、
加重スコア・2×2象限・Tier(1〜4)を機械的に算出し、Markdown表またはCSVで出力する。
採点自体は判断を含むが、重み付けと計算を明示することで議論・調整可能にすることが目的。

使い方:
  # 入力JSONのひな形を出力
  python3 prioritize.py --template > segments.json

  # スコアリング実行(Markdown表)
  python3 prioritize.py --input segments.json --format markdown

  # CSV出力
  python3 prioritize.py --input segments.json --format csv

入力JSONの構造:
{
  "threshold": 3.0,                     # 高/低の境界(1〜5スケール, 既定3.0)
  "weights": {
    "attractiveness": { "<因子>": <重み>, ... },   # 重みは各軸で合計1.0を推奨(自動正規化)
    "winnability":    { "<因子>": <重み>, ... }
  },
  "segments": [
    { "name": "...",
      "attractiveness": { "<因子>": 1〜5, ... },
      "winnability":    { "<因子>": 1〜5, ... } },
    ...
  ]
}
"""

import argparse
import json
import sys


TEMPLATE = {
    "threshold": 3.0,
    "weights": {
        "attractiveness": {
            "market_size": 0.25,   # 市場規模
            "growth": 0.20,        # 成長性
            "pain": 0.25,          # 課題の深刻度/緊急度
            "budget": 0.20,        # 予算の付きやすさ
            "tailwind": 0.10,      # 追い風(規制/トレンド)
        },
        "winnability": {
            "product_fit": 0.25,        # 製品フィット
            "references": 0.20,         # リファレンス実績
            "partner_coverage": 0.20,   # パートナー/SIerカバレッジ
            "motion_fit": 0.15,         # 営業モーション適合
            "differentiation": 0.20,    # 差別化の効きやすさ
        },
    },
    "segments": [
        {
            "name": "金融・大企業・勘定系モダナイゼーション",
            "attractiveness": {"market_size": 5, "growth": 4, "pain": 5, "budget": 4, "tailwind": 5},
            "winnability": {"product_fit": 4, "references": 3, "partner_coverage": 4, "motion_fit": 3, "differentiation": 4},
        },
        {
            "name": "製造・中堅・現場業務の内製化",
            "attractiveness": {"market_size": 4, "growth": 4, "pain": 4, "budget": 3, "tailwind": 4},
            "winnability": {"product_fit": 4, "references": 3, "partner_coverage": 3, "motion_fit": 3, "differentiation": 3},
        },
        {
            "name": "SMB・パッケージ型SaaSニーズ",
            "attractiveness": {"market_size": 3, "growth": 3, "pain": 3, "budget": 2, "tailwind": 3},
            "winnability": {"product_fit": 2, "references": 2, "partner_coverage": 2, "motion_fit": 2, "differentiation": 2},
        },
    ],
}


def weighted_score(scores: dict, weights: dict) -> float:
    """因子スコア(1〜5)と重みから加重平均を返す。重みは自動正規化する。"""
    total_w = sum(weights.get(k, 0) for k in scores)
    if total_w <= 0:
        # 重み未指定なら等加重
        keys = list(scores)
        return sum(scores.values()) / len(keys) if keys else 0.0
    return sum(scores[k] * weights.get(k, 0) for k in scores) / total_w


def tier_of(attr: float, win: float, threshold: float) -> tuple:
    """2×2象限からTierとラベルを返す。"""
    hi_a, hi_w = attr >= threshold, win >= threshold
    if hi_a and hi_w:
        return 1, "Tier1（攻める）"
    if hi_a and not hi_w:
        return 2, "Tier2（育てる）"
    if not hi_a and hi_w:
        return 3, "Tier3（様子見）"
    return 4, "Tier4（見送り）"


def evaluate(data: dict) -> list:
    threshold = float(data.get("threshold", 3.0))
    weights = data.get("weights", {})
    wa = weights.get("attractiveness", {})
    ww = weights.get("winnability", {})
    rows = []
    for seg in data.get("segments", []):
        attr = round(weighted_score(seg.get("attractiveness", {}), wa), 2)
        win = round(weighted_score(seg.get("winnability", {}), ww), 2)
        tier, label = tier_of(attr, win, threshold)
        rows.append({
            "name": seg.get("name", "(無名)"),
            "attractiveness": attr,
            "winnability": win,
            "combined": round((attr + win) / 2, 2),
            "tier": tier,
            "tier_label": label,
        })
    # Tier昇順 → 合成スコア降順
    rows.sort(key=lambda r: (r["tier"], -r["combined"]))
    return rows


def to_markdown(rows: list) -> str:
    out = ["| 順位 | セグメント | 市場魅力度 | 勝てる度 | 合成 | Tier |",
           "|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {r['name']} | {r['attractiveness']} | {r['winnability']} | {r['combined']} | {r['tier_label']} |")
    return "\n".join(out)


def to_csv(rows: list) -> str:
    out = ["rank,segment,attractiveness,winnability,combined,tier"]
    for i, r in enumerate(rows, 1):
        name = r["name"].replace(",", "，")  # カンマ衝突回避
        out.append(f"{i},{name},{r['attractiveness']},{r['winnability']},{r['combined']},{r['tier']}")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="セグメント優先順位付けスコアリング")
    p.add_argument("--input", help="入力JSONファイルのパス")
    p.add_argument("--format", choices=["markdown", "csv"], default="markdown")
    p.add_argument("--template", action="store_true", help="入力JSONのひな形を標準出力に出す")
    args = p.parse_args()

    if args.template:
        print(json.dumps(TEMPLATE, ensure_ascii=False, indent=2))
        return

    if not args.input:
        p.error("--input を指定してください（ひな形は --template）")

    with open(args.input, encoding="utf-8") as f:
        data = json.load(f)

    rows = evaluate(data)
    if args.format == "csv":
        print(to_csv(rows))
    else:
        print(to_markdown(rows))


if __name__ == "__main__":
    main()

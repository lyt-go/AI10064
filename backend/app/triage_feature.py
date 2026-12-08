"""Local TF-IDF 合同要素提取器 with abstention and reviewed examples for AI10064."""
from collections import Counter
from contextlib import closing
from math import log, sqrt
import os
from pathlib import Path
import re
import sqlite3

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/contract", tags=["合同要素提取器"])
SAMPLES = {
    "违约责任": [
        "若甲方逾期支付乙方有权要求按日万分之五支付违约金",
        "任何一方违反本合同约定应赔偿对方因此遭受的全部损失",
        "如因不可抗力导致无法履约双方互不承担违约责任",
        "乙方未按时交付应每日按合同总额千分之一支付逾期罚金"
    ],
    "付款条款": [
        "合同总金额分三期支付首期30%签约后付",
        "甲方应于每月10日前支付上月服务费用",
        "项目验收合格后15个工作日内支付尾款",
        "付款方式为银行转账不接受现金和支票"
    ],
    "保密义务": [
        "双方应对合作过程中知悉的商业秘密承担保密义务",
        "保密期限自合同生效之日起至合同终止后五年",
        "未经对方书面同意不得向第三方披露任何保密信息",
        "员工违反保密义务的由该方承担相应法律责任"
    ],
    "知识产权": [
        "项目开发过程中产生的源代码著作权归甲方所有",
        "双方共同研发的专利技术按贡献比例共享权益",
        "乙方保留其原有技术和工具的知识产权",
        "商标使用权仅限于本合同约定的范围和期限内"
    ],
    "合同期限": [
        "本合同有效期自签署之日起三年",
        "合作期限届满前三十日双方协商续约事宜",
        "试用期为三个月期满后自动转为正式合作",
        "任何一方可提前六十日书面通知对方终止合同"
    ]
}

class Input(BaseModel):
    text: str = Field(min_length=2, max_length=1500, pattern=r"\S")

class Review(BaseModel):
    label: str

def connect():
    path = Path(os.environ.get("CONTRACT_DB", "runtime/contract.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute(
        "CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, text TEXT NOT NULL, suggested TEXT, score REAL, example TEXT, reviewed TEXT)"
    )
    return db

def tokens(text):
    chunks = re.findall(r"[\u3400-\u9fff]+|[a-z0-9]+", text.lower())
    return Counter(
        token
        for chunk in chunks
        for token in (
            [chunk]
            if chunk.isascii() or len(chunk) == 1
            else [chunk[i : i + 2] for i in range(len(chunk) - 1)]
        )
    )

def classify(text, examples):
    documents = [tokens(sample) for _, sample in examples]
    frequency = Counter(term for doc in documents for term in doc)

    def vector(counts):
        return {
            t: (1 + log(n)) * (1 + log((1 + len(documents)) / (1 + frequency[t])))
            for t, n in counts.items()
        }

    query = vector(tokens(text))
    query_norm = sqrt(sum(v * v for v in query.values()))
    scores = {}
    for (label, sample), doc in zip(examples, documents):
        vec = vector(doc)
        denom = query_norm * sqrt(sum(v * v for v in vec.values()))
        sim = sum(v * vec.get(t, 0) for t, v in query.items()) / denom if denom else 0
        if label not in scores or sim > scores[label][0]:
            scores[label] = (sim, sample)
    ranked = sorted(scores, key=lambda label: scores[label][0], reverse=True)
    best = ranked[0]
    score, sample = scores[best]
    runner_up = scores[ranked[1]][0] if len(ranked) > 1 else 0.0
    certain = score >= 0.18 and score - runner_up >= 0.055
    return (best if certain else None, round(score, 4), sample if score else None)

@router.post("/predict")
def predict(item: Input):
    text = item.text.strip()
    if len(text) < 2:
        raise HTTPException(422, "请至少输入两个字符")
    with closing(connect()) as db, db:
        base = [(k, s) for k, samples in SAMPLES.items() for s in samples]
        corpus = {sample: label for label, sample in base}
        for row in db.execute(
            "SELECT text,reviewed FROM records WHERE reviewed IS NOT NULL ORDER BY id"
        ):
            corpus[row["text"]] = row["reviewed"]
        label, score, source = classify(text, [(k, s) for s, k in corpus.items()])
        cursor = db.execute(
            "INSERT INTO records(text,suggested,score,example) VALUES(?,?,?,?)",
            (text, label, score, source),
        )
        return dict(
            id=cursor.lastrowid,
            text=text,
            suggested=label,
            score=score,
            example=source,
            reviewed=None,
        )

@router.get("/recent")
def recent():
    with closing(connect()) as db:
        return {
            "labels": list(SAMPLES),
            "items": [
                dict(r)
                for r in db.execute("SELECT * FROM records ORDER BY id DESC LIMIT 25")
            ],
        }

@router.post("/{item_id}/review")
def review(item_id: int, item: Review):
    if item.label not in SAMPLES:
        raise HTTPException(422, "未知标签")
    with closing(connect()) as db, db:
        if not db.execute(
            "UPDATE records SET reviewed=? WHERE id=?", (item.label, item_id)
        ).rowcount:
            raise HTTPException(404, "记录不存在")
        return dict(id=item_id, reviewed=item.label)

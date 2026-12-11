import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import cohen_kappa_score

BASE = Path(__file__).parent.parent
OUT = BASE / '11_Python_Analysis' / 'output'
OUT.mkdir(parents=True, exist_ok=True)

anno_path = BASE / '06_Completed_Annotations' / 'completed_annotations.csv'
if not anno_path.exists():
    print(f'[INFO] No annotated file yet at {anno_path}. Run after annotation.')
    raise SystemExit

df = pd.read_csv(anno_path)
print(f'Loaded {len(df)} annotated records.')

required = ['record_id','incident_description','threat_category','severity',
            'suspected_intent','indicator_type','evidence_span','affected_asset',
            'incident_status','recommended_action','confidence',
            'annotation_rationale','annotator_id','guideline_version',
            'annotation_timestamp','review_status']
missing = [c for c in required if c not in df.columns]
assert not missing, f'Missing columns: {missing}'

df['span_valid'] = df.apply(lambda r: str(r['evidence_span']) in str(r['incident_description']), axis=1)
print(f\"Evidence-span exact-substring rate: {df['span_valid'].mean():.1%}\")

def dist(col):
    return df[col].dropna().astype(str).str.split(';').explode().str.strip().value_counts()

for col, fname, color in [
    ('threat_category','threat_category_distribution.png','#4A90E2'),
    ('affected_asset','affected_asset_distribution.png','#7B61FF'),
    ('recommended_action','recommended_action_distribution.png','#0A84FF'),
]:
    s = dist(col)
    print(f'\n{col}:\\n{s}')
    s.plot(kind='barh', figsize=(8,5), color=color)
    plt.title(f'{col} distribution (synthetic dataset)')
    plt.tight_layout()
    plt.savefig(OUT / fname, dpi=150)
    plt.close()

for col, fname, color in [
    ('severity','severity_distribution.png','#E94E77'),
    ('suspected_intent','intent_distribution.png','#50E3C2'),
    ('incident_status','incident_status_distribution.png','#F5A623'),
]:
    s = df[col].value_counts()
    print(f'\n{col}:\\n{s}')
    s.plot(kind='bar', color=color)
    plt.title(f'{col} distribution (synthetic dataset)')
    plt.tight_layout()
    plt.savefig(OUT / fname, dpi=150)
    plt.close()

indep_path = BASE / '07_Independent_Annotations' / 'independent_annotations.csv'
if indep_path.exists():
    ind = pd.read_csv(indep_path)
    merged = df.merge(ind, on='record_id', suffixes=('_a','_b'))
    for field in ['severity','suspected_intent','incident_status','confidence']:
        a = merged[f'{field}_a']; b = merged[f'{field}_b']
        k = cohen_kappa_score(a, b)
        agree = (a == b).mean()
        print(f'{field}: raw agreement={agree:.2%}  Cohen kappa={k:.3f}')

print('\nOutputs saved to', OUT)

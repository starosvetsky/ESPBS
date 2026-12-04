"""Read-only editorial release gate. Never edits or publishes articles."""
import argparse,json
from pathlib import Path
def inspect(article,root):
    text='\n\n'.join(article.get('paragraphs',[]))
    problems=[]
    if len(text)<4000:problems.append('requires substantive expansion: below 4000 characters')
    if len(article.get('sources',[]))<2:problems.append('needs additional independent primary-source verification')
    image=article.get('image','')
    if not image.startswith('/energostor-theme/assets/img/editorial/') or not (root/'website/opencart/upload'/image.lstrip('/')).is_file():problems.append('missing local editorial illustration')
    if article.get('kind')=='Новость' and not article.get('event_date'):problems.append('missing event date')
    return {'slug':article['slug'],'characters':len(text),'problems':problems}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--date');p.add_argument('--output');args=p.parse_args()
    root=Path(__file__).resolve().parents[1]
    articles=json.loads((root/'website/editorial/articles.json').read_text(encoding='utf-8'))
    selected=[a for a in articles if not args.date or a.get('published')==args.date]
    rows=[inspect(a,root) for a in selected]
    report={'scope':'Conservative automatic gate; passing does not prove editorial or factual quality. Never pad length to pass.','selected':len(rows),'ready':sum(not r['problems'] for r in rows),'articles':rows}
    if args.output:Path(args.output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'selected':len(rows),'ready':report['ready']}))
    if args.date and (len(rows)!=10 or report['ready']!=10):raise SystemExit(1)

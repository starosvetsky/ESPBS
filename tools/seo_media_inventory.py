"""Read-only aggregate inventory of external catalogue media."""
import json
from pathlib import Path
data=json.loads(Path('/opt/energostor-next/routes.json').read_text())
media=data.get('media',{})
assert isinstance(media,dict)
result={'scope':'routes.json media entries; not an HTTP image availability test',
 'entries':len(media),'with_images':sum(bool(v.get('images')) for v in media.values()),
 'with_documents':sum(bool(v.get('documents')) for v in media.values()),
 'image_references':sum(len(v.get('images',[])) for v in media.values()),
 'document_references':sum(len(v.get('documents',[])) for v in media.values())}
print(json.dumps(result,indent=2))

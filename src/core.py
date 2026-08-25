import json
def run(root):
 items=[{"id":"doc-01","type":"letter","year":1923,"source":"family-donation","digitized":True,"review_required":False},{"id":"doc-02","type":"photo","year":1947,"source":"school-archive","digitized":False,"review_required":True},{"id":"doc-03","type":"newspaper","year":1965,"source":"library-microfilm","digitized":True,"review_required":False}];p=root/"artifacts/archive_index.json";p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(items,indent=2));return p

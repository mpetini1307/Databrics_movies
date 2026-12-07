import requests

session = requests.Session()

headers = {"Accept": "application/json","User-Agent": "films-project (mathias.petini@gmail.com)"}
session.headers.update(headers)

URL_WIKIDATA = "https://www.wikidata.org/w/rest.php/wikibase/v1/entities/items/{id}"

def get_wikidata(id):
    resp = session.get(URL_WIKIDATA.format(id=id))
    if resp.status_code != 200:
        print(id, resp.status_code, resp.text[:200])
    return resp.json()
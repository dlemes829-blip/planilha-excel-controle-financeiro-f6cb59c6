import os
import json
from urllib import request

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_ANON_KEY")

if not url or not key:
    print(json.dumps({"demo": True, "message": "Configure SUPABASE_URL e SUPABASE_ANON_KEY"}))
else:
    req = request.Request(url + "/rest/v1/", headers={"apikey": key, "authorization": "Bearer " + key})
    print(request.urlopen(req, timeout=10).status)

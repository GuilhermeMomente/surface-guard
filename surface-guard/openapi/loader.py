
import yaml

def load_openapi(path):
    try:
        with open(path) as f:
            spec = yaml.safe_load(f)
        fields=set()
        for p in spec.get("paths",{}).values():
            for m in p.values():
                for r in m.get("responses",{}).values():
                    for c in r.get("content",{}).values():
                        for k in c.get("schema",{}).get("properties",{}).keys():
                            fields.add(k)
        return {"fields":list(fields)}
    except:
        return None

from bson import ObjectId
def serialize_course(doc):
    if doc is None: return None
    d=dict(doc)
    oid=d.pop("_id", None)
    # course_id field in dataset vs id
    d["id"]=str(oid) if oid is not None else str(d.get("course_id",""))
    if "course_id" not in d and oid is not None: d["course_id"]=str(oid)
    for k in ["created_at","updated_at"]:
        if k in d and not isinstance(d[k], str):
            try: d[k]=d[k].isoformat()
            except Exception: d[k]=str(d[k])
    d.setdefault("price_type","Free")
    return d
def serialize_user(doc):
    if doc is None: return None
    return {"id": str(doc.get("_id","")), "username": doc.get("username"), "is_active": doc.get("is_active", True), "created_at": str(doc.get("created_at",""))}
def to_object_id(id_str):
    try: return ObjectId(id_str)
    except Exception: return None

from data.loader_data import loadData

def build_chunks(category_dict):
    template = {
        'id': category_dict["id"],
        'title': category_dict["title"], 
        'url': category_dict["url"], 
        'category_id': category_dict["id"]
    }

    description = template.copy()
    description["id"] = description["id"] + "-DESCRIPTION"
    description["text_to_embed"] = category_dict["description"]

    prevent = template.copy()
    prevent["id"] = prevent["id"] + "-PREVENTION"
    prevent["text_to_embed"] = category_dict["prevention"]

    return [description, prevent]
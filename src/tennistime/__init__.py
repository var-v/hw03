import json


def _parse_js_array(text):
    """Input: the text of a JS file. Output: a list of lists, one per match."""
    start = text.index("[")
    end = text.rindex("]") + 1
    return json.loads(text[start:end])
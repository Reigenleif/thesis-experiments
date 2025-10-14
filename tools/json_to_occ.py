import json



def json_to_occ(inp: str) :
    """
    Convert a JSON string to an OpenCASCADE shape.
    """
    sequences = json.loads(inp)
        
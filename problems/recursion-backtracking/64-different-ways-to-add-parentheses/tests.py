def visible():
    return [{'in': {'expression': '2-1-1'}}, {'in': {'expression': '2*3-4*5'}}, {'in': {'expression': '42'}}]

def hidden():
    return [{'in': {'expression': '0'}}, {'in': {'expression': '11+22'}}, {'in': {'expression': '1+1+1+1'}}, {'in': {'expression': '10-5-3-2'}}, {'in': {'expression': '0*5+3-1'}}, {'in': {'expression': '99-99*99'}}, {'in': {'expression': '1+2*3-4*5+6'}}, {'in': {'expression': '2-1*3+4-2*5-1'}}, {'in': {'expression': '3*2-1+4*2-3+5-2'}}]

def visible():
    return [{'in': {'s': '{a,b}c{d,e}f'}}, {'in': {'s': 'abcd'}}, {'in': {'s': '{z,a}{y,x}'}}]

def hidden():
    return [{'in': {'s': 'a'}}, {'in': {'s': '{a}'}}, {'in': {'s': '{c,b,a}'}}, {'in': {'s': 'pre{b,a}mid{d,c}suf'}}, {'in': {'s': '{a,b}{c,d}{e,f}'}}, {'in': {'s': '{a,b,c}{d,e,f}{g,h,i}'}}, {'in': {'s': '{z,y,x,w,v}k{a,b,c,d}'}}, {'in': {'s': '{a,b}{c,d}{e,f}{g,h}{i,j}{k,l}{m,n}'}}, {'in': {'s': '{c,a,b}x{f,d,e}y{i,g,h}z{k,j}{m,l}{o,n}'}}]

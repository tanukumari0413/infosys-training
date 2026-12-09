import re

pattern = r"^[a-z][0-9]+$"

string = "a123"

if re.match(pattern, string):
    print("Pattern matched")
else:
    print("Pattern not matched")

    #match ;foo' only if it is follwed by bar
import re

pattern = r"foo(?=bar)"
text = "foobar"
match = re.search(pattern, text)
print("Match found" if match else "No match found")

#define a pattern to mtch a lowercase letter followed by one or more digit

import re

pattern = r"^[a-z][0-9]+$"

string = "a123"

if re.match(pattern, string):
    print("Pattern matched")
else:
    print("Pattern not matched")
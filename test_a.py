from agents.scanner import scan_product
import json

result = scan_product("maggi noodles")
print(json.dumps(result, indent=2))
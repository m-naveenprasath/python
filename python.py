data = {"a": 1, "b": 2}

# swap keys and values, and convert keys to string
result = {str(v): k for k, v in data.items()}

print(result)


for i,j in data.items():
    print(i,j)
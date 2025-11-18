squares={x:x**2 for x in range(1,11)}
print(squares)

# nested dict

programming_language={
    'python':{"name":"python","use-cases":['ai','ml','ds']},
    'java':{'name':'java','use-cases':['app dev','web dev']}
}

print(programming_language)
print(programming_language.get('java'))
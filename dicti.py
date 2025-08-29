dictionary1={'Google':1,
            'FaceBook':2,
            'Microsoft':3
            }
dictionary2={'GFG':1,
             'Microsoft':2,
             'Youtube':3
             }
dictionary1.update(dictionary2);
for keys, values in dictionary1.items():
    print(keys,values)
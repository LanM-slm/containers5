#providers = {
#    'MTS': ['910', '915'],
#    'Beeline': ['903', '905'],
#    'MegaFon': ['920', '929']
#}
#
#numbers = [
#    '9101234567',
#    '9039876543',
#    '9295554433',
#    '9034567892',
#    '9064738334',
#    '0157869800',
#    '9157387889'
#]
#
#for k,v in providers.items():
#    for el in numbers:
#        code = el[:3]
#        if code in v:
#            print(f'{k}: {el}')


#word = input('Enter a sentence: ').lower()
#count = 0
#symb = ''
#m = {}
#
#for el in word:
#    if el.isalpha():
#        continue
#    if el.isdigit():
#        continue
#    if el == ' ':
#        continue
#
#    if el in m:
#        m[el] += 1
#        count = m[el]
#        symb = el
#    else:
#        m[el] = 1
#
#for key, value in m.items():
#    print(f'{key}: {value}')


#word = input('Enter a sentence: ').lower()
#word1 = input('Enter a second sentence: ').lower()
#m = set()
#n = set()
#
#for el in word:
#    m.add(el)
#for i in word1:
#    n.add(i)
#
#print(f'In the first sentence: {m.difference(n)}')
#print(f'In the second sentence: {n.difference(m)}')


#m = {'Jack': 78, 'Ariana': 89, 'Steve': 56, 'Luiz': 96, 'John': 95, 'Nataly': 100}
#
#for k, v in m.items():
#    if 90 <= v <= 100:
#        print(f'{k}: {v}')


#m = ['forexample@gmail.com', 'annajain@outlook.com', 'jacklondon@mail.ru', 'stevejobs@gmail.com', 'jayjayhope@mail.ru']
#n = {'gmail': [], 'mail': [], 'outlook': []}
#k = []
#a = []
#o = []
#
#for el in m:
#    if '@gmail.com' in el:
#        k.append(el)
#        n['gmail'] = k    
#    if '@outlook.com' in el:
#        o.append(el)
#        n['outlook'] = o
#    if '@mail.ru' in el:
#        a.append(el)
#        n['mail'] = a
#
#for k, v in n.items():
#    print(f'{k}: {v}')



















students = {'Шевченко': {'англійська', 'французька'}, 
            'Мельник': {'китайська', 'японська', 'англійська'}, 
            'Мороз': {'німецька', 'англійська'}, 
            'Коваленко': {'англійська', 'іспанська', 'італійська'}}

foreign_language = set()
for language in students.values():
    foreign_language.update(language)
print("Усі мови, що вивчають в інституті:", foreign_language)

common_language = set()
for language in students.values():
    if len(common_language) == 0:
        common_language = language.copy()
    else:
        common_language = common_language.intersection(language)
print("Мова, яку вивчають усі студенти:", common_language)
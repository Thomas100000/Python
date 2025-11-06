my_dict={'apple': 10, 'banana': 2, 'orange': 30, 'pineapple': 4, 'grapes': 5}
asc_dict=dict(sorted(my_dict.items()))
desc_dict=dict(sorted(my_dict.items(), reverse=True))
print(asc_dict)
print(desc_dict)

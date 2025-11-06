fruit_dict={'apple':4, 'grapes':5,'orange':6,'banana':7,'pineapple':8}
veg_dict={'carrot':4,'tomato':5,'onion':6,'cauliflower':7,'potato':8}
merged_dict=fruit_dict.copy()
merged_dict.update(veg_dict)
print(merged_dict)
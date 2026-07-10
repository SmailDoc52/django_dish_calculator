from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
}

def calculator(request, dish_name):
    try:
        servings = int(request.GET.get('servings', 1))
    except ValueError:
        servings = 1
    
    context = None
    if dish_name in DATA:
        base_recipe = DATA.get(dish_name)
        final_recipe = {}
        for ingredient, amount in base_recipe.items():
            final_recipe[ingredient] = round(amount * servings, 2)
        context = {
            'recipe': final_recipe
        }
    return render(request, 'calculator/index.html', context)

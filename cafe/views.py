
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ItemForm
from .models import Item


# Display and Add Food Items

def add_item(request):

    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('add_item')

    else:
        form = ItemForm()

    category = request.GET.get('category')
    search_query = request.GET.get('q', '').strip()

    items = Item.objects.all()

    if category in ['Veg', 'Non-Veg']:
        items = items.filter(category=category)

    if search_query:
        items = items.filter(item_name__icontains=search_query)

    return render(request, 'add_item.html', {
        'form': form,
        'items': items,
        'selected_category': category,
        'search_query': search_query
    })



# Edit Food Item
def edit_item(request, item_id):

    item = get_object_or_404(Item, id=item_id)

    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)

        if form.is_valid():
            form.save()
            return redirect('add_item')

    else:
        form = ItemForm(instance=item)

    return render(request, 'edit_item.html', {
        'form': form,
        'item': item
    })


# Delete Food Item
def delete_item(request, item_id):

    item = get_object_or_404(Item, id=item_id)

    if request.method == 'POST':
        item.delete()

    return redirect('add_item')

""" imports the random module that will be used to get random output from a set of values"""
import random
from django.shortcuts import render, redirect
from django import forms
from django.http import HttpResponseNotFound
import markdown2
from . import util




class NewEntryForm(forms.Form):
    """
    a new class then will be used in creating new entries in new_page.html
    provides client-side validation
    """
    title = forms.CharField(label="Title")
    content = forms.CharField(widget=forms.Textarea, label="Content")




def index(request):
    """
    function called via route(path("", views.index, name="index"))
    displays index.html which is the landing page
    using the list from list_entries() function as parameter
    """
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def search(request):
    """
    function called via route (path("search/", views.search, name ="search"))
    gets the title or query string from the form in layout.html
    checks if the title has a match or is a substring of titles inside a list
    """
    #if the user uses the form
    if request.method == "POST":
        #extract value from the input field of form and lower it
        title = request.POST.get("q")
        title = title.lower()
        #create empty list as container of possible entries
        results_list = []
        #get the list of entries from helper function
        list_of_entries = util.list_entries()
        #loop through the entire list
        for en in list_of_entries:
            #check if the title is a substring of title of entry from lsit
            if title in en.lower():
                #add the title of the netry to the container of possible entries
                results_list.append(en)
        #if title only is a substring or equals to title of a single entry
        if len(results_list) == 1:
            #redirect to the PATH named entry and pass title from form.
            return redirect("entry", results_list[0])
        #if title is a substring of more than 1 title entry
        elif len(results_list) > 1:
            return render(request, "encyclopedia/results.html",{
                "title": title, "results_list": results_list
            })
        #if title is not a substring of any of the titles
        else:
            return HttpResponseNotFound()





def entry(request, title):
    """
    function called via route(path("wiki/<str:title>", views.entry, name="entry"))
    gets the content of a .md file using helper function .get_entry()
    converts raw content of .md file to HTML
    responsible for displaying content in entry.html template
    """
    content = util.get_entry(title)
    # if the title is not in entries.md
    if content is None:
        return HttpResponseNotFound()
    #convert md to HTML then render the page entry.html
    html_content = markdown2.markdown(content)
    return render(request, "encyclopedia/entry.html",
                          { "title": title,
                           "content": html_content})



def add(request):
    """
        function called via route(path("addtask/", views.add, name="add")).
        displays the new_page.html
        also processes the data from the form to be used in creating
        a new entry.
    """
    #check for method in new_page.html
    if request.method == "POST":
        #get data from form
        form = NewEntryForm(request.POST)
        if form.is_valid():
            #extract data from form object
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]
            title = title.capitalize()
            list_entries = util.list_entries()
            for e in list_entries:
                if title == e:
                    return HttpResponseNotFound("Entry already exists!")
            #use the helper function to create new .md file
            util.save_entry(title=title, content=content)
            #load the newly created .md file
            return redirect("entry", title=title)
        #if there is an error with the input
        else:
            return render(request, "encyclopedia/new_page.html",{
        "form":form
    })


    #if method == GET
    #load the blank new_page.html
    return render(request, "encyclopedia/new_page.html",{
        "form":NewEntryForm()
    })

def edit(request, title):
    """
    function called via route (path("edittask/<str:title>", views.edit, name="edit")).
    Displays the edit.html that is a template for editing an entry
    also responsible for saving the data from the form to the .md file
    """
    #if a form is being submitted or changes are being made
    if request.method == "POST":
        #get content from text area
        content = request.POST.get("content")
        #save the edited entry
        util.save_entry(title, content)
        #display the edited entry
        return redirect("entry", title=title)
    #if method == get
    #put content on text area as well as title
    existing_content = util.get_entry(title)
    if existing_content:
        #use replace to remove excess whitespace automatically added during reload
        existing_content = existing_content.replace("\r\n", "\n")
    return render(request, "encyclopedia/edit.html",{
        "title": title,
        "content":existing_content 
    })



def randomize(_request):
    """
        function called via route (path("random/", views.randomize, name="random"))
        gets the current list of available entries or .md files
        using random.choice get a random title from the list
        then redirect to entry route for display
    """
    choices = util.list_entries()
    title = random.choice(choices)
    return redirect("entry", title=title)

def favorite_book(title):
    """I am about to disclose the name of my favorite book."""

    print(f"My favorite book is called {title.title()}. ")
    prompt = input("What about yours? ")

    response = input(prompt)

    if response is title:
        print("OMG we are besties.")


favorite_book('Catcher in the Rye')        
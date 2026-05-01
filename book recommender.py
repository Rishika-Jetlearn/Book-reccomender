from tkinter import*
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

mode = None 

books=pd.read_csv(r"C:\Users\Manisha\Desktop\Jetlearn-python-rishika\ML-and-AI\Books.csv")
books.info()

print(books.isna().sum())
books["No_description"]=books["description"]=="No description available"
books.info()

print(books["No_description"].sum())


vectoriser=TfidfVectorizer(stop_words="english")
vector_matrix=vectoriser.fit_transform(books["description"])


similarity_score=linear_kernel(vector_matrix,vector_matrix)

mapping=pd.Series(books.index,index=books["title"])
print(mapping)

def best_book():
    
    
    title = show()

    if title is None:
        ans.config(text="Please select a book")
        return

    index=mapping[title]

    scores=list(enumerate(similarity_score[index].flatten()))

    sorted_books=sorted(scores,key=lambda x:x[1], reverse=True)

    top_ten=sorted_books[:10]
    top_ten_index=[i[0]for i in top_ten]
    
    final=books["title"].iloc[top_ten_index]
    
    ans.config(text="\n\n".join(final.tolist()))



def recommend_by_author():
    author_name = show_author()
    
    if author_name is None:
        ans.config(text="Please select an author")
        return


    filtered_books = books[books["author"] == author_name]

    if filtered_books.empty:
        ans.config(text="No books found for this author")
        return

    
    filtered_index = filtered_books.index
    scores = []
    for idx in filtered_index:
        scores.append((idx, similarity_score[idx].mean())) 

    sorted_books = sorted(scores, key=lambda x: x[1], reverse=True)

    top_ten = sorted_books[:10]
    top_ten_index = [i[0] for i in top_ten]
    
    final = books["title"].iloc[top_ten_index]
    
    ans.config(text="\n".join(final.tolist()))



def show():
    select=lb.curselection()
    if not select:
        return None
    return lb.get(select[0])

def show_author():
    select = author_lb.curselection()
    if not select:
        return None
    return author_lb.get(select[0])

def show_books_list():
    global mode

    mode = "book"
    author_lb.pack_forget()
    au_sb.pack_forget()

    lb.pack(side=LEFT)
    sb.pack(side=LEFT,fill=Y)
    
    go_button.pack()
    ans.config(text="Please select a book")

def show_authors_list():
    global mode
    mode = "author"
    
    lb.pack_forget()
    sb.pack_forget()

    author_lb.pack(side=LEFT)
    au_sb.pack(side=LEFT,fill=Y)
    
    go_button.pack()
    ans.config(text="Please select an author")

def go_action():
    if mode == "book":
        best_book()
    elif mode == "author":
        recommend_by_author()
    else:
        ans.config(text="Please choose an option first")


window = Tk()

#window.geometry("500x500")
window.title("book recommender")

lab = Label(window, text="Welcome to the \n Book Reccomender",font=("comicsans", 24, "bold"))
lab.pack()

book_button = Button(window, text="Recommend Based on Book", command=show_books_list)
book_button.pack()

author_button = Button(window, text="Recommend Based on Author", command=show_authors_list)
author_button.pack()

ans = Label(window, text="")
ans.pack(pady=20)

frame=Frame(window)
frame.pack()

sb = Scrollbar(frame, width=30)
au_sb=Scrollbar(frame, width=30)
lb = Listbox(frame, yscrollcommand=sb.set)
author_lb = Listbox(frame,yscrollcommand=au_sb.set)


sb.config(command=lb.yview)
au_sb.config(command=author_lb.yview)

for i, title in enumerate(books["title"]):
    lb.insert(i, title)

for i, author in enumerate(books["author"].unique()):
    author_lb.insert(i, author)

go_button = Button(window, text="Go", command=go_action)



window.mainloop() 

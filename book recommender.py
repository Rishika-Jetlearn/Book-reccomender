from tkinter import*
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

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
    lb.pack_forget() 
    author_lb.pack_forget()  
    lb.pack() 

def show_authors_list():
    lb.pack_forget()  
    author_lb.pack_forget() 
    author_lb.pack()  

window=Tk()
window.geometry("500x500")
window.title("book recommender")

sb=Scrollbar(window,width=30)

lb=Listbox(window,yscrollcommand=sb.set)
lb.pack()

author_lb = Listbox(window)
author_lb.pack()

ans = Label(window)
ans.pack()

sb.pack(side=LEFT,fill=Y)
sb.config(command=lb.yview)


lab=Label(window,text="Select your favourite book",font=("comicsans",24,"bold"))
lab.pack()

ans=Label(window)
ans.pack()


for i, title in enumerate(books["title"]):
    lb.insert(i, title)

for i, author in enumerate(books["author"].unique()):
    author_lb.insert(i, author)

book_button = Button(window, text="Recommend Based on Book", command=lambda: [show_books_list(), ans.config(text="Please select a book")])
book_button.pack()

author_button = Button(window, text="Recommend Based on Author", command=lambda: [show_authors_list(), ans.config(text="Please select an author")])
author_button.pack()


window.mainloop()

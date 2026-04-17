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

    scores=list(enumerate(similarity_score[index]))

    sorted_books=sorted(scores,key=lambda x:x[1], reverse=True)

    top_ten=sorted_books[:10]
    top_ten_index=[i[0]for i in top_ten]
    
    final=books["title"].iloc[top_ten_index]
    
    ans.config(text="\n\n".join(final.tolist()))


def show():
    select=lb.curselection()
    if not select:
        return None
    return lb.get(select[0])
window=Tk()
window.geometry("500x500")
window.title("book recommender")

sb=Scrollbar(window,width=30)

lb=Listbox(window,yscrollcommand=sb.set)
lb.pack()
sb.pack(side=LEFT,fill=Y)
sb.config(command=lb.yview)


lab=Label(window,text="Select your favourite book",font=("comicsans",24,"bold"))
lab.pack()

ans=Label(window)
ans.pack()


for i, title in enumerate(books["title"]):
    lb.insert(i, title)

b=Button(window,text="go",command=best_book)
b.pack()


window.mainloop()

# #error
# Traceback (most recent call last):
#   File "C:\Users\Manisha\AppData\Local\Programs\Python\Python313\Lib\tkinter\__init__.py", line 2068, in __call__
#     return self.func(*args)
#            ~~~~~~~~~^^^^^^^
#   File "c:\Users\Manisha\Desktop\Jetlearn-python-rishika\ML-and-AI\book recommender.py", line 36, in best_book
#     sorted_books=sorted(scores,key=lambda x:x[1], reverse=True)
# ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()

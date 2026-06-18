from flask import Flask,request
import mysql.connector
app = Flask(__name__)

db = mysql.connector.connect(
    host ="localhost",
    user = "root",
    password ="root",
    database ="library_db"
)
cursor = db.cursor()
print("Database connected successfully")

@app.route("/books",methods=["GET"])
def get_books():
    try:
        cursor.execute("select * from books")
        All_Books = cursor.fetchall()
        return {"Books":All_Books}
    except Exception as e:
        return {"Error":str(e)}

@app.route("/books", methods =["POST"])
def add_books():
    try:
        data = request.json
        query ="insert into books values(%s,%s,%s,%s,%s,%s)"
        values = (
            data["book_id"],
            data["book_name"],
            data["author"],
            data["category"],
            data["quantity"],
            data["available_quantity"]
        )

        cursor.execute(query,values)

        db.commit()
        return{"message": "Book details added successfully"}
    except Exception as e:
        return {"Error": str(e)}

@app.route("/books/<int:book_id>",methods =["PUT"])
def update_books(book_id):
    try:
        data =request.json
        query = "update books set book_name = %s where book_id =%s"
        cursor.execute(query,(data["book_name"],book_id))
        db.commit()

        return {"message":"Book name updated successfully"}
    except Exception as e:
        return {"Error" :str(e)}

@app.route("/books/<int:book_id>",methods =["DELETE"])
def delete_books(book_id):
    try:
        query = "delete from books where book_id= %s"
        cursor.execute(query,(book_id,))
        db.commit()

        return {"message": "Book deleted successfully"}
    except Exception as e:
        return {"Error": str(e)}


@app.route("/students",methods =["GET"])
def get_students():
    try:
        cursor.execute("select * from students")
        All_students = cursor.fetchall()
        return {"Students":All_students}
    except Exception as e:
        return {"error": str(e)}

@app.route("/students",methods =["POST"])
def add_students():
    try:
        data = request.json
        query = "insert into students values(%s,%s,%s)"
        values =(
            data["student_id"],
            data["student_name"],
            data["department"]
        )
        cursor.execute(query,values)
        db.commit()
        return{"message":"Student details added successfully"}
    except Exception as e:
        return {"Error": str(e)}

@app.route("/students/<int:student_id>",methods =["PUT"])
def update_students(student_id):
    try:
        data = request.json
        query ="update students set student_name=%s where student_id=%s"
        cursor.execute(query,(data["student_name"],student_id))
        db.commit()
        return {"message":"Student details updated successfully"}
    except Exception as e:
        return {"Error": str(e)}

@app.route("/students/<int:student_id>",methods =["DELETE"])
def delete_students(student_id):
    try:
        query ="delete from students where student_id=%s"
        cursor.execute(query,(student_id,))
        db.commit()
        return {"message":"Student details deleted successfully"}
    except Exception as e:
        return {"Error": str(e)}

@app.route("/issued_books",methods=["GET"])
def view_issued_books():
    try:
        cursor.execute("select * from issued_books")
        return {"All_issued_books": cursor.fetchall()}
    except Exception as e:
        return {"Error": str(e)}

@app.route("/issue_book",methods =["POST"])
def issue_book():
    try:
        data = request.json
        student_id = data["student_id"]
        book_id =data["book_id"]
        cursor.execute("select available_quantity from books where book_id=%s" ,(book_id,))
        book = cursor.fetchone()

        if not book:
            return {"message": "Book not found"}
        if book[0]<=0:
            return {"message": "Book is out of stock"}

        query ="""
        insert into issued_books
        (student_id,book_id,issue_date,status)
        values(%s,%s,curdate(),'issued')
        """
        cursor.execute(query,(student_id,book_id))

        cursor.execute(
            """
            update books
            set available_quantity = available_quantity -1
            where book_id = %s
            """,(book_id,))
        db.commit()
        return{"message":"Issued book added successfully"}
    except Exception as e:
        return {"Error": str(e)}

@app.route("/return_book/<int:issue_id>",methods=["POST"])
def return_book(issue_id):
    try:
        cursor.execute("select book_id from issued_books where issue_id =%s",(issue_id,))
        book = cursor.fetchone()

        if not book:
            return {"message": "issue record not found"}
        book_id = book[0]
        cursor.execute("update issued_books set status ='returned' where issue_id=%s",(issue_id,))
        cursor.execute("update books set available_quantity = available_quantity +1 where book_id=%s",(book_id,))
        db.commit()

        return {"message":"Book returned successfully"}
    except Exception as e:
            return {"Error": str(e)}

@app.route("/search_book/<book_name>",methods=["GET"])
def search_book(book_name):
    try:
        cursor.execute("select * from books where book_name=%s",(book_name,))
        records = cursor.fetchall()
        return {"books": records}
    except Exception as e:
        return {"Error": str(e)}

if __name__ =="__main__":
    app.run(debug=True)
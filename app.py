from flask import Flask,request,redirect,url_for,render_template,session,flash,send_file
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from io import BytesIO
from flask_session import Session
from otp import genotp
from cmail import send_mail
from stoken import endata,dndata
from mysql.connector import(connection)
import bcrypt
mydb=connection.MySQLConnection(user='root',host='localhost',password='uddanti',db='quiz_db')
app = Flask(__name__)
app.secret_key='vyshu@123'
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/adminregistration',methods=['GET','POST'])
def adminregistration():
    if request.method == 'POST':
        username=request.form['username'].strip()
        useremail=request.form['email'].strip()
        userpassword=request.form['password'].strip()
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select count(*) from admindata where admin_email=%s',[useremail])
            count_email=cursor.fetchone() #data pass in form of tuple (0),(1,)
        except Exception as e:
            print(e)
            flash('could not connect to server')
            return redirect(url_for('adminregistration'))
        else:
            if count_email[0]==0:
                otp=genotp()
                userdata={'username':username,'useremail':useremail,'userpassword':userpassword,'userotp':otp}
                subject='Verifying Mail for Online Quiz App'
                body=f'Use the given otp for Email registration {otp}'
                send_mail(to=useremail,subject=subject,body=body)
                flash('OTP has been sent given mail')
                return redirect(url_for('otpverify',data=endata(userdata)))
            elif count_email[0]==1:
                flash('email already existed pls give new email')
                return redirect(url_for('adminregistration'))
    return render_template('adminregistration.html')

@app.route('/otpverify/<data>',methods=['GET','POST'])
def otpverify(data):
    try:
        de_userdata = dndata(data) 
    except Exception as e:
        print(e)
        flash('Could not verify otp')
        return redirect(url_for('otpverify',data=data))
    else:
        if request.method == 'POST':
            user_otp=request.form['otp']
            if de_userdata['userotp'] == user_otp:
                byte_password=de_userdata['userpassword'].encode('utf-8')
                salt = bcrypt.gensalt()
                hash_password = bcrypt.hashpw(byte_password,salt)
                print(hash_password)
                try:
                    cursor = mydb.cursor(buffered=True)
                    cursor.execute('insert into admindata(adminid,admin_username,admin_email,admin_password) values(uuid_to_bin(uuid()),%s,%s,%s)',[de_userdata['username'],de_userdata['useremail'],hash_password])
                    mydb.commit()
                    cursor.close()
                except Exception as e:
                    print(e)
                    flash('Could not connect to server')
                    return redirect(url_for('otpverify'))
                else:
                    flash('User registration successfully')
                    return redirect(url_for('adminlogin'))
            else:
                flash('Incorrect password')
                return redirect(url_for('otpverify',data=data))
    return render_template('adminotp.html')

@app.route('/adminlogin',methods=['GET','POST'])
def adminlogin():
    if request.method == 'POST':
        login_email = request.form['email']
        login_password = request.form['password'].encode('utf-8')
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select count(*) from admindata where admin_email=%s',[login_email])
            count_email=cursor.fetchone() #data pass in form of tuple (0),(1,)
        except Exception as e:
            print(e)
            flash('could not connect to server')
            return redirect(url_for('adminlogin'))
        else:
            if count_email[0] == 1:
                cursor.execute('select admin_password from admindata where admin_email=%s',[login_email])
                stored_password = cursor.fetchone()[0]
                if bcrypt.checkpw(login_password,stored_password):
                    session['admin'] = login_email
                    return redirect(url_for('admindashboard'))
                else:
                    flash('Wrong password,Please check')
                    return redirect(url_for('adminlogin'))
    return render_template('adminlogin.html') 

@app.route('/admindashboard')
def admindashboard():
    if session.get('admin'):
        try:
            cursor=mydb.cursor(dictionary=True)
            cursor.execute('select count(*) as total_users from userdata')
            total_users=cursor.fetchone()['total_users']
            cursor.execute('select count(*) as total_questions from questions')
            total_questions=cursor.fetchone()['total_questions']
            cursor.execute('select count(*) as total_quizzes from quiz_results')
            total_quizzes=cursor.fetchone()['total_quizzes']
            cursor.execute('select u.username,qr.score,qr.total_question,qr.attempted_at from quiz_results qr join userdata u on qr.user_id=u.userid order by qr.attempted_at desc limit 5')
            recent_activity=cursor.fetchall()
            cursor.close()
        except Exception as e:
                app.logger.exception(f'Db error loading admindashboard {e}')
                flash('Could not load dashboard data')
                return redirect(url_for('adminlogin'))
        else:
            return render_template('admindashboard.html',total_questions=total_questions,total_users=total_users,total_quizzes=total_quizzes,recent_activity=recent_activity)


    else:
        flash('Please login first')
        return redirect(url_for('adminlogin'))

@app.route('/addquestion',methods=['GET','POST'])
def addquestion():
    if session.get('admin'):
        if request.method=='POST':
            question=request.form['question'].strip()
            option1=request.form['option1'].strip()
            option2=request.form['option2'].strip()
            option3=request.form['option3'].strip()
            option4=request.form['option4'].strip()
            correct_option=request.form['correct_option'].strip()
            category = request.form['category']
            try:
                cursor=mydb.cursor(buffered=True)
                cursor.execute('select bin_to_uuid(adminid) from admindata where admin_email=%s',[session.get('admin')])
                admin_id=cursor.fetchone()[0]
                cursor.execute('insert into questions(question,opt1,opt2,opt3,opt4,correct_opt,category,created_by) values(%s,%s,%s,%s,%s,%s,%s,uuid_to_bin(%s))',[question,option1,option2,option3,option4,correct_option,category,admin_id])
                mydb.commit()
                cursor.close()
            except Exception as e:
                app.logger.exception(f'Db error failed to store data{e}')
                flash('Could add question')
                return redirect(url_for('addquestion'))
            else:
                flash('Question added successfully')
                return redirect(url_for('addquestion'))
        return render_template('addquestion.html')
    else:
        flash('Please login first')
        return redirect(url_for('adminlogin'))

@app.route('/selectcategory',methods=['GET','POST'])
def selectcategory():
    if session.get('user'):
        if request.method == 'POST':
            category = request.form['category']
            session['category'] = category
            return redirect(url_for('startquiz'))
        return render_template('selectcategory.html')
    else:
        flash('Please login first')
        return redirect(url_for('userlogin'))

@app.route('/managequestions')
def managequestions():
    if session.get('admin'):
        try:
            cursor=mydb.cursor(dictionary=True)
            cursor.execute('select question_id,question,correct_opt,category,created_at from questions order by created_at asc')
            questions=cursor.fetchall()
            cursor.close()
        except Exception as e:
            app.logger.exception(f'DB error failed to fetch questions')
            flash('Could fetch questions')
            return redirect(url_for('managequestions'))
        else:
            return render_template('managequestions.html',questions=questions)
    else:
        flash('Please login first')
        return redirect(url_for('adminlogin'))
    
@app.route('/adminviewresultcategory')
def adminviewresultcategory():
    if session.get('admin'):
        try:
            cursor = mydb.cursor(dictionary=True)
            cursor.execute("""SELECT u.username,q.category,COUNT(q.question_id) AS total_question, SUM(CASE WHEN q.correct_opt = ur.selected_option THEN 1 ELSE 0 END) AS score,
                    qr.attempted_at FROM quiz_results qr JOIN userdata u ON qr.user_id = u.userid JOIN user_responses ur ON qr.result_id = ur.result_id JOIN questions q ON ur.question_id = q.question_id
                    GROUP BY qr.result_id, q.category ORDER BY qr.attempted_at DESC""")
            results = cursor.fetchall()
            cursor.close()
        except Exception as e:
            app.logger.exception("Category wise result fetch failed")
            flash("Could not load results")
            return redirect(url_for('admindashboard'))
        return render_template('adminviewresultcategory.html',results=results)
    else:
        flash("Please login first")
        return redirect(url_for('adminlogin'))

@app.route('/editquestions/<int:qid>',methods=['GET','POST'])
def editquestions(qid):
    if session.get('admin'):
        try:
            cursor=mydb.cursor(dictionary=True)
            cursor.execute('select * from questions where question_id=%s',(qid,))
            question=cursor.fetchone()
        except Exception as e:
            print(e)
            flash('could not connect to DB')
            return redirect(url_for('managequestions'))
        else:
            if request.method=='POST':
                question=request.form['question'].strip()
                option1=request.form['option1'].strip()
                option2=request.form['option2'].strip()
                option3=request.form['option3'].strip()
                option4=request.form['option4'].strip()
                correct_option=request.form['correct_option'].strip()
                try:
                    cursor.execute('update questions set question=%s,opt1=%s,opt2=%s,opt3=%s,opt4=%s,correct_opt=%s where question_id=%s',[question,option1,option2,option3,option4,correct_option,qid])
                    mydb.commit()
                    cursor.close()
                except Exception as e:
                    app.logger.exception(f'DB error failed update question {e}')
                    flash('Could not update edit question')
                    return redirect(url_for('editquestions',qid=qid))
                else:
                    flash('Question updated successfully')
                    return redirect(url_for('managequestions'))
        return render_template('editquestions.html',question=question)
    else:
        flash('Please login first')
        return redirect(url_for('adminlogin'))
    
@app.route('/deletequestion/<int:qid>')
def deletequestion(qid):
    if session.get('admin'):
        try:
            cursor=mydb.cursor(dictionary=True)
            cursor.execute('delete from questions where question_id=%s',(qid,))
            mydb.commit()
            cursor.close()
        except Exception as e:
            app.logger.exception(f'DB error failed to delete the question')
            flash('Could not delete the question')
            return redirect(url_for('managequestions'))
        else:
            flash('Question deleted successfully')
            return redirect(url_for('managequestions')) 
    else:
        flash('Please login first')
        return redirect(url_for('adminlogin'))
    
@app.route('/adminlogout')
def adminlogout():
    if session.get('admin'):
        session.pop('admin')
        return redirect(url_for('welcome'))   
    else:
        flash('Please login first')
        return redirect(url_for('adminlogin'))
    
@app.route('/userregistration',methods=['GET','POST'])
def userregistration():
    if request.method == 'POST':
        username=request.form['name'].strip()
        useremail=request.form['email'].strip()
        userpassword=request.form['password'].strip()
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select count(*) from userdata where user_email=%s',[useremail])
            count_email=cursor.fetchone() #data pass in form of tuple (0),(1,)
        except Exception as e:
            print(e)
            flash('could not connect to server')
            return redirect(url_for('userregistration'))
        else:
            if count_email[0]==0:
                otp=genotp()
                userdata={'username':username,'useremail':useremail,'userpassword':userpassword,'userotp':otp}
                subject='Verifying Mail for Online Quiz App'
                body=f'Use the given otp for Email registration {otp}'
                send_mail(to=useremail,subject=subject,body=body)
                flash('OTP has been sent given mail')
                return redirect(url_for('userotpverify',data=endata(userdata)))
            elif count_email[0]==1:
                flash('email already existed pls give new email')
                return redirect(url_for('userregistration'))
    return render_template('userregistration.html')

@app.route('/userotpverify/<data>',methods=['GET','POST'])
def userotpverify(data):
    try:
        de_userdata = dndata(data) 
    except Exception as e:
        print(e)
        flash('Could not verify otp')
        return redirect(url_for('userotpverify',data=data))
    else:
        if request.method == 'POST':
            user_otp=request.form['otp']
            if de_userdata['userotp'] == user_otp:
                byte_password=de_userdata['userpassword'].encode('utf-8')
                salt = bcrypt.gensalt()
                hash_password = bcrypt.hashpw(byte_password,salt)
                print(hash_password)
                try:
                    cursor = mydb.cursor(buffered=True)
                    cursor.execute('insert into userdata(userid,username,user_email,user_password) values(uuid_to_bin(uuid()),%s,%s,%s)',[de_userdata['username'],de_userdata['useremail'],hash_password])
                    mydb.commit()
                    cursor.close()
                except Exception as e:
                    print(e)
                    flash('Could not connect to server')
                    return redirect(url_for('userotpverify'))
                else:
                    flash('User registration successfully')
                    return redirect(url_for('userlogin'))
            else:
                flash('Incorrect password')
                return redirect(url_for('userotpverify',data=data))
    return render_template('userotpverify.html')

@app.route('/userlogin',methods=['GET','POST'])
def userlogin():
    if request.method == 'POST':
        login_email = request.form['email'].strip()
        login_password = request.form['password'].encode('utf-8')
        try:
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select userid,user_password from userdata where user_email=%s',[login_email])
            user=cursor.fetchone() #data pass in form of tuple (0),(1,)
        except Exception as e:
            print(e)
            flash('could not connect to server')
            return redirect(url_for('userlogin'))
        else:
            if user:
                userid=user[0]
                stored_password=user[1]
                if bcrypt.checkpw(login_password,stored_password):
                    session['user'] = login_email 
                    session['userid']=userid
                    flash('Login successful')
                    return redirect(url_for('userdashboard'))
                else:
                    flash('Wrong password,Please check')
                    return redirect(url_for('userlogin'))
    return render_template('userlogin.html') 

@app.route('/userdashboard')
def userdashboard():
    if session.get('user'):
        try:
            cursor=mydb.cursor()
            cursor.execute('select count(*) from quiz_results where user_id=%s',[session.get('userid'),])
            total_quizzes=cursor.fetchone()[0]
            cursor.execute('select max(score) from quiz_results where user_id=%s',[session.get('userid'),])
            highest_score=cursor.fetchone()[0]
            cursor.execute('select avg(score) from quiz_results where user_id=%s',[session.get('userid'),])
            average_score=cursor.fetchone()[0]
            cursor.close()
            highest_score=highest_score if highest_score else 0
            average_score=round(average_score,2) if average_score else 0
        except Exception as e:
            app.logger.exception('DB error loading dashboard stats')
            flash('Could not load dashboard stats')
            return redirect(url_for('userdashboard'))
        else:
            return render_template('userdashboard.html',total_quizzes=total_quizzes,highest_score=highest_score,average_score=average_score)
    else:
        flash('Please login first')
        return redirect(url_for('userlogin'))

@app.route('/startquiz')
def startquiz():
    if session.get('user'):
        category = session.get('category')
        if not category:
            return redirect(url_for('selectcategory'))
        try:
            cursor=mydb.cursor(dictionary=True)
            cursor.execute('select question_id,question,opt1,opt2,opt3,opt4 from questions where category=%s order by question_id',[category])
            questions=cursor.fetchall()
            cursor.close()
            QUIZ_TIME = 1 * 60   # 1 minute in seconds
            if not questions:
                flash('No questions available for this category')
                return redirect(url_for('selectcategory'))
        except Exception as e:
            app.logger.exception(f'DB error failed to fetch questions')
            flash('Could not fetch questions')
            return redirect(url_for('userdashboard'))
        else:
            return render_template('startquiz.html',questions=questions,quiz_time=QUIZ_TIME)
    else:
        flash('Please login first')
        return redirect(url_for('userlogin'))
    
@app.route('/submitquiz', methods=['POST'])
def submitquiz():
    if not session.get('user'):
        flash('Please login first')
        return redirect(url_for('userlogin'))
    category = session.get('category')
    if not category:
        flash('Category missing')
        return redirect(url_for('selectcategory'))
    try:
        cursor = mydb.cursor(dictionary=True)
        cursor.execute('SELECT question_id, correct_opt FROM questions WHERE category=%s',[category])
        questions = cursor.fetchall()
        score = 0
        total = len(questions)
        for q in questions:
            qid = q['question_id']
            correct_opt = str(q['correct_opt'])
            user_answer = request.form.get(f'answer_{qid}')
            if user_answer == correct_opt:
                score += 1
        cursor.execute('''INSERT INTO quiz_results (user_id, score, total_question, category)VALUES (%s, %s, %s, %s)''',[session['userid'], score, total, category])
        mydb.commit()
        cursor.close()
        session['score'] = score
        session['total'] = total
        return redirect(url_for('quizresult'))
    except Exception as e:
        app.logger.exception('Quiz submission failed')
        flash('Quiz submission failed')
        return redirect(url_for('startquiz'))

@app.route('/quizresult')
def quizresult():
    if session.get('user'):
        score=session.get('score',0)
        total=session.get('total',0)
        return render_template('quizresult.html',score=session.get('score',0),total=session.get('total',0))
    else:
        flash('Please login first')
        return redirect(url_for('userlogin'))

@app.route('/userviewresultcategory')
def userviewresultcategory():
    if session.get('user'):
        try:
            cursor = mydb.cursor(dictionary=True)
            cursor.execute("""SELECT category,COUNT(*) AS attempts,MAX(score) AS best_score,AVG(score) AS avg_score FROM quiz_results WHERE user_id = %s GROUP BY category
                ORDER BY category""", [session.get('userid')])
            results = cursor.fetchall()
            cursor.close()
        except Exception as e:
            app.logger.exception("User category result fetch failed")
            flash("Could not load results")
            return redirect(url_for('userdashboard'))
        else:
            return render_template('userviewresultcategory.html',results=results)
    else:
        flash("Please login first")
        return redirect(url_for('userlogin'))

@app.route('/userprofile')
def userprofile():
    if session.get('user'):
        try:
            cursor=mydb.cursor(dictionary=True)
            cursor.execute('select username,user_email from userdata where userid=%s',[session.get('userid'),])
            user=cursor.fetchone()
            cursor.close()
        except Exception as e:
            app.logger.exception('DB error fetching profile')
            flash('Could not load profile')
            return redirect(url_for('userdashboard'))
        else:
            return render_template('userprofile.html',user=user)
    else:
        flash('Please login first')
        return redirect(url_for('userlogin'))
        
@app.route('/userlogout')
def userlogout():
    if session.get('user'):
        session.pop('user')
        return redirect(url_for('welcome'))   
    else:
        flash('Please login first')
        return redirect(url_for('userlogin'))

@app.route('/adminviewresult')
def adminviewresult():
    if session.get('admin'):
        try:
            cursor = mydb.cursor(dictionary=True)
            cursor.execute('select u.username,u.user_email,qr.score,qr.total_question,qr.attempted_at from quiz_results qr join userdata u on qr.user_id=u.userid order by qr.attempted_at desc')
            results=cursor.fetchall()
            cursor.close()
        except Exception as e:
            app.logger.exception('DB error fetching quiz results')
            flash('Could not fetch quiz results')
            return redirect(url_for('admindashboard'))
        else:
            return render_template('adminviewresult.html', results=results)
    else:
        flash('Please login first')
        return redirect(url_for('adminrlogin'))
    
@app.route('/userforgotpassword',methods=['GET','POST'])
def userforgotpassword():
    if request.method=='POST':
        email_id = request.form['email'].strip()
        try:
            cursor = mydb.cursor(buffered=True)
            cursor.execute('select count(*) from userdata where user_email=%s',[email_id])
            count_email = cursor.fetchone()
            cursor.close()
            if not count_email:
                flash('Email not registered')
                return redirect(url_for('userforgotpassword'))
        except Exception as e:
            print(e)
            flash('Could not take user details')
            return redirect(url_for('userlogin'))
        else:
            if count_email[0] == 1:
                subject='Reset link for forgot password'
                body = f"Click the link to update the user password {url_for('usernewpassword',data=endata(email_id),_external=True)}"
                send_mail(to=email_id,subject=subject,body=body)
                flash('Resetlink has been sent to given mail')
                return redirect(url_for('userforgotpassword'))
            elif count_email[0] == 0:
                flash('Check your email_id')
    return render_template('userforgotpassword.html')

@app.route('/usernewpassword/<data>',methods=['GET','POST'])
def usernewpassword(data):
    try:
        email_data=dndata(data)
    except Exception as e:
        print(e)
        flash('Could not fetch user data')
        return redirect(url_for('usernewpassword',data=data))
    else:
        if request.method == 'POST':
            new_password = request.form['new_password']
            confirm_password = request.form['confirm_password']

            if new_password != confirm_password:
                flash('Passwords do not match')
                return redirect(url_for('usernewpassword', data=data))
            try:
                hashed_password = bcrypt.hashpw(new_password.encode('utf-8'),bcrypt.gensalt())
                cursor = mydb.cursor(buffered=True)
                cursor.execute('UPDATE userdata SET user_password=%s WHERE user_email=%s',(hashed_password,email_data))
                mydb.commit()
                cursor.close()
                flash('Password updated successfully. Please login.')
                return redirect(url_for('userlogin'))
            except Exception as e:
                app.logger.exception('Password update failed')
                flash('Could not update password')
    return render_template('usernewpassword.html',data=data)

@app.route('/adminforgotpassword',methods=['GET','POST'])
def adminforgotpassword():
    if request.method=='POST':
        email_id = request.form['email'].strip()
        try:
            cursor = mydb.cursor(buffered=True)
            cursor.execute('select count(*) from admindata where admin_email=%s',[email_id])
            count_email = cursor.fetchone()
            cursor.close()
            if not count_email:
                flash('Email not registered')
                return redirect(url_for('adminforgotpassword'))
        except Exception as e:
            print(e)
            flash('Could not take user details')
            return redirect(url_for('adminlogin'))
        else:
            if count_email[0] == 1:
                subject='Reset link for forgot password'
                body = f"Click the link to update the admin password {url_for('adminnewpassword',data=endata(email_id),_external=True)}"
                send_mail(to=email_id,subject=subject,body=body)
                flash('Resetlink has been sent to given mail')
                return redirect(url_for('adminforgotpassword'))
            elif count_email[0] == 0:
                flash('Check your email_id')
    return render_template('adminforgotpassword.html')

@app.route('/adminnewpassword/<data>',methods=['GET','POST'])
def adminnewpassword(data):
    try:
        email_data=dndata(data)
    except Exception as e:
        print(e)
        flash('Could not fetch admin data')
        return redirect(url_for('adminnewpassword',data=data))
    else:
        if request.method == 'POST':
            new_password = request.form['new_password']
            confirm_password = request.form['confirm_password']

            if new_password != confirm_password:
                flash('Passwords do not match')
                return redirect(url_for('adminnewpassword', data=data))
            try:
                hashed_password = bcrypt.hashpw(new_password.encode('utf-8'),bcrypt.gensalt())
                cursor = mydb.cursor(buffered=True)
                cursor.execute('UPDATE admindata SET admin_password=%s WHERE admin_email=%s',(hashed_password,email_data))
                mydb.commit()
                cursor.close()
                flash('Password updated successfully. Please login.')
                return redirect(url_for('adminlogin'))
            except Exception as e:
                app.logger.exception('Password update failed')
                flash('Could not update password')
    return render_template('adminnewpassword.html',data=data)
    
@app.route('/certificate')
def certificate():
    if not session.get('user'):
        flash('Please login first')
        return redirect(url_for('userlogin'))
    try:
        cursor = mydb.cursor(dictionary=True)
        cursor.execute('''SELECT COUNT(DISTINCT category) AS completed FROM quiz_results WHERE user_id = %s''',[session.get('userid')])
        completed = cursor.fetchone()['completed']
        cursor.execute('SELECT username FROM userdata WHERE userid=%s',[session.get('userid')])
        user = cursor.fetchone()
        cursor.close()
        if completed < 4:
            flash('Complete all categories to unlock certificate')
            return redirect(url_for('userdashboard'))
        return render_template('certificate.html',username=user['username'])
    except Exception as e:
        app.logger.exception('Certificate error')
        flash('Could not load certificate')
        return redirect(url_for('userdashboard'))

@app.route('/download-certificate')
def download_certificate():
    if not session.get('user'):
        return redirect(url_for('userlogin'))

    try:
        cursor = mydb.cursor(dictionary=True)

        # Check completion
        cursor.execute(
            "SELECT COUNT(DISTINCT category) AS completed FROM quiz_results WHERE user_id=%s",
            [session.get('userid')]
        )
        completed = cursor.fetchone()['completed']

        if completed < 4:
            flash('Complete all categories to unlock certificate')
            return redirect(url_for('userdashboard'))

        # Get username
        cursor.execute(
            "SELECT username FROM userdata WHERE userid=%s",
            [session.get('userid')]
        )
        username = cursor.fetchone()['username']
        cursor.close()

        # PDF setup
        buffer = BytesIO()
        width, height = landscape(A4)
        pdf = canvas.Canvas(buffer, pagesize=(width, height))

        # ================= BORDER =================
        pdf.setLineWidth(5)
        pdf.rect(20, 20, width - 40, height - 40)

        # ================= LOGO =================
        logo_path = "static/images/quizmaster_logo.png"
        logo = ImageReader(logo_path)

        logo_width = 120
        logo_height = 120

        pdf.drawImage(
            logo,
            (width - logo_width) / 2,
            height - 160,
            width=logo_width,
            height=logo_height,
            mask='auto'
        )

        # ================= TITLE =================
        pdf.setFont("Helvetica-Bold", 32)
        pdf.drawCentredString(
            width / 2,
            height - 220,
            "Certificate of Completion"
        )

        # ================= SUBTITLE =================
        pdf.setFont("Helvetica", 18)
        pdf.drawCentredString(
            width / 2,
            height - 270,
            "This certificate is proudly presented to"
        )

        # ================= NAME =================
        pdf.setFont("Helvetica-Bold", 30)
        pdf.drawCentredString(
            width / 2,
            height - 330,
            username
        )

        # ================= DESCRIPTION =================
        pdf.setFont("Helvetica", 18)
        pdf.drawCentredString(
            width / 2,
            height - 390,
            "for successfully completing all quiz categories"
        )

        # ================= CATEGORIES =================
        pdf.setFont("Helvetica-Bold", 20)
        pdf.drawCentredString(
            width / 2,
            height - 450,
            "HTML • CSS • SQL • Python"
        )

        # ================= FOOTER =================
        pdf.setFont("Helvetica-Oblique", 14)
        pdf.drawCentredString(
            width / 2,
            120,
            "QuizMaster Online Quiz Platform"
        )

        pdf.setFont("Helvetica", 12)
        pdf.drawCentredString(
            width / 2,
            90,
            "Congratulations 🎉"
        )

        pdf.showPage()
        pdf.save()
        buffer.seek(0)

        return send_file(
            buffer,
            as_attachment=True,
            download_name="QuizMaster_Certificate.pdf",
            mimetype="application/pdf"
        )

    except Exception as e:
        app.logger.exception("Certificate generation failed")
        flash("Could not generate certificate")
        return redirect(url_for('userdashboard'))




if __name__=='__main__':
    app.run(use_reloader=True,debug=True)
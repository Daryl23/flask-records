from flask import Flask, render_template, redirect, url_for, flash, request
from flask_wtf import FlaskForm #Form base class with CSRF - Cross-Site Request Forgery 
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length

app = Flask(__name__)

# SECRET_KEY: Required for CSRF protection and session encryption
app.config['SECRET_KEY'] = 'dev-secret-change-in-production'

RECORDS = []

class RecordForm(FlaskForm):
    # StringField: single-line text input
    # validators: list of rules that must pass before form accepts data
    title = StringField('Title', 
                        validators=[DataRequired(message='Title is required'),
                                    Length(min=1, max=140, 
                                           message='Title must be 1-140 characters')])
    
    # TextAreaField: multi-line text input
    content = TextAreaField('Content', 
                            validators=[Length(max=2000, message='Content cannpt exceed 2000 characters')])
    
    # Submit
    submit = SubmitField('Save Record')

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/records")
def list_records():
    return render_template("records_list.html")

@app.route("/records/new", methods=['GET', 'POST'])
def create_record():
    """
        GET: Display empty form
        POST: Process form submission 
    """
    
    form = RecordForm()
    
    #validate_on_submit(): checks if POST request and validators pass
    if form.validate_on_submit():
        new_record = {
            'id': len(RECORDS) + 1,
            'title': form.title.data,
            'content': form.content.data
        }
        
        RECORDS.append(new_record)
        
        flash('Record created successfully')
        
        return redirect(url_for('list_records'))
    
    return render_template('form.html', form=form, action='Create')


if __name__ == "__main__":
    app.run(debug=True)
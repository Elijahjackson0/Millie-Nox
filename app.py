from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///guestlist.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)



class Visitor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    visit_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    page_visited = db.Column(db.String(50))
    
    def __repr__(self):
        return f'<Visitor {self.id} - {self.page_visited} at {self.visit_date}>'



with app.app_context():
    db.create_all()


@app.route('/')
def home():
   
    new_visitor = Visitor(page_visited='home')
    db.session.add(new_visitor)
    db.session.commit()
    
    MPtext1 = "These are our dogs Millie and Nox."
    MPtext2 = 'Nox is a german shephard/husky mix that we rescued 5 years ago when she was 2.'
    MPtext3 = 'Millie is a Tibetan Mastiff/St bernard mix that we adopted 2 years ago when she was 13 weeks old.'
    MPtext4 = 'please go to their pages to see photos and learn more about them.'
    return render_template('index.html', MP1=MPtext1, MP2=MPtext2, MP3=MPtext3, MP4=MPtext4)


@app.route('/millie')
def millie():
    
    new_visitor = Visitor(page_visited='millie')
    db.session.add(new_visitor)
    db.session.commit()
    
    MItext1 = "This is our dog Millie."
    MItext2 = 'Last time she was weighed she was 110 pounds but has gotten stockier since then!!'
    MItext3 = 'This is on the larger side for her breed especially the females.'
    MItext4 = 'Millie enjoys many hobbies such as napping, trying to eat our socks and counter surfing.'
    MItext5 = 'As much as she is a terror to our life she is equally as much a love bug. keeping us warm at night and shacking violently with excitment everytime she sees us.'
    return render_template('millie.html', MI1=MItext1, MI2=MItext2, MI3=MItext3, MI4=MItext4, MI5=MItext5)
    

@app.route("/nox")
def nox():
    # Track visitor
    new_visitor = Visitor(page_visited='nox')
    db.session.add(new_visitor)
    db.session.commit()
    
    NPtext1 = "This is our dog nox."
    NPtext2 = 'Nox is a rogue at heart and the best escape artist'
    NPtext3 = 'She is lightning fast-id argue she could keep up with the flash.'
    NPtext4 = 'Nox could power a small city with her energy. after running her for hours, she is always ready for the next walk.'
    NPtext5 = 'She is the best snuggle bug, but only with humans not other dogs.'
    return render_template('nox.html', NP1=NPtext1, NP2=NPtext2, NP3=NPtext3, NP4=NPtext4, NP5=NPtext5)


@app.route('/stats')
def stats():
   
    total_visitors = Visitor.query.count()
    
    
    home_visitors = Visitor.query.filter_by(page_visited='home').count()
    millie_visitors = Visitor.query.filter_by(page_visited='millie').count()
    nox_visitors = Visitor.query.filter_by(page_visited='nox').count()
    
   
    all_visitors = Visitor.query.order_by(Visitor.visit_date.desc()).all()
    
    return render_template('stats.html', 
                         total=total_visitors,
                         home_count=home_visitors,
                         millie_count=millie_visitors,
                         nox_count=nox_visitors,
                         visitors=all_visitors)


if __name__ == '__main__':
    app.run(debug=True)
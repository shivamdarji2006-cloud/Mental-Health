from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship with assessments
    assessments = db.relationship('Assessment', backref='user', lazy=True)
    
    def __repr__(self):
        return f'<User {self.username}>'

class Assessment(db.Model):
    __tablename__ = 'assessments'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # PHQ-9 Depression Screening responses (9 questions, 0-3 each)
    q1_interest = db.Column(db.Integer, default=0)  # Little interest or pleasure
    q2_feeling = db.Column(db.Integer, default=0)  # Feeling down, depressed, or hopeless
    q3_sleep = db.Column(db.Integer, default=0)   # Trouble sleeping
    q4_tired = db.Column(db.Integer, default=0)   # Feeling tired
    q5_appetite = db.Column(db.Integer, default=0) # Poor appetite or overeating
    q6_self = db.Column(db.Integer, default=0)    # Feeling bad about yourself
    q7_concentrate = db.Column(db.Integer, default=0) # Trouble concentrating
    q8_movement = db.Column(db.Integer, default=0) # Moving/speaking slowly or restlessness
    q9_suicide = db.Column(db.Integer, default=0) # Thoughts of self-harm
    
    # Additional 19 questions for comprehensive mental health assessment
    # GAD-7 Questions (10-16)
    q10_anxiety = db.Column(db.Integer, default=0)  # Feeling nervous, anxious, or on edge
    q11_worry = db.Column(db.Integer, default=0)    # Not being able to stop worrying
    q12_worry_excess = db.Column(db.Integer, default=0)  # Worrying too much about different things
    q13_relax = db.Column(db.Integer, default=0)    # Trouble relaxing
    q14_restless = db.Column(db.Integer, default=0) # Becoming easily annoyed or irritable
    q15_afraid = db.Column(db.Integer, default=0)  # Feeling afraid as if something awful might happen
    q16_health_anxiety = db.Column(db.Integer, default=0)  # Excessive worry about health
    
    # Stress and Mood Questions (17-22)
    q17_stressed = db.Column(db.Integer, default=0)    # Feeling overwhelmed by stress
    q18_emotional = db.Column(db.Integer, default=0)   # Difficulty controlling emotions
    q17_mood = db.Column(db.Integer, default=0)       # Frequent mood swings
    q18_energy = db.Column(db.Integer, default=0)    # Low energy or fatigue
    q19_social = db.Column(db.Integer, default=0)      # Social withdrawal
    q20_hopeless = db.Column(db.Integer, default=0)    # Feeling hopeless about the future
    q21_irritable = db.Column(db.Integer, default=0)   # Feeling irritable or angry
    q22_concentration = db.Column(db.Integer, default=0) # Difficulty making decisions
    
    # Sleep and Physical Symptoms (23-28)
    q23_sleep_quality = db.Column(db.Integer, default=0)  # Poor sleep quality
    q24_appetite_change = db.Column(db.Integer, default=0) # Changes in appetite
    q25_physical = db.Column(db.Integer, default=0)   # Unexplained physical symptoms
    q26_interest = db.Column(db.Integer, default=0)   # Loss of interest in activities
    q27_guilt = db.Column(db.Integer, default=0)      # Feeling excessive guilt
    q28_selfesteem = db.Column(db.Integer, default=0) # Low self-esteem
    
    # Additional Physical Questions (29-30)
    q29_racing_heart = db.Column(db.Integer, default=0)  # Racing heart or palpitations
    q30_breathing = db.Column(db.Integer, default=0)     # Difficulty breathing or shortness of breath
    
    total_score = db.Column(db.Integer, default=0)
    severity = db.Column(db.String(50), default='None')
    recommendations = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def calculate_severity(self):
        """Calculate total score and severity level from all 28 questions"""
        # PHQ-9 Questions (1-9) + GAD-7 Questions (10-16) + Additional Questions (17-28)
        self.total_score = (
            self.q1_interest + self.q2_feeling + self.q3_sleep + 
            self.q4_tired + self.q5_appetite + self.q6_self + 
            self.q7_concentrate + self.q8_movement + self.q9_suicide +
            self.q10_anxiety + self.q11_worry + self.q12_worry_excess +
            self.q13_relax + self.q14_restless + self.q15_afraid +
            self.q16_health_anxiety + self.q17_stressed + self.q18_emotional +
            self.q17_mood + self.q18_energy + self.q19_social +
            self.q20_hopeless + self.q21_irritable + self.q22_concentration +
            self.q23_sleep_quality + self.q24_appetite_change +
            self.q25_physical + self.q26_interest + self.q27_guilt +
            self.q28_selfesteem + self.q29_racing_heart + self.q30_breathing
        )
        
        # Calculate max possible score (30 questions × 3 points = 90)
        max_score = 90
        
        # Determine severity based on percentage of max score
        percentage = (self.total_score / max_score) * 100
        
        if percentage <= 10:  # 0-9 points
            self.severity = 'Minimal'
            self.recommendations = "Your score suggests minimal mental health concerns. Continue maintaining healthy habits, regular exercise, and social connections."
        elif percentage <= 25:  # 10-22 points
            self.severity = 'Mild'
            self.recommendations = "Your score suggests mild symptoms. Consider self-help strategies, regular exercise, and monitoring your symptoms. Practice stress management techniques."
        elif percentage <= 50:  # 23-45 points
            self.severity = 'Moderate'
            self.recommendations = "Your score suggests moderate symptoms. We recommend consulting with a mental health professional for support and guidance."
        elif percentage <= 75:  # 46-67 points
            self.severity = 'Moderately Severe'
            self.recommendations = "Your score suggests moderately severe symptoms. Please consider seeking professional help soon. Consider reaching out to a counselor or therapist."
        else:  # 68+ points
            self.severity = 'Severe'
            self.recommendations = "Your score suggests severe symptoms. Please reach out to a mental health professional or crisis line immediately. Your well-being is important."
        
        return self.total_score

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from models import db, User, Assessment
from datetime import datetime, timedelta

routes_bp = Blueprint('routes', __name__)

@routes_bp.route('/')
def index():
    """Home page - redirects to login or dashboard"""
    if current_user.is_authenticated:
        if current_user.is_admin:
            return redirect(url_for('routes.admin_dashboard'))
        return redirect(url_for('routes.user_dashboard'))
    return redirect(url_for('auth.login'))

@routes_bp.route('/dashboard')
@login_required
def user_dashboard():
    """User dashboard - shows assessment history and quick actions"""
    if current_user.is_authenticated and current_user.is_admin:
        return redirect(url_for('routes.admin_dashboard'))
    
    # Get recent assessments
    recent_assessments = Assessment.query.filter_by(user_id=current_user.id).order_by(
        Assessment.created_at.desc()
    ).limit(5).all()
    
    # Get latest assessment for current status
    latest_assessment = Assessment.query.filter_by(user_id=current_user.id).order_by(
        Assessment.created_at.desc()
    ).first()
    
    total_assessments = Assessment.query.filter_by(user_id=current_user.id).count()
    
    return render_template('user_dashboard.html', 
                         recent_assessments=recent_assessments,
                         latest_assessment=latest_assessment,
                         total_assessments=total_assessments)

@routes_bp.route('/admin')
@login_required
def admin_dashboard():
    """Admin dashboard - shows all users and statistics"""
    if not current_user.is_admin:
        flash('Access denied. Admin only.', 'danger')
        return redirect(url_for('routes.user_dashboard'))
    
    # Get statistics
    total_users = User.query.filter_by(is_admin=False).count()
    total_assessments = Assessment.query.count()
    
    # Get recent assessments
    recent_assessments = Assessment.query.order_by(Assessment.created_at.desc()).limit(10).all()
    
    # Get users with assessments
    users_with_data = db.session.query(User).join(Assessment).distinct().all()
    
    # Calculate average score
    all_scores = [a.total_score for a in Assessment.query.all()]
    avg_score = sum(all_scores) / len(all_scores) if all_scores else 0
    
    # Severity distribution
    severity_counts = {}
    for severity in ['Minimal', 'Mild', 'Moderate', 'Moderately Severe', 'Severe']:
        severity_counts[severity] = Assessment.query.filter_by(severity=severity).count()
    
    return render_template('admin_dashboard.html',
                         total_users=total_users,
                         total_assessments=total_assessments,
                         recent_assessments=recent_assessments,
                         avg_score=round(avg_score, 2),
                         severity_counts=severity_counts,
                         users_with_data=users_with_data,
                         User=User)

@routes_bp.route('/assessment', methods=['GET', 'POST'])
@login_required
def assessment():
    """Mental health assessment page using PHQ-9 questionnaire"""
    if request.method == 'POST':
        # Create new assessment
        new_assessment = Assessment(user_id=current_user.id)
        
        # Get form responses
        new_assessment.q1_interest = int(request.form.get('q1', 0))
        new_assessment.q2_feeling = int(request.form.get('q2', 0))
        new_assessment.q3_sleep = int(request.form.get('q3', 0))
        new_assessment.q4_tired = int(request.form.get('q4', 0))
        new_assessment.q5_appetite = int(request.form.get('q5', 0))
        new_assessment.q6_self = int(request.form.get('q6', 0))
        new_assessment.q7_concentrate = int(request.form.get('q7', 0))
        new_assessment.q8_movement = int(request.form.get('q8', 0))
        new_assessment.q9_suicide = int(request.form.get('q9', 0))
        
        # Additional 19 questions (GAD-7 and more)
        new_assessment.q10_anxiety = int(request.form.get('q10', 0))
        new_assessment.q11_worry = int(request.form.get('q11', 0))
        new_assessment.q12_worry_excess = int(request.form.get('q12', 0))
        new_assessment.q13_relax = int(request.form.get('q13', 0))
        new_assessment.q14_restless = int(request.form.get('q14', 0))
        new_assessment.q15_afraid = int(request.form.get('q15', 0))
        new_assessment.q16_health_anxiety = int(request.form.get('q16', 0))
        new_assessment.q17_stressed = int(request.form.get('q17', 0))
        new_assessment.q18_emotional = int(request.form.get('q18', 0))
        new_assessment.q17_mood = int(request.form.get('q17b', 0))
        new_assessment.q18_energy = int(request.form.get('q18b', 0))
        new_assessment.q19_social = int(request.form.get('q19', 0))
        new_assessment.q20_hopeless = int(request.form.get('q20', 0))
        new_assessment.q21_irritable = int(request.form.get('q21', 0))
        new_assessment.q22_concentration = int(request.form.get('q22', 0))
        new_assessment.q23_sleep_quality = int(request.form.get('q23', 0))
        new_assessment.q24_appetite_change = int(request.form.get('q24', 0))
        new_assessment.q25_physical = int(request.form.get('q25', 0))
        new_assessment.q26_interest = int(request.form.get('q26', 0))
        new_assessment.q27_guilt = int(request.form.get('q27', 0))
        new_assessment.q28_selfesteem = int(request.form.get('q28', 0))
        
        # Additional Physical Questions (29-30)
        new_assessment.q29_racing_heart = int(request.form.get('q29', 0))
        new_assessment.q30_breathing = int(request.form.get('q30', 0))
        
        # Calculate severity
        new_assessment.calculate_severity()
        
        db.session.add(new_assessment)
        db.session.commit()
        
        flash('Assessment completed successfully!', 'success')
        return redirect(url_for('routes.result', assessment_id=new_assessment.id))
    
    return render_template('assessment.html')

@routes_bp.route('/result/<int:assessment_id>')
@login_required
def result(assessment_id):
    """View assessment result"""
    assessment = Assessment.query.get_or_404(assessment_id)
    
    # Ensure user can only view their own results (unless admin)
    if assessment.user_id != current_user.id and not current_user.is_admin:
        flash('You do not have permission to view this result', 'danger')
        return redirect(url_for('routes.user_dashboard'))
    
    return render_template('result.html', assessment=assessment)

@routes_bp.route('/history')
@login_required
def history():
    """View assessment history"""
    if current_user.is_admin:
        # Admin sees all assessments
        all_assessments = Assessment.query.order_by(Assessment.created_at.desc()).all()
        return render_template('histroy.html', assessments=all_assessments, is_admin=True, User=User)
    
    # Regular user sees only their assessments
    user_assessments = Assessment.query.filter_by(user_id=current_user.id).order_by(
        Assessment.created_at.desc()
    ).all()
    
    return render_template('histroy.html', assessments=user_assessments, is_admin=False)

@routes_bp.route('/api/chart-data')
@login_required
def chart_data():
    """API endpoint for chart data"""
    if current_user.is_admin:
        # Admin gets all data
        assessments = Assessment.query.all()
    else:
        # Regular user gets only their data
        assessments = Assessment.query.filter_by(user_id=current_user.id).all()
    
    data = []
    for a in assessments:
        data.append({
            'date': a.created_at.strftime('%Y-%m-%d'),
            'score': a.total_score,
            'severity': a.severity
        })
    
    return jsonify(data)

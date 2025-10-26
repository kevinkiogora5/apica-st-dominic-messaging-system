from app.routes.auth import auth_bp
from app.routes.members import member_bp
from app.routes.ministries import ministry_bp
from app.routes.leaders import leader_bp
from app.routes.guests import guest_bp
from app.routes.messages import message_bp
from app.routes.announcements import announcement_bp
from app.routes.events import event_bp
from app.routes.message_template import template_bp
from app.routes.report import report_bp
from app.routes.stats import stats_bp  
from app.routes.sms import sms_bp 

def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(member_bp, url_prefix='/members')
    app.register_blueprint(ministry_bp, url_prefix='/ministries')
    app.register_blueprint(leader_bp, url_prefix='/leaders')
    app.register_blueprint(guest_bp, url_prefix='/guests')
    app.register_blueprint(message_bp, url_prefix='/messages')
    app.register_blueprint(announcement_bp, url_prefix='/announcements')
    app.register_blueprint(event_bp, url_prefix='/events')
    app.register_blueprint(template_bp, url_prefix='/templates')
    app.register_blueprint(report_bp, url_prefix='/reports')
    app.register_blueprint(stats_bp, url_prefix='/stats')
    app.register_blueprint(sms_bp, url_prefix='/sms')

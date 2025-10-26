from app.models.MessageTemplate import MessageTemplate, db
import datetime

class MessageTemplate_Service:

    # ---------------- GET all templates ----------------
    @staticmethod
    def get_templates():
        return MessageTemplate.query.order_by(MessageTemplate.created_at.desc()).all()

    # ---------------- CREATE template ----------------
    @staticmethod
    def create_template(title, content):
        template = MessageTemplate(
            title=title,
            content=content,
            created_at=datetime.datetime.utcnow()
        )
        db.session.add(template)
        db.session.commit()
        return template

    # ---------------- DELETE template ----------------
    @staticmethod
    def delete_template(template_id):
        template = MessageTemplate.query.get(template_id)
        if not template:
            return None
        db.session.delete(template)
        db.session.commit()
        return template
    
    # ---------------- UPDATE template ----------------
    @staticmethod
    def update_template(template_id, title=None, content=None):
        template = MessageTemplate.query.get(template_id)
        if not template:
            return None

        if title is not None:
            template.title = title
        if content is not None:
            template.content = content

        db.session.commit()
        return template

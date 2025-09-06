
import os
from .models import RefundRequest
from django.utils import timezone
from datetime import timedelta

# Lazy loaded model holders
_models = {'text':None,'image':None}

def download_text_model(model_name='distilbert-base-uncased-finetuned-sst-2-english', cache_dir=None):
    try:
        from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
        cache_dir = cache_dir or os.getenv('HF_CACHE_DIR')
        tokenizer = AutoTokenizer.from_pretrained(model_name, cache_dir=cache_dir)
        model = AutoModelForSequenceClassification.from_pretrained(model_name, cache_dir=cache_dir)
        pipe = pipeline('text-classification', model=model, tokenizer=tokenizer)
        _models['text'] = pipe
        return True
    except Exception as e:
        print('Text model download failed:', e)
        return False

def download_image_model():
    try:
        import tensorflow as tf
        from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input
        _models['image'] = {'model': ResNet50(weights='imagenet'), 'preprocess': preprocess_input}
        return True
    except Exception as e:
        print('Image model download failed:', e)
        return False

def preprocess_text(explanation):
    # demo preprocessing: lowercase, strip, remove extra spaces
    if not explanation: return ''
    return ' '.join(explanation.lower().strip().split())

def preprocess_image(image_field, save_path=None):
    # saves a resized copy for demo purposes
    if not image_field: return None
    from PIL import Image
    img = Image.open(image_field.path).convert('RGB')
    img = img.resize((224,224))
    save_path = save_path or (image_field.path + '_preprocessed.jpg')
    img.save(save_path, format='JPEG')
    return save_path

# Simple rule engine
def rule_engine(refund: RefundRequest):
    now = timezone.now()
    reason = 'valid'
    notes = []
    if refund.order and refund.order.order_date:
        if refund.created_at - refund.order.order_date > timedelta(days=30):
            reason = 'suspicious'
            notes.append('Late request')
    recent = RefundRequest.objects.filter(customer=refund.customer, created_at__gte=now - timedelta(days=30)).exclude(id=refund.id)
    if recent.count() >= 3:
        reason = 'suspicious'
        notes.append('Multiple recent refunds')
    return reason, '; '.join(notes)

def analyze_text(explanation: str):
    text = preprocess_text(explanation)
    if _models.get('text') is None:
        # heuristic fallback
        positive = ['broken','damaged','not working','defect','leak','stain']
        negative = ["don't like","dont like","changed mind","not satisfied"]
        for w in positive:
            if w in text: return 'valid'
        for w in negative:
            if w in text: return 'suspicious'
        return 'unknown'
    try:
        res = _models['text'](text[:512])
        label = res[0]['label'].lower()
        return 'valid' if 'positive' in label or 'pos' in label else 'suspicious'
    except Exception:
        return 'unknown'

def analyze_image(order_image_field, refund_image_field):
    if refund_image_field is None:
        return 'unknown'
    if _models.get('image') is None:
        return 'valid'  # fallback: presence of image -> valid
    try:
        import numpy as np
        from PIL import Image
        img = Image.open(refund_image_field.path).resize((224,224)).convert('RGB')
        x = np.array(img)[None,...]
        x = _models['image']['preprocess'](x)
        preds = _models['image']['model'].predict(x)
        return 'valid'
    except Exception:
        return 'unknown'

def make_decision(refund: RefundRequest):
    rule_res, rule_notes = rule_engine(refund)
    ai_text = analyze_text(refund.explanation)
    ai_image = analyze_image(getattr(refund.order,'order_image',None), refund.image)
    ai_res = 'valid' if ai_text=='valid' or ai_image=='valid' else 'suspicious' if ai_text=='suspicious' else 'unknown'
    final = 'approved' if rule_res=='valid' and ai_res=='valid' else 'rejected'
    notes = f"Rule: {rule_notes}; Text:{ai_text}; Image:{ai_image}"
    return rule_res, ai_res, final, notes

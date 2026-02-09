from PIL import Image, ImageDraw
import io

def process_visuals(image_bytes, analysis_result, threshold):
    img = Image.open(io.BytesIO(image_bytes))
    draw = ImageDraw.Draw(img)
    
    # Point 3: Probabilistic Decisions - Filtering by Confidence
    detected_objects = []
    if analysis_result.objects and hasattr(analysis_result.objects, 'list'):
        for obj in analysis_result.objects.list:
            # Get confidence from the first tag (objects have tags with confidence)
            if obj.tags and len(obj.tags) > 0:
                tag_confidence = obj.tags[0].confidence
                
                if tag_confidence >= threshold:
                    rect = obj.bounding_box
                    # Green for high confidence, Red for low (Uncertainty Handling)
                    color = "#00FF00" if tag_confidence > 0.8 else "#FF4B4B"
                    draw.rectangle(
                        [rect.x, rect.y, rect.x + rect.width, rect.y + rect.height], 
                        outline=color, width=5
                    )
                    detected_objects.append(f"{obj.tags[0].name} ({tag_confidence:.2%})")
    
    return img, detected_objects
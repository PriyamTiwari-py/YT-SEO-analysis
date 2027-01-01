from src.core.seo_engine import SEOEngine
from src.utils.videoExtraction import get_video_metadata

meta_data=get_video_metadata('https://www.youtube.com/watch?v=QdqXwaX1sqg')
seo_engine=SEOEngine()
result=seo_engine.generate(meta_data)
print(result)

Smart Project AI Hub - Full Deliverable (Minimal)

محتوى الحزمة: مشروع ويب متكامل (Frontend React minimal + Backend FastAPI minimal + Automation scripts)

تشغيل محلي (بدون Docker، يتطلب Python 3.10+, Node.js للتطوير الفرونت):

Backend:
  - python -m venv .venv
  - source .venv/bin/activate  # أو .venv\Scripts\activate على Windows
  - pip install -r backend/requirements.txt
  - cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Frontend (dev minimal):
  - cd frontend
  - npm install
  - npm start  # يعمل على http://localhost:3000

ملاحظات:
  - الحزمة مصغرة لتكون قابلة للتشغيل وعرض ديمو.
  - لتشغيل كامل مع Docker، استخدم docker-compose (تعليمات موجودة في الملف).


# Deploy via GitHub: Backend on Render + Frontend on Vercel

## 1) Push to GitHub
- أنشئ Repo جديد وادفع مجلد المشروع كله.

## 2) Backend (FastAPI) على Render
- في Render: New + Web Service → من GitHub → اختَر الريبو.
- Render يدعم monorepo. اضبط:
  - Root Directory: `backend`
  - Build Command: `pip install -r requirements.txt`
  - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}`
- انتظر النشر وخد رابط الخدمة (مثال): `https://smart-project-ai-hub-backend.onrender.com`

## 3) Frontend (Vite React) على Vercel
- في Vercel: New Project → اختَر نفس الريبو.
- في الإعدادات المتقدمة (Root Directory) اختر `frontend`.
- Build Command: تلقائي (`vite build`) أو اتركه الافتراضي.
- Output Directory: `dist`
- Environment Variables:
  - `VITE_API_URL = https://smart-project-ai-hub-backend.onrender.com`
- انشر المشروع. بعد الإطلاق، افتح الدومين الناتج (مثال): `https://smart-ai-hub-frontend.vercel.app`

## 4) اختبار سريع
- افتح واجهة الويب على Vercel.
- جرّب Load Overview ثم رفع صورة (سيتم إرسال الطلب للـ Backend على Render).

## ملاحظات
- تم تفعيل CORS في FastAPI للسماح للجميع؛ يمكنك تقييده لاحقًا لقائمة أصول محددة.
- إن أردت Netlify بدل Vercel، اضبط بيئة البناء كالآتي:
  - Base directory: `frontend`
  - Build command: `vite build`
  - Publish directory: `frontend/dist`
  - متغير البيئة: `VITE_API_URL` بنفس قيمة رابط الـ Backend.

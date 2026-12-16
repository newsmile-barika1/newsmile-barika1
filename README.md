# New Smile Dental Clinic — Dr. Nouis Souhila

موقع تعريفي من صفحة واحدة (عربي، RTL) لعيادة نيو سمايل لطب وجراحة الأسنان — بريكة.

- `index.html` مبني على قالب mehdi-dental-clinic بنفس التصميم؛ البيانات في `CLINIC` و`MEDIA` و`I18N` أعلى السكربت
- `images/README.md` قائمة الصور المطلوبة وأسماؤها
- `vercel.json` رؤوس الأمان (CSP وغيرها) والتخزين المؤقت — نفس سياسة CSP موجودة أيضاً كـ meta داخل الصفحة
- السكربتات المضمّنة مسموحة بالبصمة (sha256)؛ بعد تعديلها شغّل `python update-csp.py index.html vercel.json`.

from fastapi import FastAPI
app = FastAPI(title="Notifier Service")
# تشغيل العامل كـ process مستقل عبر CMD مخصص في الإنتاج. في المراحل الأولى يكفي worker.py.

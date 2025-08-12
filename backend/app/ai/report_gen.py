def generate_answer(project_id: str, question: str):
    # Minimal deterministic demo answer; replace with GPT integration if needed
    q = question.lower()
    if 'progress' in q or 'نسبة' in q:
        return f'حاليًا نسبة الإنجاز للمشروع {project_id} حوالي 42% (قيمة تجريبية).'
    if 'تكلفة' in q or 'budget' in q:
        return 'التكلفة المتوقعة حسب البيانات التجريبية: 125,000 ر.س'
    return 'يمكنك مراجعة لوحة المتابعة أو التقارير للحصول على تفاصيل أو أرفق صورة للمشكلة.'

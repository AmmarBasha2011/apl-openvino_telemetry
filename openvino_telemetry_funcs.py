"""مولّد تلقائياً — مكتبة openvino_telemetry لـ APL.

مكتبة openvino_telemetry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openvino_telemetry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENVINO_TELEMETRY_FUNCS = {
    "وبينفينو_تيليميتري_باكيند_باكيند_باكيند_ريجيستري": "openvino_telemetry.backend.backend.BackendRegistry",
    "وبينفينو_تيليميتري_باكيند_باكيند_باكيند_ريجيستري_جلب_باكيند": "openvino_telemetry.backend.backend.BackendRegistry.get_backend",
    "وبينفينو_تيليميتري_باكيند_باكيند_باكيند_ريجيستري_ريجيستير_باكيند": "openvino_telemetry.backend.backend.BackendRegistry.register_backend",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند": "openvino_telemetry.backend.backend.TelemetryBackend",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_احذف_سيد_ملف": "openvino_telemetry.backend.backend.TelemetryBackend.remove_cid_file",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_بويلد_خطأ_ميساج": "openvino_telemetry.backend.backend.TelemetryBackend.build_error_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_بويلد_ستاك_تراك_ميساج": "openvino_telemetry.backend.backend.TelemetryBackend.build_stack_trace_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_بويلد_سيسيون_بدء_ميساج": "openvino_telemetry.backend.backend.TelemetryBackend.build_session_start_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_بويلد_سيسيون_نهاية_ميساج": "openvino_telemetry.backend.backend.TelemetryBackend.build_session_end_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_بويلد_يفينت_ميساج": "openvino_telemetry.backend.backend.TelemetryBackend.build_event_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_جينيرات_جديد_سيد_ملف": "openvino_telemetry.backend.backend.TelemetryBackend.generate_new_cid_file",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_سيد_ملف_ينيتياليزيد": "openvino_telemetry.backend.backend.TelemetryBackend.cid_file_initialized",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_سيند": "openvino_telemetry.backend.backend.TelemetryBackend.send",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_ضبط_إحصاءات": "openvino_telemetry.backend.backend.TelemetryBackend.set_stats",
    "وبينفينو_تيليميتري_باكيند_باكيند_تيليميتري_باكيند_ميتا_كلاس": "openvino_telemetry.backend.backend.TelemetryBackendMetaClass",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند": "openvino_telemetry.backend.backend_ga4.GA4Backend",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_احذف_سيد_ملف": "openvino_telemetry.backend.backend_ga4.GA4Backend.remove_cid_file",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_بويلد_خطأ_ميساج": "openvino_telemetry.backend.backend_ga4.GA4Backend.build_error_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_بويلد_ستاك_تراك_ميساج": "openvino_telemetry.backend.backend_ga4.GA4Backend.build_stack_trace_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_بويلد_سيسيون_بدء_ميساج": "openvino_telemetry.backend.backend_ga4.GA4Backend.build_session_start_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_بويلد_سيسيون_نهاية_ميساج": "openvino_telemetry.backend.backend_ga4.GA4Backend.build_session_end_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_بويلد_يفينت_ميساج": "openvino_telemetry.backend.backend_ga4.GA4Backend.build_event_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_جينيرات_جديد_سيد_ملف": "openvino_telemetry.backend.backend_ga4.GA4Backend.generate_new_cid_file",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_جينيرات_جديد_سيسيون_يد": "openvino_telemetry.backend.backend_ga4.GA4Backend.generate_new_session_id",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_سيد_ملف_ينيتياليزيد": "openvino_telemetry.backend.backend_ga4.GA4Backend.cid_file_initialized",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_سيند": "openvino_telemetry.backend.backend_ga4.GA4Backend.send",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_GA_4_باكيند_ضبط_إحصاءات": "openvino_telemetry.backend.backend_ga4.GA4Backend.set_stats",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_هل_دوكير": "openvino_telemetry.backend.backend_ga4.is_docker",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_هل_فاليد_سيد": "openvino_telemetry.backend.backend_ga4.is_valid_cid",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند": "openvino_telemetry.backend.backend_ga.GABackend",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_احذف_سيد_ملف": "openvino_telemetry.backend.backend_ga.GABackend.remove_cid_file",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_بويلد_خطأ_ميساج": "openvino_telemetry.backend.backend_ga.GABackend.build_error_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_بويلد_ستاك_تراك_ميساج": "openvino_telemetry.backend.backend_ga.GABackend.build_stack_trace_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_بويلد_سيسيون_بدء_ميساج": "openvino_telemetry.backend.backend_ga.GABackend.build_session_start_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_بويلد_سيسيون_نهاية_ميساج": "openvino_telemetry.backend.backend_ga.GABackend.build_session_end_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_بويلد_يفينت_ميساج": "openvino_telemetry.backend.backend_ga.GABackend.build_event_message",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_جينيرات_جديد_سيد_ملف": "openvino_telemetry.backend.backend_ga.GABackend.generate_new_cid_file",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_سيد_ملف_ينيتياليزيد": "openvino_telemetry.backend.backend_ga.GABackend.cid_file_initialized",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_سيند": "openvino_telemetry.backend.backend_ga.GABackend.send",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_GA_باكيند_ضبط_إحصاءات": "openvino_telemetry.backend.backend_ga.GABackend.set_stats",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_هل_فاليد_سيد": "openvino_telemetry.backend.backend_ga.is_valid_cid",
    "وبينفينو_تيليميتري_مين_تيليميتري": "openvino_telemetry.main.Telemetry",
    "وبينفينو_تيليميتري_مين_تيليميتري_بدء_سيسيون": "openvino_telemetry.main.Telemetry.start_session",
    "وبينفينو_تيليميتري_مين_تيليميتري_تشيك_حسب_كمد_سطر_يف_ديالوج_نيديد": "openvino_telemetry.main.Telemetry.check_by_cmd_line_if_dialog_needed",
    "وبينفينو_تيليميتري_مين_تيليميتري_جلب_إحصاءات": "openvino_telemetry.main.Telemetry.get_stats",
    "وبينفينو_تيليميتري_مين_تيليميتري_جلب_فيرسيون": "openvino_telemetry.main.Telemetry.get_version",
    "وبينفينو_تيليميتري_مين_تيليميتري_سيند_خطأ": "openvino_telemetry.main.Telemetry.send_error",
    "وبينفينو_تيليميتري_مين_تيليميتري_سيند_ستاك_تراك": "openvino_telemetry.main.Telemetry.send_stack_trace",
    "وبينفينو_تيليميتري_مين_تيليميتري_سيند_وبت_ين_يفينت": "openvino_telemetry.main.Telemetry.send_opt_in_event",
    "وبينفينو_تيليميتري_مين_تيليميتري_سيند_يفينت": "openvino_telemetry.main.Telemetry.send_event",
    "وبينفينو_تيليميتري_مين_تيليميتري_فورك_شوتدون": "openvino_telemetry.main.Telemetry.force_shutdown",
    "وبينفينو_تيليميتري_مين_تيليميتري_نهاية_سيسيون": "openvino_telemetry.main.Telemetry.end_session",
    "وبينفينو_تيليميتري_مين_تيليميتري_وبت_اوت": "openvino_telemetry.main.Telemetry.opt_out",
    "وبينفينو_تيليميتري_مين_تيليميتري_وبت_ين": "openvino_telemetry.main.Telemetry.opt_in",
    "وبينفينو_تيليميتري_مين_تيليميتري_وبتيد_اوت_حسب_ينف": "openvino_telemetry.main.Telemetry.opted_out_by_env",
    "وبينفينو_تيليميتري_مين_تيليميتري_ينيت": "openvino_telemetry.main.Telemetry.init",
    "وبينفينو_تيليميتري_مين_سينجليتون_ميتا_كلاس": "openvino_telemetry.main.SingletonMetaClass",
    "وبينفينو_تيليميتري_مين_وبت_ين_ستاتوس": "openvino_telemetry.main.OptInStatus",
    "وبينفينو_تيليميتري_وبت_ين_اوت_مين": "openvino_telemetry.opt_in_out.main",
    "وبينفينو_تيليميتري_وتيلس_إحصاءات_بروسيسور_إحصاءات_بروسيسور": "openvino_telemetry.utils.stats_processor.StatsProcessor",
    "وبينفينو_تيليميتري_وتيلس_إحصاءات_بروسيسور_إحصاءات_بروسيسور_إحصاءات_ملف": "openvino_telemetry.utils.stats_processor.StatsProcessor.stats_file",
    "وبينفينو_تيليميتري_وتيلس_إحصاءات_بروسيسور_إحصاءات_بروسيسور_إنشاء_جديد_إحصاءات_ملف": "openvino_telemetry.utils.stats_processor.StatsProcessor.create_new_stats_file",
    "وبينفينو_تيليميتري_وتيلس_إحصاءات_بروسيسور_إحصاءات_بروسيسور_احذف_إحصاءات_ملف": "openvino_telemetry.utils.stats_processor.StatsProcessor.remove_stats_file",
    "وبينفينو_تيليميتري_وتيلس_إحصاءات_بروسيسور_إحصاءات_بروسيسور_جلب_إحصاءات": "openvino_telemetry.utils.stats_processor.StatsProcessor.get_stats",
    "وبينفينو_تيليميتري_وتيلس_إحصاءات_بروسيسور_إحصاءات_بروسيسور_حدّث_إحصاءات": "openvino_telemetry.utils.stats_processor.StatsProcessor.update_stats",
    "وبينفينو_تيليميتري_وتيلس_سيد_احذف_سيد_ملف": "openvino_telemetry.utils.cid.remove_cid_file",
    "وبينفينو_تيليميتري_وتيلس_سيد_جلب_سيد": "openvino_telemetry.utils.cid.get_cid",
    "وبينفينو_تيليميتري_وتيلس_سيد_جلب_سيد_مسار": "openvino_telemetry.utils.cid.get_cid_path",
    "وبينفينو_تيليميتري_وتيلس_سيد_جلب_ور_جينيرات_سيد": "openvino_telemetry.utils.cid.get_or_generate_cid",
    "وبينفينو_تيليميتري_وتيلس_سيد_ساف_سيد_إلى_ملف": "openvino_telemetry.utils.cid.save_cid_to_file",
    "وبينفينو_تيليميتري_وتيلس_سيندير_تيليميتري_سيندير": "openvino_telemetry.utils.sender.TelemetrySender",
    "وبينفينو_تيليميتري_وتيلس_سيندير_تيليميتري_سيندير_أغلق": "openvino_telemetry.utils.sender.TelemetrySender.close",
    "وبينفينو_تيليميتري_وتيلس_سيندير_تيليميتري_سيندير_سيند": "openvino_telemetry.utils.sender.TelemetrySender.send",
    "وبينفينو_تيليميتري_وتيلس_سيندير_تيليميتري_سيندير_فلوش": "openvino_telemetry.utils.sender.TelemetrySender.flush",
    "وبينفينو_تيليميتري_وتيلس_سيندير_تيليميتري_سيندير_فورك_شوتدون": "openvino_telemetry.utils.sender.TelemetrySender.force_shutdown",
    "وبينفينو_تيليميتري_وتيلس_كولوريد_برينت_كولوريد_برينت": "openvino_telemetry.utils.colored_print.colored_print",
    "وبينفينو_تيليميتري_وتيلس_ميساج_ميساج": "openvino_telemetry.utils.message.Message",
    "وبينفينو_تيليميتري_وتيلس_ميساج_ميساج_نوع": "openvino_telemetry.utils.message.MessageType",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_ديالوج_نتيجة": "openvino_telemetry.utils.opt_in_checker.DialogResult",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_كونسينت_تشيك_نتيجة": "openvino_telemetry.utils.opt_in_checker.ConsentCheckResult",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير": "openvino_telemetry.utils.opt_in_checker.OptInChecker",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_إنشاء_جديد_كونسينت_ملف": "openvino_telemetry.utils.opt_in_checker.OptInChecker.create_new_consent_file",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_إنشاء_ور_تشيك_كونسينت_دير": "openvino_telemetry.utils.opt_in_checker.OptInChecker.create_or_check_consent_dir",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_تشيك": "openvino_telemetry.utils.opt_in_checker.OptInChecker.check",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_جلب_معلومات_فروم_كونسينت_ملف": "openvino_telemetry.utils.opt_in_checker.OptInChecker.get_info_from_consent_file",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_حدّث_نتيجة": "openvino_telemetry.utils.opt_in_checker.OptInChecker.update_result",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_كونسينت_ملف": "openvino_telemetry.utils.opt_in_checker.OptInChecker.consent_file",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_كونسينت_ملف_أساس_دير": "openvino_telemetry.utils.opt_in_checker.OptInChecker.consent_file_base_dir",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_كونسينت_ملف_سوبديريكتوري": "openvino_telemetry.utils.opt_in_checker.OptInChecker.consent_file_subdirectory",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_كونسينت_ملف_هل_يمبتي": "openvino_telemetry.utils.opt_in_checker.OptInChecker.consent_file_is_empty",
    "وبينفينو_تيليميتري_وتيلس_وبت_ين_تشيكير_وبت_ين_تشيكير_وبت_ين_ديالوج": "openvino_telemetry.utils.opt_in_checker.OptInChecker.opt_in_dialog",
    "وبينفينو_تيليميتري_وتيلس_ينبوت_ويث_مهلة_برينت_ويثاوت_نهاية_سطر": "openvino_telemetry.utils.input_with_timeout.print_without_end_line",
    "وبينفينو_تيليميتري_وتيلس_ينبوت_ويث_مهلة_ينبوت_ويث_مهلة": "openvino_telemetry.utils.input_with_timeout.input_with_timeout",
}

OPENVINO_TELEMETRY_CONSTS = {
    "وبينفينو_تيليميتري_باكيند_MAX_ريكويستس_IN_بروجريس": "openvino_telemetry.backend.MAX_REQUESTS_IN_PROGRESS",
    "وبينفينو_تيليميتري_باكيند_باكيند_جا_4_MAX_ريكويستس_IN_بروجريس": "openvino_telemetry.backend.backend_ga4.MAX_REQUESTS_IN_PROGRESS",
    "وبينفينو_تيليميتري_مين_OPT_IN_EVENT_FLUSH_مهلة": "openvino_telemetry.main.OPT_IN_EVENT_FLUSH_TIMEOUT",
    "وبينفينو_تيليميتري_وتيلس_سيندير_EXIT_FLUSH_مهلة": "openvino_telemetry.utils.sender.EXIT_FLUSH_TIMEOUT",
    "وبينفينو_تيليميتري_وتيلس_سيندير_MAX_QUEUE_SIZE": "openvino_telemetry.utils.sender.MAX_QUEUE_SIZE",
}

IMPORT_MODULES = ['openvino_telemetry', 'openvino_telemetry.backend', 'openvino_telemetry.backend.backend', 'openvino_telemetry.backend.backend_ga', 'openvino_telemetry.backend.backend_ga4', 'openvino_telemetry.main', 'openvino_telemetry.opt_in_out', 'openvino_telemetry.utils.cid', 'openvino_telemetry.utils.colored_print', 'openvino_telemetry.utils.input_with_timeout', 'openvino_telemetry.utils.message', 'openvino_telemetry.utils.opt_in_checker', 'openvino_telemetry.utils.sender', 'openvino_telemetry.utils.stats_processor']
IMPORT_CHECK = r"(?<![\w.])(?:openvino_telemetry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENVINO_TELEMETRY_HELP = [
    "# openvino_telemetry - مكتبة openvino_telemetry للغة APL",
]

_OPENVINO_TELEMETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openvino_telemetry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENVINO_TELEMETRY_CONSTS:
        return OPENVINO_TELEMETRY_CONSTS[word]
    if word in OPENVINO_TELEMETRY_FUNCS:
        return OPENVINO_TELEMETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENVINO_TELEMETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENVINO_TELEMETRY_TOKEN.sub(_openvino_telemetry_replace, text)

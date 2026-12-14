"""مولّد تلقائياً — مكتبة spotinst_agent لـ APL.

مكتبة spotinst_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spotinst_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPOTINST_AGENT_FUNCS = {
    "سبوتينست_اجينت_إنشاء_اجينت_لوكال_فولديرس": "spotinst_agent.create_agent_local_folders",
    "سبوتينست_اجينت_إنشاء_كريدس_ملف": "spotinst_agent.create_creds_file",
    "سبوتينست_اجينت_اجينت_جلب_كلاود_بروفيدير": "spotinst_agent.agent.get_cloud_provider",
    "سبوتينست_اجينت_اجينت_شغّل_اجينت": "spotinst_agent.agent.run_agent",
    "سبوتينست_اجينت_اجينتينيت_جلب_ازور_بول_يد_اند_نود_يد": "spotinst_agent.agentinit.getAzurePoolIdAndNodeId",
    "سبوتينست_اجينت_اجينتينيت_جلب_ازور_سبوت_ينستانك_ديتيلس": "spotinst_agent.agentinit.getAzureSpotInstanceDetails",
    "سبوتينست_اجينت_اجينتينيت_جلب_ازور_ينستانك_ديتيلس": "spotinst_agent.agentinit.getAzureInstanceDetails",
    "سبوتينست_اجينت_اجينتينيت_جلب_ازور_ينستانك_يد": "spotinst_agent.agentinit.getAzureInstanceId",
    "سبوتينست_اجينت_اجينتينيت_جلب_اوس_ينستانك_ديتيلس": "spotinst_agent.agentinit.getAwsInstanceDetails",
    "سبوتينست_اجينت_اجينتينيت_جلب_اوس_ينستانك_يد": "spotinst_agent.agentinit.getAwsInstanceId",
    "سبوتينست_اجينت_اجينتينيت_جلب_جكب_ينستانك_ديتيلس": "spotinst_agent.agentinit.getGcpInstanceDetails",
    "سبوتينست_اجينت_اجينتينيت_جلب_جكب_ينستانك_ميتاداتا": "spotinst_agent.agentinit.getGcpInstanceMetadata",
    "سبوتينست_اجينت_اجينتينيت_ينيت_كونفيجوراتيون": "spotinst_agent.agentinit.init__configuration",
    "سبوتينست_اجينت_اكتب_كريدس_مسار": "spotinst_agent.write_creds_path",
    "سبوتينست_اجينت_بارس_ارجومينتس": "spotinst_agent.parse_arguments",
    "سبوتينست_اجينت_باسيمودول_مودول": "spotinst_agent.basemodule.Module",
    "سبوتينست_اجينت_باسيمودول_مودول_جلب_ستشيدول": "spotinst_agent.basemodule.Module.get_schedule",
    "سبوتينست_اجينت_باسيمودول_مودول_جلب_ينابل": "spotinst_agent.basemodule.Module.get_enable",
    "سبوتينست_اجينت_باسيمودول_مودول_حمّل_سبلي": "spotinst_agent.basemodule.Module.load_splay",
    "سبوتينست_اجينت_باسيمودول_مودول_حمّل_ينتيرفال": "spotinst_agent.basemodule.Module.load_interval",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير": "spotinst_agent.taskmanager.TaskManager",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_إيقاف": "spotinst_agent.taskmanager.TaskManager.stop",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_بدء": "spotinst_agent.taskmanager.TaskManager.start",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_حمّل_مودوليس": "spotinst_agent.taskmanager.TaskManager.load_modules",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_ستشيدول_مودول": "spotinst_agent.taskmanager.TaskManager.schedule_module",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_ستشيدول_ينيتياتور_مودول": "spotinst_agent.taskmanager.TaskManager.schedule_initiator_module",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_مينلوب": "spotinst_agent.taskmanager.TaskManager.mainloop",
    "سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_ينيت_مودول": "spotinst_agent.taskmanager.TaskManager.init_module",
    "سبوتينست_اجينت_تاسكماناجير_هل_مودول": "spotinst_agent.taskmanager.isModule",
    "سبوتينست_اجينت_جلب_كوليكتور_فيليس": "spotinst_agent.get_collector_files",
    "سبوتينست_اجينت_جلب_وركير_فيليس": "spotinst_agent.get_worker_files",
    "سبوتينست_اجينت_جلب_ينيتياتور_فيليس": "spotinst_agent.get_initiator_files",
    "سبوتينست_اجينت_ستشيدولير_تاسك": "spotinst_agent.scheduler.Task",
    "سبوتينست_اجينت_ستشيدولير_تاسك_ريستشيدول": "spotinst_agent.scheduler.Task.reschedule",
    "سبوتينست_اجينت_ستشيدولير_تاسك_هاندل_استثناء": "spotinst_agent.scheduler.Task.handle_exception",
    "سبوتينست_اجينت_ستشيدولير_تاسك_يكسيكوت": "spotinst_agent.scheduler.Task.execute",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_تاسك_ميكسين": "spotinst_agent.scheduler.ThreadedTaskMixin",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_تاسك_ميكسين_ثريديدكال": "spotinst_agent.scheduler.ThreadedTaskMixin.threadedcall",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_ستشيدولير": "spotinst_agent.scheduler.ThreadedScheduler",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_ستشيدولير_إيقاف": "spotinst_agent.scheduler.ThreadedScheduler.stop",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_ستشيدولير_بدء": "spotinst_agent.scheduler.ThreadedScheduler.start",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_سينجل_تاسك": "spotinst_agent.scheduler.ThreadedSingleTask",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_مونثدي_تاسك": "spotinst_agent.scheduler.ThreadedMonthdayTask",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_ويكدي_تاسك": "spotinst_agent.scheduler.ThreadedWeekdayTask",
    "سبوتينست_اجينت_ستشيدولير_ثريديد_ينتيرفال_تاسك": "spotinst_agent.scheduler.ThreadedIntervalTask",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير": "spotinst_agent.scheduler.Scheduler",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_أضف_ديتيم_تاسك": "spotinst_agent.scheduler.Scheduler.add_daytime_task",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_أضف_سينجل_تاسك": "spotinst_agent.scheduler.Scheduler.add_single_task",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_أضف_ينتيرفال_تاسك": "spotinst_agent.scheduler.Scheduler.add_interval_task",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_إيقاف": "spotinst_agent.scheduler.Scheduler.stop",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_بدء": "spotinst_agent.scheduler.Scheduler.start",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_ستشيدول_تاسك": "spotinst_agent.scheduler.Scheduler.schedule_task",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_ستشيدول_تاسك_ابس": "spotinst_agent.scheduler.Scheduler.schedule_task_abs",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_كانسيل": "spotinst_agent.scheduler.Scheduler.cancel",
    "سبوتينست_اجينت_ستشيدولير_ستشيدولير_نوت_رونينج": "spotinst_agent.scheduler.SchedulerNotRunning",
    "سبوتينست_اجينت_ستشيدولير_سينجل_تاسك": "spotinst_agent.scheduler.SingleTask",
    "سبوتينست_اجينت_ستشيدولير_سينجل_تاسك_ريستشيدول": "spotinst_agent.scheduler.SingleTask.reschedule",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_تاسك_ميكسين": "spotinst_agent.scheduler.ForkedTaskMixin",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير": "spotinst_agent.scheduler.ForkedScheduler",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير_إيقاف": "spotinst_agent.scheduler.ForkedScheduler.stop",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير_بدء": "spotinst_agent.scheduler.ForkedScheduler.start",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير_سيجنالهاندلير": "spotinst_agent.scheduler.ForkedScheduler.signalhandler",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_سينجل_تاسك": "spotinst_agent.scheduler.ForkedSingleTask",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_مونثدي_تاسك": "spotinst_agent.scheduler.ForkedMonthdayTask",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_ويكدي_تاسك": "spotinst_agent.scheduler.ForkedWeekdayTask",
    "سبوتينست_اجينت_ستشيدولير_فوركيد_ينتيرفال_تاسك": "spotinst_agent.scheduler.ForkedIntervalTask",
    "سبوتينست_اجينت_ستشيدولير_مونثدي_تاسك": "spotinst_agent.scheduler.MonthdayTask",
    "سبوتينست_اجينت_ستشيدولير_مونثدي_تاسك_يكسيكوت": "spotinst_agent.scheduler.MonthdayTask.execute",
    "سبوتينست_اجينت_ستشيدولير_ميثود": "spotinst_agent.scheduler.method",
    "سبوتينست_اجينت_ستشيدولير_ويكدي_تاسك": "spotinst_agent.scheduler.WeekdayTask",
    "سبوتينست_اجينت_ستشيدولير_ويكدي_تاسك_يكسيكوت": "spotinst_agent.scheduler.WeekdayTask.execute",
    "سبوتينست_اجينت_ستشيدولير_ينتيرفال_تاسك": "spotinst_agent.scheduler.IntervalTask",
    "سبوتينست_اجينت_ستشيدولير_ينتيرفال_تاسك_ريستشيدول": "spotinst_agent.scheduler.IntervalTask.reschedule",
    "سبوتينست_اجينت_ستشيدولير_ينتيرفال_تاسك_يكسيكوت": "spotinst_agent.scheduler.IntervalTask.execute",
    "سبوتينست_اجينت_ستشيدولير_يوم_تاسك_ريستشيدولير": "spotinst_agent.scheduler.DayTaskRescheduler",
    "سبوتينست_اجينت_ستشيدولير_يوم_تاسك_ريستشيدولير_جلب_ستشيدول_وقت": "spotinst_agent.scheduler.DayTaskRescheduler.get_schedule_time",
    "سبوتينست_اجينت_ستشيدولير_يوم_تاسك_ريستشيدولير_ريستشيدول": "spotinst_agent.scheduler.DayTaskRescheduler.reschedule",
    "سبوتينست_اجينت_مين": "spotinst_agent.main",
    "سبوتينست_اجينت_هاندل_أساس_مودوليس": "spotinst_agent.handle_base_modules",
    "سبوتينست_اجينت_هاندل_اجينت_مسار": "spotinst_agent.handle_agent_path",
    "سبوتينست_اجينت_هاندل_بريريكويسيتيس": "spotinst_agent.handle_prerequisites",
    "سبوتينست_اجينت_هاندل_كريدينتيالس": "spotinst_agent.handle_credentials",
    "سبوتينست_اجينت_هاندل_كلاود_بروفيدير": "spotinst_agent.handle_cloud_provider",
    "سبوتينست_اجينت_هاندل_يمل_ملف": "spotinst_agent.handle_yml_file",
    "سبوتينست_اجينت_وتيلس_بارس_يمل": "spotinst_agent.utils.parse_yml",
    "سبوتينست_اجينت_وتيلس_جلب_ازور_ميتاداتا": "spotinst_agent.utils.get_azure_metadata",
    "سبوتينست_اجينت_وتيلس_جلب_جكب_ميتاداتا": "spotinst_agent.utils.get_gcp_metadata",
    "سبوتينست_اجينت_وتيلس_حمّل_كلاس_فروم_اسم": "spotinst_agent.utils.load_class_from_name",
    "سبوتينست_اجينت_وتيلس_ريتريف_كريدس": "spotinst_agent.utils.retrieve_creds",
    "سبوتينست_اجينت_وتيلس_ساف_اقرأ_سيمبل_ورل": "spotinst_agent.utils.safe_read_simple_url",
    "سبوتينست_اجينت_وتيلس_ساف_بوت_سيمبل_ورل": "spotinst_agent.utils.safe_put_simple_url",
    "سبوتينست_اجينت_وتيلس_ساف_بوت_ورل": "spotinst_agent.utils.safe_put_url",
    "سبوتينست_اجينت_وتيلس_ساف_بوست_ورل": "spotinst_agent.utils.safe_post_url",
    "سبوتينست_اجينت_وتيلس_ساف_جلب_جسون": "spotinst_agent.utils.safe_get_json",
    "سبوتينست_اجينت_وتيلس_ساف_جلب_سيمبل_ورل": "spotinst_agent.utils.safe_get_simple_url",
    "سبوتينست_اجينت_وتيلس_ساف_جلب_ورل": "spotinst_agent.utils.safe_get_url",
    "سبوتينست_اجينت_وتيلس_سافيجيت": "spotinst_agent.utils.safeget",
    "سبوتينست_اجينت_ينستال_اند_ينيت_اجينت": "spotinst_agent.install_and_init_agent",
    "سبوتينست_اجينت_ينستال_كوليكتور": "spotinst_agent.install_collector",
    "سبوتينست_اجينت_ينستال_وركير": "spotinst_agent.install_worker",
    "سبوتينست_اجينت_ينستال_ينيتياتور": "spotinst_agent.install_initiator",
}

SPOTINST_AGENT_CONSTS = {
}

IMPORT_MODULES = ['spotinst_agent', 'spotinst_agent.agent', 'spotinst_agent.agentinit', 'spotinst_agent.basemodule', 'spotinst_agent.scheduler', 'spotinst_agent.taskmanager', 'spotinst_agent.utils']
IMPORT_CHECK = r"(?<![\w.])(?:spotinst_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPOTINST_AGENT_HELP = [
    "# spotinst_agent - مكتبة spotinst_agent للغة APL",
]

_SPOTINST_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spotinst_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPOTINST_AGENT_CONSTS:
        return SPOTINST_AGENT_CONSTS[word]
    if word in SPOTINST_AGENT_FUNCS:
        return SPOTINST_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPOTINST_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPOTINST_AGENT_TOKEN.sub(_spotinst_agent_replace, text)

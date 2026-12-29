Last updated: 2026-12-14

# مكتبة spotinst_agent للغة APL

مكتبة spotinst_agent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spotinst_agent`.

## التثبيت

```
عمار مكتبة تحميل spotinst_agent
```

أو من داخل مشروعك:

```apl
استورد spotinst_agent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spotinst_agent`، فلازم تكون متسطبة:

```
pip install spotinst-agent-2
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 101، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبوتينست_اجينت_إنشاء_اجينت_لوكال_فولديرس` | `spotinst_agent.create_agent_local_folders` | دالة |
| `سبوتينست_اجينت_إنشاء_كريدس_ملف` | `spotinst_agent.create_creds_file` | دالة |
| `سبوتينست_اجينت_اجينت_جلب_كلاود_بروفيدير` | `spotinst_agent.agent.get_cloud_provider` | دالة |
| `سبوتينست_اجينت_اجينت_شغّل_اجينت` | `spotinst_agent.agent.run_agent` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_ازور_بول_يد_اند_نود_يد` | `spotinst_agent.agentinit.getAzurePoolIdAndNodeId` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_ازور_سبوت_ينستانك_ديتيلس` | `spotinst_agent.agentinit.getAzureSpotInstanceDetails` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_ازور_ينستانك_ديتيلس` | `spotinst_agent.agentinit.getAzureInstanceDetails` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_ازور_ينستانك_يد` | `spotinst_agent.agentinit.getAzureInstanceId` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_اوس_ينستانك_ديتيلس` | `spotinst_agent.agentinit.getAwsInstanceDetails` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_اوس_ينستانك_يد` | `spotinst_agent.agentinit.getAwsInstanceId` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_جكب_ينستانك_ديتيلس` | `spotinst_agent.agentinit.getGcpInstanceDetails` | دالة |
| `سبوتينست_اجينت_اجينتينيت_جلب_جكب_ينستانك_ميتاداتا` | `spotinst_agent.agentinit.getGcpInstanceMetadata` | دالة |
| `سبوتينست_اجينت_اجينتينيت_ينيت_كونفيجوراتيون` | `spotinst_agent.agentinit.init__configuration` | دالة |
| `سبوتينست_اجينت_اكتب_كريدس_مسار` | `spotinst_agent.write_creds_path` | دالة |
| `سبوتينست_اجينت_بارس_ارجومينتس` | `spotinst_agent.parse_arguments` | دالة |
| `سبوتينست_اجينت_باسيمودول_مودول` | `spotinst_agent.basemodule.Module` | دالة |
| `سبوتينست_اجينت_باسيمودول_مودول_جلب_ستشيدول` | `spotinst_agent.basemodule.Module.get_schedule` | دالة |
| `سبوتينست_اجينت_باسيمودول_مودول_جلب_ينابل` | `spotinst_agent.basemodule.Module.get_enable` | دالة |
| `سبوتينست_اجينت_باسيمودول_مودول_حمّل_سبلي` | `spotinst_agent.basemodule.Module.load_splay` | دالة |
| `سبوتينست_اجينت_باسيمودول_مودول_حمّل_ينتيرفال` | `spotinst_agent.basemodule.Module.load_interval` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير` | `spotinst_agent.taskmanager.TaskManager` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_إيقاف` | `spotinst_agent.taskmanager.TaskManager.stop` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_بدء` | `spotinst_agent.taskmanager.TaskManager.start` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_حمّل_مودوليس` | `spotinst_agent.taskmanager.TaskManager.load_modules` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_ستشيدول_مودول` | `spotinst_agent.taskmanager.TaskManager.schedule_module` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_ستشيدول_ينيتياتور_مودول` | `spotinst_agent.taskmanager.TaskManager.schedule_initiator_module` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_مينلوب` | `spotinst_agent.taskmanager.TaskManager.mainloop` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_تاسك_ماناجير_ينيت_مودول` | `spotinst_agent.taskmanager.TaskManager.init_module` | دالة |
| `سبوتينست_اجينت_تاسكماناجير_هل_مودول` | `spotinst_agent.taskmanager.isModule` | دالة |
| `سبوتينست_اجينت_جلب_كوليكتور_فيليس` | `spotinst_agent.get_collector_files` | دالة |
| `سبوتينست_اجينت_جلب_وركير_فيليس` | `spotinst_agent.get_worker_files` | دالة |
| `سبوتينست_اجينت_جلب_ينيتياتور_فيليس` | `spotinst_agent.get_initiator_files` | دالة |
| `سبوتينست_اجينت_ستشيدولير_تاسك` | `spotinst_agent.scheduler.Task` | دالة |
| `سبوتينست_اجينت_ستشيدولير_تاسك_ريستشيدول` | `spotinst_agent.scheduler.Task.reschedule` | دالة |
| `سبوتينست_اجينت_ستشيدولير_تاسك_هاندل_استثناء` | `spotinst_agent.scheduler.Task.handle_exception` | دالة |
| `سبوتينست_اجينت_ستشيدولير_تاسك_يكسيكوت` | `spotinst_agent.scheduler.Task.execute` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_تاسك_ميكسين` | `spotinst_agent.scheduler.ThreadedTaskMixin` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_تاسك_ميكسين_ثريديدكال` | `spotinst_agent.scheduler.ThreadedTaskMixin.threadedcall` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_ستشيدولير` | `spotinst_agent.scheduler.ThreadedScheduler` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_ستشيدولير_إيقاف` | `spotinst_agent.scheduler.ThreadedScheduler.stop` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_ستشيدولير_بدء` | `spotinst_agent.scheduler.ThreadedScheduler.start` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_سينجل_تاسك` | `spotinst_agent.scheduler.ThreadedSingleTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_مونثدي_تاسك` | `spotinst_agent.scheduler.ThreadedMonthdayTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_ويكدي_تاسك` | `spotinst_agent.scheduler.ThreadedWeekdayTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ثريديد_ينتيرفال_تاسك` | `spotinst_agent.scheduler.ThreadedIntervalTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير` | `spotinst_agent.scheduler.Scheduler` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_أضف_ديتيم_تاسك` | `spotinst_agent.scheduler.Scheduler.add_daytime_task` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_أضف_سينجل_تاسك` | `spotinst_agent.scheduler.Scheduler.add_single_task` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_أضف_ينتيرفال_تاسك` | `spotinst_agent.scheduler.Scheduler.add_interval_task` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_إيقاف` | `spotinst_agent.scheduler.Scheduler.stop` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_بدء` | `spotinst_agent.scheduler.Scheduler.start` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_ستشيدول_تاسك` | `spotinst_agent.scheduler.Scheduler.schedule_task` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_ستشيدول_تاسك_ابس` | `spotinst_agent.scheduler.Scheduler.schedule_task_abs` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_كانسيل` | `spotinst_agent.scheduler.Scheduler.cancel` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ستشيدولير_نوت_رونينج` | `spotinst_agent.scheduler.SchedulerNotRunning` | دالة |
| `سبوتينست_اجينت_ستشيدولير_سينجل_تاسك` | `spotinst_agent.scheduler.SingleTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_سينجل_تاسك_ريستشيدول` | `spotinst_agent.scheduler.SingleTask.reschedule` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_تاسك_ميكسين` | `spotinst_agent.scheduler.ForkedTaskMixin` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير` | `spotinst_agent.scheduler.ForkedScheduler` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير_إيقاف` | `spotinst_agent.scheduler.ForkedScheduler.stop` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير_بدء` | `spotinst_agent.scheduler.ForkedScheduler.start` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_ستشيدولير_سيجنالهاندلير` | `spotinst_agent.scheduler.ForkedScheduler.signalhandler` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_سينجل_تاسك` | `spotinst_agent.scheduler.ForkedSingleTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_مونثدي_تاسك` | `spotinst_agent.scheduler.ForkedMonthdayTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_ويكدي_تاسك` | `spotinst_agent.scheduler.ForkedWeekdayTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_فوركيد_ينتيرفال_تاسك` | `spotinst_agent.scheduler.ForkedIntervalTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_مونثدي_تاسك` | `spotinst_agent.scheduler.MonthdayTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_مونثدي_تاسك_يكسيكوت` | `spotinst_agent.scheduler.MonthdayTask.execute` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ميثود` | `spotinst_agent.scheduler.method` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ويكدي_تاسك` | `spotinst_agent.scheduler.WeekdayTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ويكدي_تاسك_يكسيكوت` | `spotinst_agent.scheduler.WeekdayTask.execute` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ينتيرفال_تاسك` | `spotinst_agent.scheduler.IntervalTask` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ينتيرفال_تاسك_ريستشيدول` | `spotinst_agent.scheduler.IntervalTask.reschedule` | دالة |
| `سبوتينست_اجينت_ستشيدولير_ينتيرفال_تاسك_يكسيكوت` | `spotinst_agent.scheduler.IntervalTask.execute` | دالة |
| `سبوتينست_اجينت_ستشيدولير_يوم_تاسك_ريستشيدولير` | `spotinst_agent.scheduler.DayTaskRescheduler` | دالة |
| `سبوتينست_اجينت_ستشيدولير_يوم_تاسك_ريستشيدولير_جلب_ستشيدول_وقت` | `spotinst_agent.scheduler.DayTaskRescheduler.get_schedule_time` | دالة |
| `سبوتينست_اجينت_ستشيدولير_يوم_تاسك_ريستشيدولير_ريستشيدول` | `spotinst_agent.scheduler.DayTaskRescheduler.reschedule` | دالة |
| `سبوتينست_اجينت_مين` | `spotinst_agent.main` | دالة |
| `سبوتينست_اجينت_هاندل_أساس_مودوليس` | `spotinst_agent.handle_base_modules` | دالة |
| `سبوتينست_اجينت_هاندل_اجينت_مسار` | `spotinst_agent.handle_agent_path` | دالة |
| `سبوتينست_اجينت_هاندل_بريريكويسيتيس` | `spotinst_agent.handle_prerequisites` | دالة |
| `سبوتينست_اجينت_هاندل_كريدينتيالس` | `spotinst_agent.handle_credentials` | دالة |
| `سبوتينست_اجينت_هاندل_كلاود_بروفيدير` | `spotinst_agent.handle_cloud_provider` | دالة |
| `سبوتينست_اجينت_هاندل_يمل_ملف` | `spotinst_agent.handle_yml_file` | دالة |
| `سبوتينست_اجينت_وتيلس_بارس_يمل` | `spotinst_agent.utils.parse_yml` | دالة |
| `سبوتينست_اجينت_وتيلس_جلب_ازور_ميتاداتا` | `spotinst_agent.utils.get_azure_metadata` | دالة |
| `سبوتينست_اجينت_وتيلس_جلب_جكب_ميتاداتا` | `spotinst_agent.utils.get_gcp_metadata` | دالة |
| `سبوتينست_اجينت_وتيلس_حمّل_كلاس_فروم_اسم` | `spotinst_agent.utils.load_class_from_name` | دالة |
| `سبوتينست_اجينت_وتيلس_ريتريف_كريدس` | `spotinst_agent.utils.retrieve_creds` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_اقرأ_سيمبل_ورل` | `spotinst_agent.utils.safe_read_simple_url` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_بوت_سيمبل_ورل` | `spotinst_agent.utils.safe_put_simple_url` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_بوت_ورل` | `spotinst_agent.utils.safe_put_url` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_بوست_ورل` | `spotinst_agent.utils.safe_post_url` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_جلب_جسون` | `spotinst_agent.utils.safe_get_json` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_جلب_سيمبل_ورل` | `spotinst_agent.utils.safe_get_simple_url` | دالة |
| `سبوتينست_اجينت_وتيلس_ساف_جلب_ورل` | `spotinst_agent.utils.safe_get_url` | دالة |
| `سبوتينست_اجينت_وتيلس_سافيجيت` | `spotinst_agent.utils.safeget` | دالة |
| `سبوتينست_اجينت_ينستال_اند_ينيت_اجينت` | `spotinst_agent.install_and_init_agent` | دالة |
| `سبوتينست_اجينت_ينستال_كوليكتور` | `spotinst_agent.install_collector` | دالة |
| `سبوتينست_اجينت_ينستال_وركير` | `spotinst_agent.install_worker` | دالة |
| `سبوتينست_اجينت_ينستال_ينيتياتور` | `spotinst_agent.install_initiator` | دالة |

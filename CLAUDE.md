# Python 代码实现规范（Claude Code 适配）
### 基础编码规范
1.  编码格式：UTF-8，缩进使用 4 个空格，避免制表符，确保代码可读性。
2.  注释要求：类、方法需添加文档字符串（docstring），说明功能、参数、返回值；关键逻辑添加单行注释，解释设计思路。
3.  命名规范：类名使用 PascalCase（如 PlanModeLifecycleManager），方法名、变量名使用 snake_case（如 enter_plan_mode），工具类名保持原有命名（EnterPlanModeTool、ExitPlanModeTool）。
from .sandbox import SandboxManager, SandboxConfig
from .tools.bash import   BashTool
config=SandboxConfig(enabled=True, auto_allow_bash=True, allow_unsandboxed=False)
sandbox_mgr = SandboxManager(config=config)
#print (sandbox_mgr._config.enabled)
 
tool=BashTool(sandbox_manager=sandbox_mgr) 
#result = tool.execute("dir", dangerously_disable_sandbox=True)
command="dir"
actual_command = tool._sandbox.wrap(command)
print (actual_command)
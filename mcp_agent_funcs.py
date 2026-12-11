"""مولّد تلقائياً — مكتبة mcp_agent لـ APL.

مكتبة mcp_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_AGENT_FUNCS = {
    "مكب_اجينت_كلي_تيرمينال_ابليكاتيون": "mcp_agent.cli.terminal.Application",
    "مكب_اجينت_كلي_تيرمينال_ابليكاتيون_ستاتوس": "mcp_agent.cli.terminal.Application.status",
    "مكب_اجينت_كلي_تيرمينال_ابليكاتيون_سجل": "mcp_agent.cli.terminal.Application.log",
    "مكب_اجينت_كلي_مين_مين": "mcp_agent.cli.main.main",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_اوث_إعداد": "mcp_agent.mcp_server_registry.AuthConfig",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_إعداد": "mcp_agent.mcp_server_registry.ServerConfig",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري": "mcp_agent.mcp_server_registry.ServerRegistry",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري_أغلق_سيسيون": "mcp_agent.mcp_server_registry.ServerRegistry.close_session",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري_حمّل_ريجيستري": "mcp_agent.mcp_server_registry.ServerRegistry.load_registry",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري_ريجيستير_ينيت_هوك": "mcp_agent.mcp_server_registry.ServerRegistry.register_init_hook",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري_يكسيكوت_ينيت_هوك": "mcp_agent.mcp_server_registry.ServerRegistry.execute_init_hook",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري_ينيتياليز": "mcp_agent.mcp_server_registry.ServerRegistry.initialize",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_سيرفير_ريجيستري_ينيتياليز_سيرفير": "mcp_agent.mcp_server_registry.ServerRegistry.initialize_server",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_كلوسابل_كلينت_سيسيون": "mcp_agent.mcp_server_registry.ClosableClientSession",
    "مكب_اجينت_مكب_سيرفير_ريجيستري_كلوسابل_كلينت_سيسيون_أغلق": "mcp_agent.mcp_server_registry.ClosableClientSession.close",
}

MCP_AGENT_CONSTS = {
}

IMPORT_MODULES = ['mcp_agent', 'mcp_agent.cli.main', 'mcp_agent.cli.terminal', 'mcp_agent.mcp_server_registry']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_AGENT_HELP = [
    "# mcp_agent - مكتبة mcp_agent للغة APL",
]

_MCP_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_AGENT_CONSTS:
        return MCP_AGENT_CONSTS[word]
    if word in MCP_AGENT_FUNCS:
        return MCP_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_AGENT_TOKEN.sub(_mcp_agent_replace, text)

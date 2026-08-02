 CREATE TABLE sessions (
    id TEXT PRIMARY KEY,
    created_at TIMESTAMP,
    metadata JSON -- client type , user prefs, active
 );

 CREATE TABLE messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT REFRENCES sessions(id),
    role TEXT, -- user / assistant / tool
    context TEXT,
    tool_calls JSON,
    created_at TIMESTAMP
 );

 CREATE TABLE memory_facts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT,
    fact TEXT, -- summarized, presistent fact(Claude-memory analog)
    scope TEXT, -- 'session' / 'global'
    created_at TIMESTAMP
 );

 
import { DatabaseSync } from 'node:sqlite'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const reset = "\x1b[0m";
const green = "\x1b[32m";
const dim = "\x1b[2m";
const strike = "\x1b[9m";
const yellow = "\x1b[33m";

const DATABASE_PATH = path.join(path.dirname(fileURLToPath(import.meta.url)), "memory.sqlite")

function _connect(path: string = DATABASE_PATH): DatabaseSync {
    const conn = new DatabaseSync(path);
    conn.execute("PRAGMA journal_mode=WAL");
    conn.execute("PRAGMA busy_timeout=5000");
    return conn;
}

function reset_database(path: string = DATABASE_PATH) {

    using conn = _connect(path);
    conn.exec("DROP TABLE IF EXISTS todos");
    conn.exec("PRAGMA wal_checkpoint(TRUNCATE)");
    conn.exec(`
        CREATE TABLE todos (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            PARENT_ID INTEGER,
            TASK TEXT NOT NULL,
            STATUS TEXT NOT NULL DEFAULT 'pending',
            RESULT TEXT NOT NULL DEFAULT ''
        )`);
}

function add_task(task: string, path: string = DATABASE_PATH): number {
    using conn = _connect(path);
    const cursor = conn.prepare("INSERT INTO todos(TASK) VALUES (?)").run(task);
    return Number(cursor.lastInsertRowId);
}
    
function add_step(parent_id: number, task: string, path: string = DATABASE_PATH): number{
    using conn = _connect(path);
    const cursor = conn.prepare("INSERT INTO todos(PARENT_ID, TASK) VALUES (?, ?)").run(parent_id, task);
    return Number(cursor.lastInsertRowId);
}

function list_todos(path: string = DATABASE_PATH): any[] {   
    using conn = _connect(path);
    const rows = conn.execute("SELECT ID , PARENT_ID, TASK, STATUS, RESULT FROM todos ORDER BY ID").all();
    return rows;
}

function claim_todo(id: number, path: string = DATABASE_PATH) {
    using conn = _connect(path);
        conn.prepare("UPDATE todos SET STATUS = 'in_progress' WHERE ID = (?)").run(id);
}

function complete_todo(id: number, result: string, path: string = DATABASE_PATH) {
    using conn = _connect(path);
    conn.prepare("UPDATE todos SET STATUS = 'done', RESULT = (?) WHERE ID = (?)").run(result, id);
}

function show_board(path: string = DATABASE_PATH) {
   
    const todos = list_todos(path);
    const lines: string[] = [];
    
    for (const goal of todos.filter(task => task.PARENT_ID === null)){
        lines.push(_format(goal, "Goal", ""));
        
        for (const step of todos.filter((step) => step.PARENT_ID === goal.ID)){
            lines.push(_format(step, "Step", " "));
        }
    }
    
    if (lines.length > 0) {
        console.log(lines.join("\n"));
    }
}

function _format(todo: any, kind: string, indent: string): string{

    const label = `${indent}${kind} #${todo.ID}: ${todo.TASK}`
    
    if (todo.STATUS.toLowerCase() == "done") {
        let line = `${green}${strike}${label}${reset}`;
        
        if (todo.RESULT) {
            line += `  ${dim}${todo.RESULT}${reset}`;
        }
        
        return line
    }
    
    if( todo.STATUS.toLowerCase() == "in_progress"){
        return `${yellow}${label}${reset}`
    }
    
    return label
}

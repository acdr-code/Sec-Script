from lark import Lark

grammar = r"""
    start: statement+

    statement: func_call
             | let_stmt
             | if_stmt
             | for_stmt
             | foreach_stmt
             | while_stmt
             | function_stmt
             | return_stmt
             | shell_stmt
             | import_stmt
             | write
             | writeend
             | binary_write
             | try_stmt

    if_stmt: "if" "(" expr ")" "{" statement+ "}" else_clause?
    else_clause: "else" "{" statement+ "}"

    func_call: NAME "(" args ")"
    args: (expr ("," expr)*)?

    let_stmt: "let" NAME "be" expr

    for_stmt: "for" NAME "from" expr "to" expr "{" statement+ "}"

    while_stmt: "while" expr "{" statement+ "}"

    foreach_stmt: "for" NAME "in" NAME "{" statement+ "}"

    function_stmt: "function" NAME "(" params ")" "{" statement+ "}"
    params: (NAME ("," NAME)*)?

    return_stmt: "give" expr

    import_stmt: "include" ESCAPED_STRING

    try_stmt: "try" "{" statement+ "}" except_clause+
    except_clause: "except" NAME "{" statement+ "}"

    write: "write" expr "to" expr

    writeend: "writeend" expr "to" expr

    COMMENT: /\/\/[^\n]*/

    dict: "{" (pair (";" pair)*)? ";"? "}"
    pair: NAME ":" expr

    ?expr: comparison
         | atom
         | list
         | math_ing
         | connect_ing
         | dict

    list: "[" (expr ("," expr)*)? "]"

    index_access: NAME "[" expr "]"

    scan_stmt: "scan" expr "ports" expr "::" expr "delay" expr

    webindex_stmt: "find" expr "in" expr

    sniffing_stmt: "sniff" "::"  "iface" expr "count" expr "filter" expr "delay" expr

    shell_stmt: "sshConnect" expr "password" expr "on" "port" expr "{" statement+ "}"
    run_ing: "run" expr

    check_cert: "checkCert" expr "timeout" expr

    comparison: atom COMP_OP atom
    math_ing: atom MATH_OP atom
    connect_ing: atom CONNECT_OP atom

    read: "read" expr

    readlines: "readlines" expr

    binary_read: "readBinary" expr

    binary_write: "writeBinary" expr "to" expr

    exists: "exists" expr

    dns: "dns" expr "record" expr

    arpscan: "arpscan" expr "iface" expr "timeout" expr

    banner_grab: "grab" expr "port" expr "timeout" expr

    atom: INT_NUMBER
        | FLOAT_NUMBER
        | ESCAPED_STRING
        | TRUE
        | FALSE
        | NAME
        | index_access
        | func_call
        | scan_stmt
        | webindex_stmt
        | sniffing_stmt
        | run_ing
        | read
        | readlines
        | binary_read
        | exists
        | dns
        | check_cert
        | arpscan
        | banner_grab

    COMP_OP: "==" | "!=" | "<" | ">" | "<=" | ">="
    MATH_OP: "+" | "-" | "/" | "*"
    CONNECT_OP: "&"
    TRUE: "true"
    FALSE: "false"

    %import common.CNAME -> NAME
    %import common.INT -> INT_NUMBER
    %import common.FLOAT -> FLOAT_NUMBER
    %import common.ESCAPED_STRING
    %import common.WS
    %ignore WS
    %ignore COMMENT
"""

parser = Lark(grammar, start="start", parser="lalr", propagate_positions=True) 
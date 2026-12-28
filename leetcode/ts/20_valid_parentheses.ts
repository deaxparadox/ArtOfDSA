export function isValid(s: string): boolean {
    const sLen = s.length;
    if (sLen < 1 || sLen > 10 ** 4) {
        return false;
    }
    if (sLen % 2 != 0) {
        return false;
    }
    const symRecord: Record<string, string> = {
        "{": "}",
        "[": "]",
        "(": ")"
    }
    const lifo: string[] = [];
    const open: string = "([{";
    const close: string = ")]}";
    let balance: number = 0;
    for (let i=0; i<sLen; i++) {
        if (open.includes(s[i])) {
            lifo.push(s[i])
            balance += 1
        }
        if (close.includes(s[i])) {
            if (balance === 0) {
                return false
            }
            if (s[i] != symRecord[lifo.pop()!]) {
                return false
            }
            balance -= 1
        }
    }

    if (balance !== 0) {
        return false
    }

    return true;
};

function main() {
    console.log('doing valid parentheses')
}

if (import.meta.main) {
    main()
}

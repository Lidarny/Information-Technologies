def old_keyboard(n):
    n = n.lower()
    n = list(n)
    sms = []
    for x in n:

        if x == 'a':
            sms.append('2')
        if x == 'b':
            sms.append('22')
        if x == 'c':
            sms.append('222')
        if x == 'd':
            sms.append('3')
        if x == 'e':
            sms.append('33')
        if x == 'f':
            sms.append('333')
        if x == 'g':
            sms.append('4')
        if x == 'h':
            sms.append('44')
        if x == 'i':
            sms.append('444')
        if x == 'j':
            sms.append('5')
        if x == 'k':
            sms.append('55')
        if x == 'l':
            sms.append('555')
        if x == 'm':
            sms.append('6')
        if x == 'n':
            sms.append('66')
        if x == 'o':
            sms.append('666')
        if x == 'p':
            sms.append('7')
        if x == 'q':
            sms.append('77')
        if x == 'r':
            sms.append('777')
        if x == 's':
            sms.append('7777')
        if x == 't':
            sms.append('8')
        if x == 'u':
            sms.append('88')
        if x == 'v':
            sms.append('888')
        if x == 'w':
            sms.append('9')
        if x == 'x':
            sms.append('99')
        if x == 'y':
            sms.append('999')
        if x == 'z':
            sms.append('9999')
        if x == ' ':
            sms.append('0')
    return list(map(int, sms))

print(old_keyboard(input("Введите сообщение: ")))
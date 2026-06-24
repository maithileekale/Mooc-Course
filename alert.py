def check_alert(level):

    if level >= 80:
        return "🔴 Bin Full - Immediate Collection Required"

    elif level >= 60:
        return "🟡 Bin Nearly Full"

    else:
        return "🟢 Bin Status Normal"
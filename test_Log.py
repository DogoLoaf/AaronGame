from rpg_model import MessageLog

Log = MessageLog(3)
for Letter in "ABCDE":
    Log.Add(Letter)
print(Log.GetRecent(2))
print(Log.GetRecent(5))
bill=3000
individuals=3
names=["abebe","kebede","debebe"]
def splitbill(bill, individuals, tip_rate=0.10):
    tip=bill*tip_rate/100
    totalBill=bill+tip
    forEach=totalBill/individuals
    return forEach

pay=splitbill(bill, individuals, tip_rate=0.10)
for individuals in names:
    print(individuals, "contribute" , pay ,"to the bill")
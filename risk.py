def calculate_risk(amount,country,merchant):
    score=0
    if amount>1000: score+=40
    if amount>5000: score+=30
    if country!='SK': score+=20
    if merchant.lower()=='electronics': score+=15
    status='SAFE'
    if score>=70: status='REVIEW'
    elif score>=40: status='WATCH'
    return score,status

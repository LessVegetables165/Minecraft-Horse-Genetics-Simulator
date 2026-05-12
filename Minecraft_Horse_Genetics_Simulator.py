prob_list = [[-0.5,1/8],[-1/6,3/8],[1/6,3/8],[0.5,1/8]]
list = []

v_min = 4.856625
v_max = 14.57
v_maternal= 14.491
v_paternal=14.527
def calc():
    for value in prob_list:
        base = (abs(v_paternal-v_maternal) + (v_max - v_min) * 0.3) * value[0] + (v_maternal + v_paternal) / 2
        if base > v_max:
            base = 2 * v_max - base
        if base < v_min:
            base = 2 * v_min - base
        list.append([base,value[1]])
    return list

for i in calc():
    print(i)


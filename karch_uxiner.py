def karch_uxiner(gagatneri_qanak, kaper, skizb):
    heravorutyunner = [float("inf")] * gagatneri_qanak
    heravorutyunner[skizb] = 0

    for _ in range(gagatneri_qanak - 1):
        popoxutyun_ka = False
        for skzbnaket, verjnaket, arjeq in kaper:
            nor_heravorutyun = heravorutyunner[skzbnaket] + arjeq
            if nor_heravorutyun < heravorutyunner[verjnaket]:
                heravorutyunner[verjnaket] = nor_heravorutyun
                popoxutyun_ka = True
        if not popoxutyun_ka:
            break

    for skzbnaket, verjnaket, arjeq in kaper:
        if heravorutyunner[skzbnaket] + arjeq < heravorutyunner[verjnaket]:
            return "Bacasakan"

    return heravorutyunner

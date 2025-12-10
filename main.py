# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


#def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    #print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
#if __name__ == '__main__':
    #print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
import re

import PySimpleGUI as sg
#import eq as eq
import bcegjj.shell.console.main as hx
import chemparse as c1
sg.theme('SystemDefaultForReal')   # Add a touch of color
# All the stuff inside your window.
layout = [[sg.Text('化学式输入范例：Fe+O2=Fe3O4')],
          [sg.Text('请填写化学式:'), sg.InputText()],
          [sg.Text('配平后化学式:'), sg.InputText(key='-ChemicalFormula-')],
          [sg.Text('相对原子质量:'), sg.InputText(key='-TotalWeight-')],
          [sg.Text('原子质量比值:'), sg.InputText(key='-WeightRatio-')],
          [sg.Text('空气燃烧比值:'), sg.InputText(key='-AirRatio-')],
          [sg.Button('计算'), sg.Button('退出')]]
# Create the Window
window = sg.Window('burnRatio by 想去户外过家家', layout, icon=b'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')
# Event Loop to process "events" and get the "values" of the inputs

chemAllList={'H': [1,'氢',1],'He': [2,'氦',4],'Li': [3,'锂',7],'Be': [4,'铍',9],'B': [5,'硼',11],'C': [6,'碳',12],'N': [7,'氮',14],'O': [8,'氧',16],'F': [9,'氟',19],'Ne': [10,'氖',20],'Na': [11,'钠',23],'Mg': [12,'镁',24],\
             'Al': [13,'铝',27],'Si': [14,'硅',28],'P': [15,'磷',31],'S': [16,'硫',32],'Cl': [17,'氯',35.5],'Ar': [18,'氩',40],'K': [19,'钾',39],'Ca': [20,'钙',40],'Fe': [26,'铁',56],'Cu': [29,'铜',64],'Zn': [30,'锌',65],\
             'Ag': [47,'银',108],'I': [53,'碘',127],'Pt': [78,'铂',195],'Au': [79,'金',197],'Hg': [80,'汞',201]}

def division(text, rePattern):
    # 需要拆分的字符串
    result = re.split(rePattern, text)
    return result


def chem(text):
    return c1.parse_formula(text)


def batchProduction(c, rePattern):
    return division(c, rePattern)


# 提取配平数
def reExtractNumber(text):
    data = re.findall(r"^(\d*)(\w.*)$", text)
    return data


#字典整理
def dcitArrange(d):
    l = []
    for k,v in d.items():
        l.append([k, v])
    return l

#整理全部数据
def loopSplitDict(clist):
    alist = []
    if isinstance(clist, list):
        for i in clist:
            i1 = reExtractNumber(i.strip())
            # 直接给与元组
            res = chem(i1[0][1])
            dcit = {i1[0][1]:[i1[0][0],i1[0][1],dcitArrange(res)]}
            alist.append(dcit)
    else:
        clist1 = reExtractNumber(clist.strip())
        # 直接给与元组
        res = chem(clist1[0][1])
        dcit = {clist1[0][1]:[clist1[0][0],clist1[0][1],dcitArrange(res)]}
        alist.append(dcit)
    return alist


#计算质量
def countSize(list):
    alist = list
    #print(alist)
    for i in range(len(list)):
        for name, data in list[i].items():
            totalNum = 0
            for j in range(len(list[i][name][2])):
                for k, v in chemAllList.items():
                    if list[i][name][2][j][0] == k:
                    # print(list[i][name][2][j],i,name,j)
                        num = v[2]*alist[i][name][2][j][1]
                        totalNum+=num
                        alist[i][name][2][j].append(num)
            alist[i][name].append(totalNum)
            if alist[i][name][0]:
                # len(alist[i][name][0]) ==0 判断是否有前缀，前缀为乘关系
                alist[i][name].append(int(alist[i][name][0]) * totalNum)
            else:
                alist[i][name].append(totalNum)
    return alist

#恢复等式
def equationRecovery(list):
    text = ""
    for i in range(len(list)):
        for k,v in list[i].items():
            if i == len(list)-1:
                text+=str(int(v[4]))
            else:
                text+=str(int(v[4]))+"+"
    return text

#恢复等式计算总和
def equationRecoveryTotalMass(list,isO2):
    j = 0
    for i in range(len(list)):
        for k,v in list[i].items():
            j+=v[4]
    return j


#寻找氧气并
def seekO2(list):
    for i in range(len(list)):
        for k,v in list[i].items():
            if k=="O2":
                return True
    return False


#计算空燃比
def air_fuelRatio(list):
    o = 0
    other = 0
    if seekO2(list):
        for i in range(len(list)):
            for k, v in list[i].items():
                if k == "O2":
                    o = v[4]
                else:
                    other += v[4]
            # 存在氧气计算空燃比
        return "%d/%d:%f" % (o/0.232, other, (o/0.232)/other)
    else:
        return ""


while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED or event == '退出': # if user closes window or clicks cancel
        break
    if event == '计算':
        res = {}
        #进行配平
        chemicalRatio = hx.balancing(values[0])
        if chemicalRatio.find('=')!=-1:
            window['-ChemicalFormula-'].update(chemicalRatio)
            # 拆分不等式左右
            cList = division(chemicalRatio, '=')
            res['l'] = cList[0]
            res['r'] = cList[1]
            # 单侧拆分
            res['lList'] = batchProduction(res['l'], r'\+')
            res['rList'] = batchProduction(res['r'], r'\+')
            # 摒弃配平
            res['lRes'] = loopSplitDict(res['lList'])
            res['rRes'] = loopSplitDict(res['rList'])
            res['lFinalResult'] = countSize(res['lRes'])
            res['rFinalResult'] = countSize(res['rRes'])
            print(res['lFinalResult'],res['rFinalResult'])
            window['-TotalWeight-'].update("%s=%s" % (equationRecovery(res['lFinalResult']),equationRecovery(res['rFinalResult'])))
            window['-WeightRatio-'].update("%d/%d" % (equationRecoveryTotalMass(res['lFinalResult'],False),equationRecoveryTotalMass(res['rFinalResult'],False)))
            window['-AirRatio-'].update(air_fuelRatio(res['lFinalResult']))

            #countSize(res['lRes'])
        else:
            window['-ChemicalFormula-'].update(list(chemicalRatio)[0])


window.close()












#chemlist_Sy={'H': [1,'氢',1],'He': [2,'氦',4],'Li': [3,'锂',7],'Be': [4,'铍',9],'B': [5,'硼',11],'C': [6,'碳',12],'N': [7,'氮',14],'O': [8,'氧',16],'F': [9,'氟',19],'Ne': [10,'氖',20],'Na': [11,'钠',23],'Mg': [12,'镁',24],\
#             'Al': [13,'铝',27],'Si': [14,'硅',28],'P': [15,'磷',31],'S': [16,'硫',32],'Cl': [17,'氯',35.5],'Ar': [18,'氩',40],'K': [19,'钾',39],'Ca': [20,'钙',40],'Fe': [26,'铁',56],'Cu': [29,'铜',64],'Zn': [30,'锌',65],\
#             'Ag': [47,'银',108],'I': [53,'碘',127],'Pt': [78,'铂',195],'Au': [79,'金',197],'Hg': [80,'汞',201]}
#chemlist_Nu={1: ['氢','H',1],2: ['氦','He',4],3: ['锂','Li',7],4: ['铍','Be',9],5: ['硼','B',11],6: ['碳','C',12],7: ['氮','N',14],8: ['氧','O',16],9: ['氟','F',19],10: ['氖','Ne',20],11: ['钠','Na',23],12: ['镁','Mg',24],13: ['铝','Al',27],14: ['硅','Si',28],15: ['磷','P',31],16: ['硫','S',32],\
#    17: ['氯','Cl',35.5],18: ['氩','Ar',40],19: ['钾','K',39],20: ['钙','Ca',40],26: ['铁','Fe',56],29: ['铜','Cu',64],30: ['锌','Zn',65],47: ['银','Ag',108],53: ['碘','I',127],78: ['铂','Pt',195],79: ['金','Au',197],80: ['汞','Hg',201]}
#chemlist_Na={'氢': [1,'H',1],'氦': [2,'He',4],'锂': [3,'Li',7],'铍': [4,'Be',9],'硼': [5,'B',11],'碳': [6,'C',12],'氮': [7,'N',14],'氧': [8,'O',16],'氟': [9,'F',19],'氖': [10,'Ne',20],'钠': [11,'Na',23],'镁': [12,'Mg',24],'铝': [13,'Al',27],'硅': [14,'Si',28],'磷': [15,'P',31],'硫': [16,'S',32],\
#    '氯': [17,'Cl',35.5],'氩': [18,'Ar',40],'钾': [19,'K',39],'钙': [20,'Ca',40],'铁': [26,'Fe',56],'铜': [29,'Cu',64],'锌': [30,'Zn',65],'银': [47,'Ag',108],'碘': [53,'I',127],'铂': [78,'Pt',195],'金': [79,'Au',197],'汞': [80,'Hg',201]}
#chemlist_Ra={1: ['氢','H',1],4: ['氦','He',2],7: ['锂','Li',3],9: ['铍','Be',4],11: ['硼','B',5],12: ['碳','C',6],14: ['氮','N',7],16: ['氧','O',8],19: ['氟','F',9],20: ['氖','Ne',10],23: ['钠','Na',11],24: ['镁','Mg',12],27: ['铝','Al',13],28: ['硅','Si',14],31: ['磷','P',15],32: ['硫','S',16],\
#    35: ['氯','Cl',17],40: ['钙','Ca',20],39: ['钾','K',19],56: ['铁','Fe',26],64: ['铜','Cu',29],65: ['锌','Zn',30],108: ['银','Ag',47],127: ['碘','I',53],195: ['铂','Pt',78],197: ['金','Au',79],201: ['汞','Hg',80]}
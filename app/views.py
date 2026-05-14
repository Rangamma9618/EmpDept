from django.shortcuts import render
from app.models import *
from django.http import HttpResponse
from django.db.models import Q
from django.db.models import Avg,Min,Max,Sum,Count,Prefetch,F
from django.db.models.functions import Length

# Create your views here.
def insert_dept(request):
    dept_no=int(input('enter deptno'))
    dept_name=input('enter deptname')
    dept_loc=input('enter deptloc')
    TDO=Dept.objects.get_or_create(deptno=dept_no,dname=dept_name,loc=dept_loc)
    if TDO[1]:
        return HttpResponse('obj is created')
    else:
        return HttpResponse('obj is already exist')
    
def insert_emp(request):
    dno=int(input('enter deptno'))
    LDO=Dept.objects.filter(deptno=dno)
    if LDO:
        DO=LDO[0]
        emno=int(input('enter empno'))
        en=input('enter employee name')
        sl=int(input('enter emp sal'))
        jb=input('enter emp job')
        hd=input('enter emp hiredate')
        cm=input('enter emp comm')
        if cm:
            cm=int(cm)
        else:
            cm=None
        mgrno=input('enter mgr')
        if mgrno:
            LMO=Emp.objects.filter(empno=int(mgrno))
            if LMO:
                MO=LMO[0]
            else:
                MO=None
        else:
            MO=None
        EO=Emp.objects.get_or_create(empno=emno,ename=en,sal=sl,job=jb,hiredate=hd,comm=cm,mgr=MO,deptno=DO)
        if EO[1]:
            return HttpResponse('object is created')
        else:
            return HttpResponse('object is already exist')
    else:
        print('there is no obj in dept')




def EmpToDept(request):
    #QSLEDO=Emp.objects.select_related('deptno').all()
    #QSLEDO=Emp.objects.select_related('deptno').filter(sal__gt=2000) #child table data
    #QSLEDO=Emp.objects.select_related('deptno').filter(deptno__dname='operations') #parent table data
    QSLEDO=Emp.objects.select_related('deptno').filter(deptno__loc='Dallas')
# Aggregate (perform operations on entire table data)
    print(Emp.objects.aggregate(Avg('sal')))
    print(Emp.objects.aggregate(Avg('sal'))['sal__avg'])
    print(Emp.objects.aggregate(avs=Avg('sal')))
#display whose emp sal is greaterthan employees avg sal  
    avgsal=Emp.objects.aggregate(avs=Avg('sal'))['avs']
    QSLEDO=Emp.objects.select_related('deptno').filter(sal__gt=avgsal)
    QSLEDO=Emp.objects.select_related('deptno').filter(sal__lt=avgsal)
# subquery by using values
    data=Dept.objects.values('deptno').filter(dname='operations')
    print(data)
    print(data[0])
    print(data[0]['deptno'])
    print(Emp.objects.filter(deptno=data[0]['deptno']))
    
    QSLEDO=Emp.objects.select_related('deptno').annotate(loen=Length('ename')).filter(loen=5)
    print(Emp.objects.values('deptno').annotate(Avg('sal')))
    print(Emp.objects.values('deptno').annotate(Avg('sal')).filter(deptno=10))


# using F class

#whenever we want to compare two columns, use F class.In ORM we can't compare directly column's that's why we are using F class
    QSLEDO=Emp.objects.filter(comm__gt=F('sal'))





    d={'QSLEDO':QSLEDO}

    return render(request,'EmpToDept.html',d)


def empToMgr(request):
    QSLEMO=Emp.objects.select_related('mgr').all()
    QSLEMO=Emp.objects.select_related('mgr').filter(sal__gt=2000)
    QSLEMO=Emp.objects.select_related('mgr').filter(mgr__sal__gt=2000)
    d={'QSLEMO':QSLEMO}
    return render(request,'empToMgr.html',d)

def empToMgrToDeptJoin(request):
    QSLEDMO=Emp.objects.select_related('deptno','mgr').all()
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(deptno__dname='operations')
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(mgr__ename='SCOTT')
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(ename='SCOTT')
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(ename__startswith='J',ename__endswith='s')
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(Q(deptno=10)|Q(deptno=20))
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(Q(deptno__deptno=20)|Q(deptno__deptno=30))
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(Q(ename='KING')|Q(mgr__ename='SCOTT')&Q(sal__gt=1000))
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(Q(ename='SMITH')|Q(deptno__loc='New York'))
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(sal__range=(1000,2000))
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(deptno__loc__regex='^D')
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(deptno__dname__regex='s$')
    QSLEDMO=Emp.objects.select_related('deptno','mgr').filter(Q(ename__startswith='j')|Q(mgr__ename__endswith='S'))
    d={'QSLEDMO':QSLEDMO}
    return render(request,'empToMgrToDeptJoin.html',d)


def deptToEmp(request):
    #ADEO=Dept.objects.all() it causes 1+N problem
    ADEO=Dept.objects.prefetch_related('emp_set').all()
    ADEO=Dept.objects.prefetch_related('emp_set').filter(dname='sales')
    ADEO=Dept.objects.prefetch_related('emp_set').filter(dname__in=('sales','operations'))
    ADEO=Dept.objects.prefetch_related('emp_set').filter(deptno__in=(10,20))
    ADEO=Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(sal__gt=2000)))
    ADEO=Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(mgr__isnull=True)))
    ADEO=Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(comm__isnull=True))).filter(deptno=20)
    ADEO=Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(comm__isnull=False)))
    
    d={'ADEO':ADEO}
    return render(request,'deptToEmp.html',d)
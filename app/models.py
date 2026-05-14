from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno=models.IntegerField(primary_key=True)
    dname=models.CharField(unique=True)
    loc=models.CharField()

class Emp(models.Model):
    empno=models.IntegerField(primary_key=True)
    ename=models.CharField()
    job=models.CharField()
    mgr=models.ForeignKey('self',on_delete=models.SET_NULL,null=True,blank=True)
    sal=models.DecimalField(max_digits=10,decimal_places=2)
    hiredate=models.DateField(auto_now_add=True)
    comm=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    deptno=models.ForeignKey(Dept,on_delete=models.CASCADE)

class SalGrade(models.Model):
    grade=models.CharField()
    low_sal=models.DecimalField(max_digits=10,decimal_places=2)
    high_sal=models.DecimalField(max_digits=10,decimal_places=2)
from django.db import models

class Author(models.Model):
    a_name=models.CharField(max_length=15)
    a_family=models.CharField(max_length=15)
    
    def __str__(self):
        return self.a_name + ' ' + self.a_family
    
class Book(models.Model):
    title=models.CharField(max_length=15)
    author=models.ForeignKey(Author,on_delete=models.CASCADE)
    
    class Meta:
        unique_together=('title','author')
    
    def __str__(self):
        return self.title
    
class Member(models.Model):
    m_name=models.CharField(max_length=20)
    m_family=models.CharField(max_length=15)
    phone_number=models.CharField(max_length=11)
    
    def __str__(self):
        return self.m_name + ' ' + self.m_family
    
class Borrow(models.Model):
    member_name=models.ForeignKey(Member,on_delete=models.CASCADE)
    title_book=models.ForeignKey(Book,on_delete=models.CASCADE)
    borrow_date=models.DateField()
    return_date=models.DateField(null=True,blank=True)
    
    class Meta:
        unique_together=('member_name','title_book','borrow_date','return_date')
        
    def __str__(self):
        return f"{self.member_name} - {self.title_book}"
    
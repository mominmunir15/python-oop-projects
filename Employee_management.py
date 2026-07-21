class Employee:
  def __init__(self, name, emp_id, dept, salary = 0):
      self.name = name
      self.emp_id = emp_id
      self.dept = dept
      self.salary = salary 

 
   
  def display(self):
     print("Employee Name: ", self.name)
     print("Employee Id: ", self.emp_id)
     print("Employee Department: ", self.dept)
     print("Employee Salary: ", self.salary)

         


class Company:
      
    def __init__(self):
        self.emps = []

    def add_emp(self, emp):
     for a in self.emps:
      if a.emp_id == emp.emp_id:
       print("Employee with Id: ", emp.emp_id, "already exists." )
       return 
   
     self.emps.append(emp)
     print("New Employess Successfully added!")


    
    
    def display_emp(self):
     if not self.emps:
      print("No Employee found.")
      return
 
     for emp in self.emps:
      emp.display()
     print()




    def emp_search(self, emp_id):
      for emp in self.emps:
        if emp.emp_id == emp_id:
          return emp
     
      return None
    


    def update_emp(self, emp_id, dept = None, salary = None):
        
        emp = self.emp_search(emp_id)
        
        
        if emp is None:
         print("Employee with Id: ", emp_id, "does't exit.")
         return
         
      

     
        if dept is not None:
         emp.dept = dept 




        if salary is not None:
            if salary < 0:
               print("Salary cannot be negative!")
               return 
          
          
            emp.salary = salary 

    
        print("Account Updated Successfully")




    def delete_emp(self, emp_id):
     
      emp = self.emp_search(emp_id)
      if emp is None:
          print("Employee with Id ", emp_id, " does't exit")
          
          return
      

    
      self.emps.remove(emp)
      print("Employee status delteted")



    

    def increase_sal(self, emp_id, amount ):
        emp = self.emp_search(emp_id)
        if emp is None:
         print("Employee with Id: ", emp_id, "does't exit")
         return 
      
       
        if amount <= 0:
         print("Salary must be Greater than 0")
         return
      
      
        emp.salary += amount
        print("Salary has been Increased! \n" "Your new Salary is Rs: ", emp.salary)


    
    def decrease_sal(self, emp_id, amount):
      emp = self.emp_search(emp_id)
      if emp is None:
         print("Employee with Id: ", emp_id, "does't exit")
         return
      

      if amount <= 0:
         print("Salary must be greater than 0")
         return
      
      if emp.salary - amount < 0:
        print("Salary can't be negative!")
        return
       

    
      
      emp.salary -= amount
      print("Salary has been decreased! \n" "Your new Salary is Rs: ", emp.salary)
      

      
  

emplpyee = Company()

e1 = Employee("Momin", 1001, "IT", 80000)
e2 = Employee("Waleed", 1002, "Accounts", 10000) 
e3 = Employee("Shayan",1003, "HR", 980000)


emplpyee.add_emp(e1)
emplpyee.add_emp(e2)
emplpyee.add_emp(e3)



emplpyee.display_emp()



emplpyee.decrease_sal(1003, 3000)
    


      

          
  

    
      

   



  

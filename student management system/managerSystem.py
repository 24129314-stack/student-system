import i

from student import *
class StudentManagerment(object):
    def __init__(self):
        self.students_list = []

    def run(self):
        self.load_student()
        while True:

            self.show_menu()
            menu_number = int(input("Enter a number: "))
            if menu_number == 1:
                self.add_student()
            elif menu_number == 2:
                self.del_student()
            elif menu_number == 3:
                self.modify_student()
            elif menu_number == 4:
                self.search_student()
            elif menu_number == 5:
                self.show_student()
            elif menu_number == 6:
                self.save_student()
            elif menu_number == 7:
                break
    @staticmethod
    def show_menu():
        print('1.添加学员')
        print('2.增加学员')
        print('3.修改学员')
        print('4.查询学员')
        print('5.显示所有学员信息')
        print('6.保存学员信息')
        print('7.退出')

    def add_student(self):
        name=input("请输入你的姓名: ")
        gender=input('请输入你的性别')
        tel=input('请输入手机号')
        Student(name,gender,tel)
        self.students_list.append(Student)
        print(self.students_list)

    def del_student(self):
        del_name=input('请输入要删除的学员的名字')
        for i in self.students_list:
           if del_name==i.name:
             self.students_list.remove(i)

             break
        else:
            print('查无此人')




    def modify_student(self):
        modify_name=input('请输入学员的姓名')
        for i in self.students_list:
            if modify_name==i.name:
                i.name=input('请输入新姓名')
                i.gender=input('修改性别')
                i.tel=input('修改电话号码')
                print('修改姓名成功, ',f'新名字是{i.name},性别是{i.gender},新电话号是{i.tel}')
                break
        else:
            print('查无此人')


    def search_student(self):
        search_name=input=('请输入你要查询的名字')
        for i in self.students_list:
            if search_name==i.name:
                print(f'姓名是{i.name},性别是{i.gender},电话号码是{i.tel}')
                break

        else:
            print('查无此人')

    def show_student(self):
        print('姓名\t性别\t手机号')
        for i in self.students_list:
            print(f'{i.name},{i.gender},{i.tel}')


    def save_student(self):
        f=open('student_data','w')
        new_list=[i.__dict__ for i in self.students_list]
        f.write(str(new_list))
        f.close()

    def load_student(self):
       try:
           f=open('student_data','r')
       except:
           f=open('student_data','w')
       else:
           data=f.read()
           new_list=eval(data)
           self.students_list=[Student(i['name'],i['gender'],i['tel']) for i in new_list]
       finally:
           f.close()
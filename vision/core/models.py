# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AcademicPartners(models.Model):
    partner_id = models.AutoField(db_column='Partner_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=150, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=15, blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(db_column='Type', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'academic_partners'

    def __str__(self):
        return self.name if self.name else str(self.partner_id)



class AcademicPrograms(models.Model):
    program_id = models.AutoField(db_column='Program_id', primary_key=True)  # Field name made lowercase.
    partner = models.ForeignKey(AcademicPartners, models.DO_NOTHING, db_column='Partner_id', blank=True, null=True)  # Field name made lowercase.
    course = models.ForeignKey('Courses', models.DO_NOTHING, db_column='Course_id', blank=True, null=True)  # Field name made lowercase.
    start_date = models.DateField(db_column='Start_date', blank=True, null=True)  # Field name made lowercase.
    end_date = models.DateField(db_column='End_date', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'academic_programs'

    def __str__(self):
        return f"Program {self.program_id}"



class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class CorporateClients(models.Model):
    client_id = models.AutoField(db_column='Client_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=150, blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=15, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, blank=True, null=True)  # Field name made lowercase.
    industry = models.CharField(db_column='Industry', max_length=100, blank=True, null=True)  # Field name made lowercase.
    contract_date = models.DateField(db_column='Contract_date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'corporate_clients'

    def __str__(self):
        return self.name if self.name else str(self.client_id)



class CorporatePrograms(models.Model):
    program_id = models.AutoField(db_column='Program_id', primary_key=True)  # Field name made lowercase.
    client = models.ForeignKey(CorporateClients, models.DO_NOTHING, db_column='Client_id', blank=True, null=True)  # Field name made lowercase.
    course = models.ForeignKey('Courses', models.DO_NOTHING, db_column='Course_id', blank=True, null=True)  # Field name made lowercase.
    start_date = models.DateField(db_column='Start_date', blank=True, null=True)  # Field name made lowercase.
    end_date = models.DateField(db_column='End_date', blank=True, null=True)  # Field name made lowercase.
    program_status = models.CharField(db_column='Program_status', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'corporate_programs'

    def __str__(self):
        return f"Program {self.program_id}"



# class CourseTeacher(models.Model):
#     pk = models.CompositePrimaryKey('Course_id', 'Teacher_id')
#     course = models.ForeignKey('Courses', models.DO_NOTHING, db_column='Course_id')  # Field name made lowercase.
#     teacher = models.ForeignKey('Teachers', models.DO_NOTHING, db_column='Teacher_id')  # Field name made lowercase.

#     class Meta:
#         managed = False
#         db_table = 'course_teacher'


class Courses(models.Model):
    course_id = models.AutoField(db_column='Course_id', primary_key=True)  # Field name made lowercase.
    title = models.CharField(db_column='Title', max_length=150, blank=True, null=True)  # Field name made lowercase.
    domain = models.CharField(db_column='Domain', max_length=100, blank=True, null=True)  # Field name made lowercase.
    duration = models.CharField(db_column='Duration', max_length=50, blank=True, null=True)  # Field name made lowercase.
    price = models.DecimalField(db_column='Price', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'courses'

    def __str__(self):
        return self.title if self.title else str(self.course_id)



class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Employees(models.Model):
    employee_id = models.AutoField(db_column='Employee_id', primary_key=True)  # Field name made lowercase.
    first_name = models.CharField(db_column='First_name', max_length=100, blank=True, null=True)  # Field name made lowercase.
    last_name = models.CharField(db_column='Last_name', max_length=100, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=15, blank=True, null=True)  # Field name made lowercase.
    role = models.CharField(db_column='Role', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'employees'

    def __str__(self):
        return f"{self.first_name or ''} {self.last_name or ''}".strip() or str(self.employee_id)



class Enrollments(models.Model):
    enrollment_id = models.AutoField(db_column='Enrollment_id', primary_key=True)  # Field name made lowercase.
    learner = models.ForeignKey('Learners', models.DO_NOTHING, db_column='Learner_id', blank=True, null=True)  # Field name made lowercase.
    course = models.ForeignKey(Courses, models.DO_NOTHING, db_column='Course_id', blank=True, null=True)  # Field name made lowercase.
    enrollment_date = models.DateField(db_column='Enrollment_date', blank=True, null=True)  # Field name made lowercase.
    completion_date = models.DateField(db_column='Completion_date', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'enrollments'

    def __str__(self):
        return f"Enrollment {self.enrollment_id}"



class Learners(models.Model):
    learner_id = models.AutoField(db_column='Learner_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=100, blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(db_column='Type', max_length=50, blank=True, null=True)  # Field name made lowercase.
    address = models.CharField(db_column='Address', max_length=200, blank=True, null=True)  # Field name made lowercase.
    city = models.CharField(db_column='City', max_length=100, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=15, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'learners'

    def __str__(self):
        return self.name if self.name else str(self.learner_id)



class Teachers(models.Model):
    teacher_id = models.AutoField(db_column='Teacher_id', primary_key=True)  # Field name made lowercase.
    first_name = models.CharField(db_column='First_name', max_length=100, blank=True, null=True)  # Field name made lowercase.
    last_name = models.CharField(db_column='Last_name', max_length=100, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=100, blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=15, blank=True, null=True)  # Field name made lowercase.
    bio = models.TextField(db_column='Bio', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'teachers'

    def __str__(self):
        return f"{self.first_name or ''} {self.last_name or ''}".strip() or str(self.teacher_id)
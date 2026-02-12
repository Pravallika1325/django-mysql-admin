from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *

# ---------- Academic Partners ----------
@admin.register(AcademicPartners)
class AcademicPartnersAdmin(ImportExportModelAdmin):
    list_display = ("partner_id", "name", "email", "phone", "type")
    search_fields = ("name", "email", "phone")
    list_filter = ("type",)

# ---------- Academic Programs ----------
@admin.register(AcademicPrograms)
class AcademicProgramsAdmin(ImportExportModelAdmin):
    list_display = ("program_id", "partner", "course", "start_date", "end_date", "status")
    list_filter = ("status",)
    search_fields = ("partner__name", "course__title")

# ---------- Corporate Clients ----------
@admin.register(CorporateClients)
class CorporateClientsAdmin(ImportExportModelAdmin):
    list_display = ("client_id", "name", "email", "phone", "industry", "contract_date")
    search_fields = ("name", "email", "phone")
    list_filter = ("industry",)

# ---------- Corporate Programs ----------
@admin.register(CorporatePrograms)
class CorporateProgramsAdmin(ImportExportModelAdmin):
    list_display = ("program_id", "client", "course", "start_date", "end_date", "program_status")
    list_filter = ("program_status",)
    search_fields = ("client__name", "course__title")

# ---------- Courses ----------
@admin.register(Courses)
class CoursesAdmin(ImportExportModelAdmin):
    list_display = ("course_id", "title", "domain", "duration", "price")
    search_fields = ("title", "domain")
    list_filter = ("domain",)
    ordering = ("title",)

# ---------- Employees ----------
@admin.register(Employees)
class EmployeesAdmin(ImportExportModelAdmin):
    list_display = ("employee_id", "first_name", "last_name", "email", "phone", "role")
    search_fields = ("first_name", "last_name", "email")
    list_filter = ("role",)

# ---------- Learners ----------
@admin.register(Learners)
class LearnersAdmin(ImportExportModelAdmin):
    list_display = ("learner_id", "name", "type", "city", "email", "phone")
    search_fields = ("name", "email", "phone", "city")
    list_filter = ("type", "city")

# ---------- Teachers ----------
@admin.register(Teachers)
class TeachersAdmin(ImportExportModelAdmin):
    list_display = ("teacher_id", "first_name", "last_name", "email", "phone")
    search_fields = ("first_name", "last_name", "email")

# ---------- Enrollments ----------
@admin.register(Enrollments)
class EnrollmentsAdmin(ImportExportModelAdmin):
    list_display = ("enrollment_id", "learner", "course", "enrollment_date", "completion_date", "status")
    list_filter = ("status",)
    search_fields = ("learner__name", "course__title")

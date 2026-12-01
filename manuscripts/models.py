# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Approval(models.Model):
    approval_id = models.AutoField(primary_key=True)
    contract = models.ForeignKey('Contract', models.DO_NOTHING)
    employee = models.ForeignKey('Employee', models.DO_NOTHING)
    result = models.CharField(max_length=30)
    remarks = models.CharField(max_length=500, blank=True, null=True)
    date = models.DateField()

    class Meta:
        managed = False
        db_table = 'approval'


class AuditLog(models.Model):
    record_id = models.AutoField(primary_key=True)
    employee = models.ForeignKey('Employee', models.DO_NOTHING, blank=True, null=True)
    event_time = models.DateTimeField()
    action = models.CharField(max_length=200)

    class Meta:
        managed = False
        db_table = 'audit_log'


class Author(models.Model):
    author_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    pseudonym = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    consent_pd = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'author'


class Contract(models.Model):
    contract_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey('Manuscript', models.DO_NOTHING)
    template = models.ForeignKey('ContractTemplate', models.DO_NOTHING, blank=True, null=True)
    number = models.CharField(unique=True, max_length=30)
    date = models.DateField()
    status = models.CharField(max_length=30)
    payment_terms = models.CharField(max_length=300, blank=True, null=True)
    fee_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    scan = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'contract'


class ContractTemplate(models.Model):
    template_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    file = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'contract_template'


class Decision(models.Model):
    decision_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey('Manuscript', models.DO_NOTHING)
    employee = models.ForeignKey('Employee', models.DO_NOTHING)
    kind = models.CharField(max_length=30)
    date = models.DateField()
    comment = models.CharField(max_length=500, blank=True, null=True)
    reconsideration_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'decision'


class EditorConclusion(models.Model):
    conclusion_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey('Manuscript', models.DO_NOTHING)
    employee = models.ForeignKey('Employee', models.DO_NOTHING)
    date = models.DateField()
    text = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'editor_conclusion'


class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    role = models.ForeignKey('Role', models.DO_NOTHING)
    full_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    login = models.CharField(unique=True, max_length=50)
    password_hash = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'employee'


class Genre(models.Model):
    genre_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    max_volume_al = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'genre'


class Manuscript(models.Model):
    manuscript_id = models.AutoField(primary_key=True)
    author = models.ForeignKey(Author, models.DO_NOTHING)
    genre = models.ForeignKey(Genre, models.DO_NOTHING)
    status = models.ForeignKey('ManuscriptStatus', models.DO_NOTHING)
    title = models.CharField(max_length=200)
    annotation = models.CharField(max_length=1000, blank=True, null=True)
    reg_number = models.CharField(unique=True, max_length=200, blank=True, null=True)
    registration_date = models.DateField(blank=True, null=True)
    volume_al = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    in_archive = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'manuscript'


class ManuscriptStatus(models.Model):
    status_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'manuscript_status'


class ManuscriptVersion(models.Model):
    version_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey(Manuscript, models.DO_NOTHING)
    type = models.CharField(max_length=20)
    version_number = models.IntegerField()
    file = models.CharField(max_length=255, blank=True, null=True)
    uploaded_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'manuscript_version'


class NormativeTerm(models.Model):
    norm_id = models.AutoField(primary_key=True)
    stage = models.CharField(max_length=100)
    days_count = models.DecimalField(max_digits=3, decimal_places=0)
    working_days = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'normative_term'


class Notification(models.Model):
    notification_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey(Manuscript, models.DO_NOTHING)
    recipient_email = models.CharField(max_length=100)
    sent_at = models.DateTimeField(blank=True, null=True)
    subject = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'notification'


class Payment(models.Model):
    payment_id = models.AutoField(primary_key=True)
    contract = models.ForeignKey(Contract, models.DO_NOTHING)
    plan_date = models.DateField()
    plan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    fact_date = models.DateField(blank=True, null=True)
    fact_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'payment'


class Project(models.Model):
    project_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey(Manuscript, models.DO_NOTHING)
    employee = models.ForeignKey(Employee, models.DO_NOTHING)
    opened_date = models.DateField()

    class Meta:
        managed = False
        db_table = 'project'


class ProjectStage(models.Model):
    stage_id = models.AutoField(primary_key=True)
    project = models.ForeignKey(Project, models.DO_NOTHING)
    norm = models.ForeignKey(NormativeTerm, models.DO_NOTHING)
    status = models.CharField(max_length=20)
    deadline = models.DateField(blank=True, null=True)
    actual_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_stage'


class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    manuscript = models.ForeignKey(Manuscript, models.DO_NOTHING)
    reviewer = models.ForeignKey('Reviewer', models.DO_NOTHING)
    rating = models.CharField(max_length=30, blank=True, null=True)
    sent_date = models.DateField(blank=True, null=True)
    deadline = models.DateField(blank=True, null=True)
    received_date = models.DateField(blank=True, null=True)
    text = models.TextField(blank=True, null=True)
    file = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'review'


class Reviewer(models.Model):
    reviewer_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    specialization = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'reviewer'


class Role(models.Model):
    role_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'role'

from django.db import models


class pet(models.Model):
    '''pet_choices = [('CA', 'CAT'),
                   ('DO', 'DOG'),
                   ('LL', 'LLAMA'),
                   ('BE', 'BEAR')
                   ]

    '''
    species = models.CharField(max_length=20)
    is_vaccinated = models.BooleanField('vaccinated?')
    date = models.DateTimeField("date of entry")

    def __str__(self):
        return self.species


class country(models.Model):
    pass

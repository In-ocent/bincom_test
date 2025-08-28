from django.shortcuts import render, redirect
from django.http import Http404
from .models import PollingUnit, AnnouncedPUResults
from .forms import PollUnitForm


def home(request):
    # show all polling units in state_id=25 (adjust as needed)
    poll_units = PollingUnit.objects.filter(state_id=25)
    return render(request, "results/home.html", {"poll_units": poll_units})


def poll_unit_result(request, uniqueid):
    try:
        poll_unit = PollingUnit.objects.get(uniqueid=uniqueid, state_id=25)
        results = AnnouncedPUResults.objects.filter(polling_unit=poll_unit)
        context = {"poll_unit": poll_unit, "results": results}
        return render(request, "results/poll_unit.html", context)
    except PollingUnit.DoesNotExist:
        raise Http404("Polling unit does not exist")


def add_poll_unit(request):
    if request.method == 'POST':
        form = PollUnitForm(request.POST)
        if form.is_valid():
            poll_unit = PollingUnit(
                uniqueid=form.cleaned_data['uniqueid'],
                state_id=25,
                ward=form.cleaned_data['ward']
            )
            poll_unit.save()

            for party, score in form.cleaned_data.items():
                if party.startswith('score_'):
                    AnnouncedPUResults.objects.create(
                        polling_unit=poll_unit,
                        party=party.replace('score_', ''),
                        score=score
                    )

            return redirect('poll_unit_result', uniqueid=poll_unit.uniqueid)
    else:
        form = PollUnitForm()
    return render(request, 'results/add_poll_unit.html', {'form': form})

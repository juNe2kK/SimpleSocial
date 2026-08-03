from groups.models import Group, GroupMember


def groups_processor(request):
    if request.user.is_authenticated:

        return {
            "get_user_groups": GroupMember.objects.filter(user=request.user),
            "get_other_groups": Group.objects.exclude(
                memberships__user=request.user
            ),
        }

    return {
        "get_user_groups": GroupMember.objects.none(),
        "get_other_groups": Group.objects.all(),
    }
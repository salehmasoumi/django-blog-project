from django.shortcuts import render, redirect, get_object_or_404
from .models import Ticket, TicketReply
from .forms import TicketForm, TicketReplyForm


def ticket_create(request):
    """ثبت تیکت جدید توسط کاربر"""
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            # اگر کاربر لاگین کرده بود، تیکت به او نسبت داده شود
            if request.user.is_authenticated:
                ticket.user = request.user
            ticket.save()
            return redirect('ticket:ticket_detail', pk=ticket.pk)
    else:
        form = TicketForm()
    return render(request, "ticket/ticket_form.html", {'form': form})


def ticket_detail(request, pk):
    """نمایش جزئیات تیکت و پاسخ‌ها"""
    ticket = get_object_or_404(Ticket, pk=pk)
    replies = TicketReply.objects.filter(ticket=ticket).order_by('created_at')
    reply_form = TicketReplyForm()
    context = {
        'ticket': ticket,
        'replies': replies,
        'reply_form': reply_form,
    }
    return render(request, "ticket/ticket_detail.html", context)


def ticket_reply(request, pk):
    """ثبت پاسخ جدید برای یک تیکت (پشتیبانی از پاسخ‌های سلسله‌مراتبی)"""
    ticket = get_object_or_404(Ticket, pk=pk)
    if request.method == "POST":
        form = TicketReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.ticket = ticket
            if request.user.is_authenticated:
                reply.user = request.user
            reply.save()
            return redirect('ticket:ticket_detail', pk=ticket.pk)
    return redirect('ticket:ticket_detail', pk=ticket.pk)

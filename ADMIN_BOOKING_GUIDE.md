# 🎯 How to Approve/Reject Bookings in Admin Panel

## Quick Guide for Admin Users

### 📍 Accessing Booking Management

1. **Login to Admin Panel**
   - URL: http://127.0.0.1:8000/admin/
   - Username: `admin`
   - Password: `admin123`

2. **Navigate to Bookings**
   - Click on **"Booking Requests"** in the left sidebar
   - OR go directly to: http://127.0.0.1:8000/admin/bookings/booking/

---

## ✅ Method 1: Approve/Reject Individual Booking (RECOMMENDED)

### Step-by-Step:

1. **Find the booking** you want to review in the list
   - Look for bookings with orange **"⏳ Pending"** badge
   - Click on the **"✓ Review"** button OR click on the booking ID

2. **On the booking detail page**, you'll see:
   - Customer information
   - Event details
   - Menu items selected
   - **"📋 Approval Status - ACTION REQUIRED"** section (highlighted in orange)

3. **Change the status** - You have 3 radio button options:
   - ⏳ **Pending** - Keep as pending (no action yet)
   - ✓ **Approved** - Accept the booking
   - ✗ **Rejected** - Decline the booking

4. **Click the status** you want (Approved or Rejected)
   - A helpful message box will appear below showing what that status means
   - Green box = Approved
   - Red box = Rejected

5. **Click "SAVE"** button at the bottom right
   - You'll see a success message at the top
   - The booking status is now updated
   - Customer can see this status in their profile immediately

---

## ⚡ Method 2: Bulk Approve/Reject Multiple Bookings

### Step-by-Step:

1. **In the booking list**, check the boxes next to bookings you want to approve/reject
   - You can select multiple bookings at once

2. **Choose an action** from the dropdown at the top:
   - **"✓ Approve selected bookings"** - Approve all selected
   - **"✗ Reject selected bookings"** - Reject all selected
   - **"⏳ Mark as pending"** - Reset to pending

3. **Click "Go"** button
   - Confirmation message appears showing how many bookings were updated

---

## 🔍 Finding Pending Bookings Quickly

### Use Filters (Right Sidebar):

1. **Filter by Status**: Click "Pending" to show only pending bookings
2. **Filter by Event Type**: Show bookings for specific event types
3. **Filter by Date**: Use the date hierarchy at the top
4. **Search**: Use the search box to find specific customers

### Pro Tips:
- **Default view**: Newest bookings appear at the top
- **Orange badges**: Pending bookings have orange badges - easy to spot!
- **Review button**: Click the green "✓ Review" button for quick access
- **Quick stats**: See total bookings, filtered results at the top

---

## 🎨 Visual Indicators

### Status Colors:
- 🟠 **Orange** = Pending (needs your action)
- 🟢 **Green** = Approved (confirmed)
- 🔴 **Red** = Rejected (declined)

### List View Columns:
- **ID**: Booking reference number
- **Customer**: Name and email
- **Event Type**: Type of event
- **Event Date**: When the event will happen
- **Guests**: Number of guests
- **Status**: Current approval status (color-coded badge)
- **Created**: When booking was submitted
- **Actions**: Quick review button (for pending bookings)

---

## 💡 Best Practices

1. **Review Daily**: Check for pending bookings at least once per day
2. **Check Details**: Always review customer notes before approving
3. **Verify Date**: Make sure the event date is available
4. **Menu Items**: Check if requested menu items are available
5. **Guest Count**: Verify you can handle the number of guests
6. **Quick Approval**: Use bulk actions for multiple obvious approvals
7. **Individual Review**: Review complex bookings individually

---

## 📧 What Happens After Approval/Rejection?

### Customer Experience:

**After APPROVAL:**
- Customer sees green **"✓ Approved"** badge in their profile
- Status changes from orange to green
- They know their booking is confirmed
- You can contact them via email/phone (info in notes)

**After REJECTION:**
- Customer sees red **"✗ Rejected"** badge in their profile
- Status changes from orange to red
- They know booking wasn't accepted
- Consider contacting them to explain why (optional)

---

## 🆘 Troubleshooting

### "I don't see the status options"
- Make sure you clicked on a specific booking (detail view)
- Look for the "Approval Status - ACTION REQUIRED" section
- Status appears as radio buttons (3 options)

### "Nothing happens when I change status"
- Don't forget to click **"SAVE"** button at the bottom
- Wait for the success message at the top
- Refresh the page if needed

### "Can't find pending bookings"
- Use the filter: Click "By status" → "Pending"
- Clear any other filters that might be active
- Check if there are any pending bookings at all

### "Bulk actions not working"
- Make sure you **checked the boxes** next to bookings
- Select action from the **dropdown menu**
- Click the **"Go"** button (not the filter button)

---

## 🎯 Summary

### To Approve/Reject ONE booking:
1. Click on the booking
2. Select status radio button (Approved/Rejected)
3. Click SAVE

### To Approve/Reject MULTIPLE bookings:
1. Check boxes next to bookings
2. Choose action from dropdown
3. Click GO

**That's it! Simple and interactive.** 🎉

---

## 📱 Need Help?

- Check the colored status badges
- Read the help text in the status section
- Use filters to organize bookings
- Contact system administrator if issues persist

**The admin panel is now fully interactive and easy to use!**

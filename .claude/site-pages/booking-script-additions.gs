// Additions to the "Booking" Apps Script project (script.google.com, Jensen's account).
// The live script already creates the calendar event and emails the customer a confirmation.
// It ignored uploaded files until these additions. Nothing here needs a new Google permission:
// it uses MailApp and CalendarApp, which the script already uses.
//
// 1) In doPost, right after:   var data = JSON.parse(e.postData.contents);
//    add:                      if (data.formType === 'work') { return handleWork_(data); }
//
// 2) In doPost, just before the final "return ContentService", add:
//    try { notifyOwnerOfBid_(data, readableDate, readableTime); } catch (err) {}
//
// 3) Paste the functions below at the end of Code.gs.
// 4) Deploy > Manage deployments > edit the existing web app > Version: New version > Deploy
//    (keeps the same web app URL the site already posts to).

function ownerEmail_() {
  // The default calendar's id is the account's own address, so no address is typed here.
  return CalendarApp.getDefaultCalendar().getId();
}

function fileBlobs_(files) {
  var out = [];
  (files || []).slice(0, 12).forEach(function (f) {
    try {
      var bytes = Utilities.base64Decode(String(f.data || ''));
      out.push(Utilities.newBlob(bytes, f.type || 'application/octet-stream', f.name || 'file'));
    } catch (err) {}
  });
  return out;
}

function sendToOwner_(subject, lines, files, replyTo) {
  var blobs = fileBlobs_(files);
  var groups = [[]], size = 0, LIMIT = 15 * 1024 * 1024;
  blobs.forEach(function (b) {
    var n = b.getBytes().length;
    if (size + n > LIMIT && groups[groups.length - 1].length) { groups.push([]); size = 0; }
    groups[groups.length - 1].push(b);
    size += n;
  });
  groups.forEach(function (g, i) {
    var opts = {
      to: ownerEmail_(),
      subject: subject + (groups.length > 1 ? ' (' + (i + 1) + ' of ' + groups.length + ')' : ''),
      body: lines.join('\n') + '\n\nFiles in this email: ' + g.length + ' (' + blobs.length + ' sent in all)'
    };
    if (g.length) { opts.attachments = g; }
    if (replyTo && String(replyTo).indexOf('@') > 0) { opts.replyTo = replyTo; }
    MailApp.sendEmail(opts);
  });
}

function notifyOwnerOfBid_(data, readableDate, readableTime) {
  sendToOwner_('New bid request: ' + (data.name || '') + ', ' + readableDate + ' ' + readableTime, [
    'A new consultation request came in through the website.',
    '',
    'Name: ' + (data.name || ''),
    'Phone: ' + (data.phone || ''),
    'Email: ' + (data.email || ''),
    'Address: ' + (data.address || ''),
    'Appointment: ' + readableDate + ' at ' + readableTime,
    'Budget: ' + (data.budget || ''),
    'Services: ' + (data.services || ''),
    'Timeline: ' + (data.timeline || ''),
    'How they found us: ' + (data.referral || ''),
    '',
    'Notes:',
    (data.notes || '')
  ], data.files, data.email);
}

function handleWork_(data) {
  if (!data.company) { // "company" is a hidden trap field; real people leave it empty
    sendToOwner_('Work inquiry: ' + (data.name || 'no name'), [
      'Someone sent their work through the Work With Us page.',
      '',
      'Name: ' + (data.name || ''),
      'Phone: ' + (data.phone || ''),
      'Email: ' + (data.email || ''),
      'City: ' + (data.city || ''),
      'Kind of work: ' + (data.trades || ''),
      'Experience: ' + (data.years || ''),
      'Link: ' + (data.link || ''),
      '',
      'About their work:',
      (data.about || '')
    ], data.files, data.email);
  }
  return ContentService
    .createTextOutput(JSON.stringify({status: 'ok'}))
    .setMimeType(ContentService.MimeType.JSON);
}

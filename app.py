"""Nexora Enterprise Systems portfolio and browser-only service desk demo."""

HOME_PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Nexora Enterprise Systems builds internal IT service desk tools."><title>Nexora Enterprise Systems | IT Service Desk</title><style>
:root{color-scheme:dark;--bg:#0c1321;--panel:#151f31;--muted:#b2bed2;--white:#f3f6fc;--accent:#8af1cd;--line:#33425a}*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 75% 19%,#193750 0,transparent 45%),var(--bg);color:var(--white);font:16px/1.55 system-ui,sans-serif}a{color:inherit}header,main,footer{max-width:1150px;margin:auto;padding:0 5%}header{min-height:84px;display:flex;align-items:center;justify-content:space-between;gap:20px;border-bottom:1px solid var(--line)}.brand{display:flex;gap:12px;align-items:center;font-weight:750}.mark{background:var(--accent);color:#0c1321;padding:5px 12px;border-radius:9px;font-size:22px}nav{display:flex;gap:22px}nav a{text-decoration:none}.hero{display:grid;grid-template-columns:1.18fr 1fr;gap:50px;align-items:center;padding:85px 0 72px}.eyebrow{color:var(--accent);font-size:.78rem;text-transform:uppercase;letter-spacing:.15em;font-weight:700}h1,h2,h3,p{margin:0 0 16px}h1{font-size:clamp(2.8rem,6.5vw,5rem);line-height:1.03;letter-spacing:-.07em}h2{font-size:clamp(1.65rem,4vw,2.3rem);letter-spacing:-.035em}h3{font-size:1rem}.muted,p{color:var(--muted)}.cta,button{display:inline-block;border:0;background:var(--accent);color:#0c1321;border-radius:8px;padding:11px 17px;font:inherit;font-weight:750;text-decoration:none;cursor:pointer}.panel,.card{background:var(--panel);border:1px solid var(--line);border-radius:15px;padding:23px}.section{padding:32px 0}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.card p{margin-bottom:0}.demo{display:grid;grid-template-columns:1fr 1.15fr;gap:16px}label{display:block;margin:0 0 12px;font-weight:650}input,select{display:block;width:100%;margin-top:5px;background:var(--bg);border:1px solid var(--line);border-radius:7px;padding:9px;color:var(--white);font:inherit}ul{list-style:none;padding:0;margin:0}li{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-top:1px solid var(--line);overflow-wrap:anywhere}li button{padding:3px 8px;flex-shrink:0;align-self:center}small{color:var(--muted)}footer{padding-top:24px;padding-bottom:30px;color:var(--muted)}@media(max-width:780px){.hero,.demo{grid-template-columns:1fr}.hero{gap:25px;padding:45px 0 30px}.cards{grid-template-columns:1fr}nav{gap:10px}.brand{font-size:.85rem}}
</style></head><body><header><div class="brand"><span class="mark" aria-hidden="true">N</span>Nexora Enterprise Systems</div><nav aria-label="Main"><a href="#workflow">Workflow</a><a href="#demo">Demo</a></nav></header><main>
<section class="hero"><div><p class="eyebrow">Internal IT service desk</p><h1>A clearer queue for IT support.</h1><p>Nexora Enterprise Systems builds ticketing tools that help support teams collect the right details up front and see which requests still need attention.</p><a class="cta" href="#demo">Try the ticket workflow</a></div><div class="panel"><p class="eyebrow">Sample queue</p><h2>Today’s requests</h2><ul><li><span><small>NX-101 · Operations</small><br>New starter account</span><small>Open</small></li><li><span><small>NX-102 · Finance</small><br>Shared drive access</span><small>Resolved</small></li></ul></div></section>
<section id="workflow" class="section"><h2>What Nexora is building</h2><div class="cards"><article class="card"><h3>Structured intake</h3><p>Capture an employee ID, department, and issue in one request.</p></article><article class="card"><h3>Queue visibility</h3><p>See which tickets are open and mark them resolved as work finishes.</p></article><article class="card"><h3>Beta workflow review</h3><p>Evaluate intake and queue handling with a business beta partner.</p></article></div></section>
<section id="demo" class="section"><h2>Interactive service desk demo</h2><p>Use fictional details. Demo tickets stay in this page and reset when you refresh.</p><div class="demo"><form id="intake" class="panel"><h3>Create a sample ticket</h3><label>Sample employee ID<input required maxlength="24" name="employee" placeholder="EMP-104"></label><label>Department<select name="department"><option>Operations</option><option>Finance</option><option>IT</option><option>Sales</option></select></label><label>Issue<input required maxlength="100" name="issue" placeholder="Printer shows offline"></label><button type="submit">Create ticket</button></form><div class="panel"><h3>Demo queue</h3><p id="queue-status" role="status"></p><ul id="queue"></ul></div></div></section></main><footer>Nexora Enterprise Systems · Built by Adam Chaoui</footer>
<script>
const form = document.querySelector('#intake');
const list = document.querySelector('#queue');
const status = document.querySelector('#queue-status');
const tickets = [{id:101, employee:'EMP-101', department:'Operations', issue:'New starter account', resolved:false},{id:102, employee:'EMP-102', department:'Finance', issue:'Shared drive access', resolved:true}];
let nextId = 103;
function render() {
  const open = tickets.filter(ticket => !ticket.resolved).length;
  status.textContent = open + ' open · ' + (tickets.length - open) + ' resolved';
  list.replaceChildren();
  for (const ticket of tickets) {
    const row = document.createElement('li');
    const summary = document.createElement('span');
    const details = document.createElement('small');
    details.textContent = 'NX-' + ticket.id + ' · ' + ticket.department + ' · ' + ticket.employee;
    summary.append(details, document.createElement('br'), ticket.issue);
    row.append(summary);
    if (ticket.resolved) {
      const label = document.createElement('small');
      label.textContent = 'Resolved';
      row.append(label);
    } else {
      const action = document.createElement('button');
      action.type = 'button';
      action.textContent = 'Resolve';
      action.setAttribute('aria-label', 'Resolve ticket NX-' + ticket.id);
      action.addEventListener('click', () => { ticket.resolved = true; render(); });
      row.append(action);
    }
    list.append(row);
  }
}
form.addEventListener('submit', event => {
  event.preventDefault();
  const fields = new FormData(form);
  const employee = fields.get('employee').trim();
  const issue = fields.get('issue').trim();
  if (!employee || !issue) return;
  tickets.unshift({id:nextId++, employee, department:fields.get('department'), issue, resolved:false});
  form.reset();
  render();
});
render();
</script></body></html>'''


def application(environ, start_response):
    """Serve the Nexora public site through a standard WSGI server."""
    if environ.get('PATH_INFO') != '/':
        status, content_type, body = '404 Not Found', 'text/plain', b'Not found'
    else:
        status, content_type, body = '200 OK', 'text/html', HOME_PAGE.encode('utf-8')
    start_response(status, [('Content-Type', content_type + '; charset=utf-8'),
                            ('Content-Length', str(len(body))),
                            ('X-Content-Type-Options', 'nosniff'),
                            ('Referrer-Policy', 'strict-origin-when-cross-origin')])
    return [] if environ.get('REQUEST_METHOD') == 'HEAD' else [body]


if __name__ == '__main__':
    from wsgiref.simple_server import make_server

    with make_server('127.0.0.1', 8000, application) as server:
        print('Nexora demo running at http://127.0.0.1:8000')
        server.serve_forever()

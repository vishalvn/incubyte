import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Alert, Box, Button, Card, CardContent, Container, Grid, MenuItem, Stack, TextField, Typography } from '@mui/material';
import { api, Employee } from './api/client';

const emptyForm = { full_name: '', job_title: '', department: '', country: '', city: '', salary: 0, currency: 'INR', employment_type: 'Full-time' };

function App() {
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [total, setTotal] = useState(0);
  const [dashboard, setDashboard] = useState<any>(null);
  const [lookups, setLookups] = useState<any>({ countries: [], job_titles: [], departments: [] });
  const [form, setForm] = useState<any>(emptyForm);
  const [editingId, setEditingId] = useState<number | null>(null);
  const [country, setCountry] = useState('India');
  const [jobTitle, setJobTitle] = useState('Software Engineer');
  const [insight, setInsight] = useState<any>(null);
  const [message, setMessage] = useState('');

  async function load() {
    const [list, dash, lu] = await Promise.all([api.listEmployees('?page_size=20'), api.dashboard(), api.lookups()]);
    setEmployees(list.items); setTotal(list.total); setDashboard(dash); setLookups(lu);
  }
  useEffect(() => { load().catch(e => setMessage(e.message)); }, []);

  async function save() {
    const payload = { ...form, salary: Number(form.salary) };
    if (editingId) await api.updateEmployee(editingId, payload); else await api.createEmployee(payload);
    setForm(emptyForm); setEditingId(null); await load(); setMessage('Employee saved successfully');
  }
  function edit(e: Employee) { setEditingId(e.id); setForm(e); }
  async function remove(id: number) { await api.deleteEmployee(id); await load(); }
  async function fetchInsights() {
    const [c, j] = await Promise.all([api.countryInsight(country), api.jobInsight(country, jobTitle)]);
    setInsight({ country: c, job: j });
  }

  return <Container maxWidth="xl" sx={{ py: 4 }}>
    <Stack spacing={3}>
      <Box><Typography variant="h4" fontWeight={700}>Salary Management Console</Typography><Typography color="text.secondary">HR view for employee records and compensation insights</Typography></Box>
      {message && <Alert severity="info" onClose={() => setMessage('')}>{message}</Alert>}
      <Grid container spacing={2}>
        {dashboard && Object.entries({Employees: dashboard.total_employees, Payroll: dashboard.total_payroll, 'Avg Salary': dashboard.average_salary, Countries: dashboard.countries}).map(([k,v]) => <Grid item xs={12} md={3} key={k}><Card><CardContent><Typography color="text.secondary">{k}</Typography><Typography variant="h5">{String(v)}</Typography></CardContent></Card></Grid>)}
      </Grid>
      <Card><CardContent><Typography variant="h6">Add / Update Employee</Typography><Grid container spacing={2} sx={{ mt: 1 }}>
        {['full_name','job_title','department','country','city','salary','currency','employment_type'].map(field => <Grid item xs={12} md={3} key={field}><TextField fullWidth label={field.replace('_',' ')} value={form[field] || ''} type={field==='salary'?'number':'text'} onChange={e => setForm({...form, [field]: e.target.value})}/></Grid>)}
        <Grid item xs={12}><Button variant="contained" onClick={save}>{editingId ? 'Update Employee' : 'Add Employee'}</Button></Grid>
      </Grid></CardContent></Card>
      <Card><CardContent><Typography variant="h6">Salary Insights</Typography><Grid container spacing={2} sx={{ mt: 1 }}>
        <Grid item xs={12} md={4}><TextField select fullWidth label="Country" value={country} onChange={e=>setCountry(e.target.value)}>{lookups.countries.map((c:string)=><MenuItem key={c} value={c}>{c}</MenuItem>)}</TextField></Grid>
        <Grid item xs={12} md={4}><TextField select fullWidth label="Job Title" value={jobTitle} onChange={e=>setJobTitle(e.target.value)}>{lookups.job_titles.map((j:string)=><MenuItem key={j} value={j}>{j}</MenuItem>)}</TextField></Grid>
        <Grid item xs={12} md={4}><Button variant="outlined" onClick={fetchInsights}>Calculate</Button></Grid>
        {insight && <Grid item xs={12}><Typography>Country salary range: {insight.country.min_salary} - {insight.country.max_salary}; average {insight.country.average_salary}. Job average: {insight.job.average_salary} across {insight.job.employee_count} employees.</Typography></Grid>}
      </Grid></CardContent></Card>
      <Card><CardContent><Typography variant="h6">Employees ({total})</Typography><Box sx={{ overflowX: 'auto' }}><table width="100%"><thead><tr><th>Code</th><th>Name</th><th>Title</th><th>Country</th><th>Salary</th><th>Actions</th></tr></thead><tbody>{employees.map(e => <tr key={e.id}><td>{e.employee_code}</td><td>{e.full_name}</td><td>{e.job_title}</td><td>{e.country}</td><td>{e.currency} {e.salary.toLocaleString()}</td><td><Button onClick={()=>edit(e)}>Edit</Button><Button color="error" onClick={()=>remove(e.id)}>Delete</Button></td></tr>)}</tbody></table></Box></CardContent></Card>
    </Stack>
  </Container>
}

createRoot(document.getElementById('root')!).render(<App />);

<template>
  <div class="landing">
    <section class="hero">
      <div class="container">
        <div class="row align-items-center g-5">
          <div class="col-lg-6">
            <span class="pill">Vue 3 · Flask · Celery · Redis</span>
            <h1 class="display-title">
              Run a hospital's day,<br />
              <span class="grad">from booking to treatment.</span>
            </h1>
            <p class="lead-text">
              HospitalOS gives admins, doctors and patients their own workspace: manage departments and
              staff, set availability, book appointments, record treatments and export patient history.
            </p>

            <div class="d-flex flex-wrap gap-2 mt-4">
              <button
                v-for="r in roles"
                :key="r.key"
                class="btn role-btn"
                :class="r.primary ? 'btn-primary' : 'btn-outline-dark'"
                :disabled="!!loadingRole"
                @click="tryAs(r)"
              >
                <span v-if="loadingRole === r.key" class="spinner-border spinner-border-sm me-2"></span>
                Try as {{ r.label }}
              </button>
            </div>
            <p class="small text-muted mt-3 mb-0">
              One click signs you in to a demo account. Demo data resets from time to time.
            </p>
            <p v-if="isAuthenticated && user" class="small mt-2 mb-0">
              Signed in as <strong>{{ user.username }}</strong> ({{ user.role }}) ·
              <router-link to="/dashboard">continue to your dashboard</router-link>
            </p>
            <div v-if="error" class="alert alert-danger mt-3 py-2 small">{{ error }}</div>
          </div>

          <div class="col-lg-6">
            <div class="mock">
              <div class="mock-bar"><span></span><span></span><span></span></div>
              <div class="d-flex justify-content-between align-items-center mb-3">
                <div>
                  <div class="small text-muted">Today</div>
                  <div class="fw-bold">Dr. Ananya Rao · Cardiology</div>
                </div>
                <span class="badge rounded-pill text-bg-success">Available 10:00–17:00</span>
              </div>
              <div v-for="a in mockAppointments" :key="a.time" class="appt">
                <span class="time">{{ a.time }}</span>
                <span class="flex-grow-1">{{ a.name }} <span class="text-muted small">· {{ a.reason }}</span></span>
                <span class="badge rounded-pill" :class="a.cls">{{ a.status }}</span>
              </div>
              <div class="stats">
                <div><strong>3</strong><span>Doctors</span></div>
                <div><strong>5</strong><span>Departments</span></div>
                <div><strong>8</strong><span>Appointments</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="features">
      <div class="container">
        <h2 class="h3 fw-bold mb-4">Three roles, one system</h2>
        <div class="row g-3">
          <div class="col-md-4" v-for="f in features" :key="f.title">
            <div class="feature">
              <div class="feature-icon">{{ f.icon }}</div>
              <h3 class="h6 fw-bold">{{ f.title }}</h3>
              <ul class="small text-muted mb-0 ps-3">
                <li v-for="p in f.points" :key="p">{{ p }}</li>
              </ul>
            </div>
          </div>
        </div>

        <h2 class="h3 fw-bold mt-5 mb-4">Under the hood</h2>
        <div class="flow">
          <div v-for="(s, i) in stack" :key="s.title" class="flow-step">
            <div class="fw-semibold">{{ s.title }}</div>
            <div class="small text-muted">{{ s.sub }}</div>
            <span v-if="i < stack.length - 1" class="arrow">→</span>
          </div>
        </div>
      </div>
    </section>

    <footer class="py-4 border-top">
      <div class="container d-flex flex-wrap justify-content-between gap-2 small text-muted">
        <span>Hospital Management System V2 · built by Yaswanth Vaddi</span>
        <a class="text-reset" href="https://github.com/23f3002138/Hospital_Management_App_V2_23f3002138">Source on GitHub</a>
      </div>
    </footer>
  </div>
</template>

<script>
import { mapActions, mapState } from 'vuex'

export default {
  name: 'Landing',
  computed: {
    ...mapState(['isAuthenticated', 'user']),
  },
  data() {
    return {
      loadingRole: '',
      error: '',
      roles: [
        { key: 'patient', label: 'patient', username: 'patient', password: 'patient123', primary: true },
        { key: 'doctor', label: 'doctor', username: 'doctor', password: 'doctor123' },
        { key: 'admin', label: 'admin', username: 'admin', password: 'admin123' },
      ],
      mockAppointments: [
        { time: '10:30', name: 'Arjun Sharma', reason: 'BP review', status: 'Scheduled', cls: 'text-bg-primary' },
        { time: '12:00', name: 'Priya Nair', reason: 'ECG follow-up', status: 'Scheduled', cls: 'text-bg-primary' },
        { time: '15:15', name: 'Rahul Verma', reason: 'Chest pain', status: 'Completed', cls: 'text-bg-secondary' },
      ],
      features: [
        { icon: '🛡️', title: 'Admin', points: ['Dashboard of doctors, patients, appointments', 'Add, edit and deactivate doctors', 'Manage departments and search records'] },
        { icon: '🩺', title: 'Doctor', points: ['Set daily availability', 'See upcoming appointments and patients', 'Record diagnosis, prescription and follow-up'] },
        { icon: '🧑', title: 'Patient', points: ['Find doctors by department', 'Book, view and cancel appointments', 'Export treatment history as CSV'] },
      ],
      stack: [
        { title: 'Vue 3 SPA', sub: 'Vue Router · Vuex' },
        { title: 'Flask REST API', sub: 'JWT · role checks' },
        { title: 'SQLAlchemy', sub: 'SQLite' },
        { title: 'Redis + Celery', sub: 'Caching · scheduled jobs' },
      ],
    }
  },
  methods: {
    ...mapActions(['login']),
    async tryAs(role) {
      this.loadingRole = role.key
      this.error = ''
      try {
        await this.login({ username: role.username, password: role.password })
        this.$router.push('/dashboard')
      } catch (e) {
        this.error = e.message || 'Could not sign in to the demo. Please try again.'
      } finally {
        this.loadingRole = ''
      }
    },
  },
}
</script>

<style scoped>
.landing { margin-top: -1rem; }
.hero { padding: 4rem 0 3rem; position: relative; overflow: hidden; }
.hero::before {
  content: ''; position: absolute; right: -200px; top: -200px; width: 600px; height: 600px; border-radius: 50%;
  background: radial-gradient(circle, rgba(13, 110, 253, 0.15), transparent 65%); pointer-events: none;
}
.pill { display: inline-block; font-size: .8rem; border: 1px solid #dee2e6; background: #fff; border-radius: 999px; padding: .3rem .8rem; margin-bottom: 1rem; }
.display-title { font-size: clamp(2.2rem, 4.5vw, 3.4rem); font-weight: 800; letter-spacing: -.03em; line-height: 1.08; }
.grad { background: linear-gradient(100deg, #0d6efd, #20c997); -webkit-background-clip: text; background-clip: text; color: transparent; }
.lead-text { color: #5b6b82; font-size: 1.1rem; margin-top: 1rem; max-width: 34rem; }
.role-btn { border-radius: 999px; padding: .7rem 1.3rem; font-weight: 600; text-transform: capitalize; }
.mock { background: #fff; border: 1px solid #e9ecef; border-radius: 18px; padding: 1.25rem; box-shadow: 0 30px 60px -30px rgba(15, 23, 42, .35); }
.mock-bar { display: flex; gap: 6px; margin-bottom: 1rem; }
.mock-bar span { width: 10px; height: 10px; border-radius: 50%; background: #e9ecef; }
.appt { display: flex; align-items: center; gap: .75rem; border: 1px solid #f1f3f5; border-radius: 12px; padding: .65rem .8rem; margin-bottom: .5rem; }
.time { font-variant-numeric: tabular-nums; font-weight: 600; color: #0d6efd; width: 3.2rem; }
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: .5rem; margin-top: 1rem; text-align: center; }
.stats div { background: #f8f9fa; border-radius: 12px; padding: .6rem; }
.stats strong { display: block; font-size: 1.3rem; }
.stats span { font-size: .75rem; color: #6c757d; }
.features { padding: 3rem 0 4rem; }
.feature { background: #fff; border: 1px solid #e9ecef; border-radius: 16px; padding: 1.4rem; height: 100%; transition: transform .2s, box-shadow .2s; }
.feature:hover { transform: translateY(-3px); box-shadow: 0 16px 30px -20px rgba(15, 23, 42, .35); }
.feature-icon { font-size: 1.6rem; margin-bottom: .5rem; }
.flow { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 1.5rem; }
.flow-step { position: relative; background: #fff; border: 1px solid #e9ecef; border-radius: 14px; padding: 1rem; }
.arrow { position: absolute; right: -1.15rem; top: 50%; transform: translateY(-50%); color: #adb5bd; }
@media (max-width: 575px) { .arrow { display: none; } }
</style>

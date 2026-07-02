// src/pages/Login.jsx — Credential-based login from employees.json
// Users log in with their email + password (firstname2025)
// Role and page access derived from employee record
import { useState } from "react";
import { C } from "../utils/tokens";
import { Eye, EyeOff, Activity, Lock, Mail, AlertCircle } from "lucide-react";
import employeeData from "../model_outputs/employees.json";

var EMPLOYEES = employeeData.employees || [];

// Group employees by role for the "who can log in" hint
var ROLE_ORDER = ["IT Director","Senior Manager","Team Lead","Senior Engineer","Support Engineer","Junior Engineer","Data Analyst"];
var ROLE_COLOR  = { "IT Director":"#1E6DD6","Senior Manager":"#D97706","Team Lead":"#059669","Senior Engineer":"#7C3AED","Support Engineer":"#7C3AED","Junior Engineer":"#6B7280","Data Analyst":"#0D9488" };
var ROLE_ICON   = { "IT Director":"🏢","Senior Manager":"📊","Team Lead":"👥","Senior Engineer":"⚙️","Support Engineer":"🔧","Junior Engineer":"🛠️","Data Analyst":"📈" };

export default function Login(props) {
  var onLogin = props.onLogin;
  var _email   = useState(""); var email    = _email[0];   var setEmail    = _email[1];
  var _pwd     = useState(""); var password  = _pwd[0];     var setPassword = _pwd[1];
  var _show    = useState(false); var showPwd = _show[0];  var setShowPwd  = _show[1];
  var _err     = useState("");  var errMsg   = _err[0];     var setErrMsg   = _err[1];
  var _loading = useState(false); var loading = _loading[0]; var setLoading = _loading[1];
  var _hint    = useState(false); var showHint = _hint[0]; var setShowHint = _hint[1];

  function handleSubmit(e) {
    e.preventDefault();
    setErrMsg("");
    setLoading(true);

    // Small delay for UX realism
    setTimeout(function() {
      var emp = EMPLOYEES.find(function(e) {
        return e.email.toLowerCase() === email.trim().toLowerCase() &&
               e.password === password.trim();
      });

      if (!emp) {
        setErrMsg("Invalid email or password. Hint: password is firstname2025 (e.g. rajesh2025)");
        setLoading(false);
        return;
      }

      // Build auth object matching App.jsx expectations
      var auth = {
        employee_id: emp.employee_id,
        title: emp.role,
        pages: emp.dashboard_pages,
        color: emp.color || C.brand,
        user: {
          name: emp.full_name,
          dept: emp.department,
          avatar: emp.avatar,
          email: emp.email,
          exp: emp.experience_years,
          shift: emp.shift_type,
        },
      };
      setLoading(false);
      onLogin(emp.employee_id, auth);
    }, 600);
  }

  // Quick-fill for demo
  function quickFill(emp) {
    setEmail(emp.email);
    setPassword(emp.password);
    setErrMsg("");
    setShowHint(false);
  }

  // Group for hint table
  var grouped = {};
  EMPLOYEES.forEach(function(e) {
    if (!grouped[e.role]) grouped[e.role] = [];
    grouped[e.role].push(e);
  });

  return (
    <div style={{
      minHeight: "100vh",
      background: "linear-gradient(135deg, #0F172A 0%, #1E3A5F 50%, #1E6DD6 100%)",
      display: "flex", alignItems: "center", justifyContent: "center",
      fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
    }}>
      <div style={{ width: "100%", maxWidth: 460, padding: "0 20px" }}>

        {/* Logo */}
        <div style={{ textAlign: "center", marginBottom: 32 }}>
          <div style={{ display: "inline-flex", alignItems: "center", justifyContent: "center",
                        width: 56, height: 56, borderRadius: 16,
                        background: "rgba(255,255,255,0.1)", border: "1px solid rgba(255,255,255,0.2)",
                        marginBottom: 16 }}>
            <Activity size={28} color="#fff" strokeWidth={2.5} />
          </div>
          <h1 style={{ fontSize: 32, fontWeight: 800, color: "#fff", margin: "0 0 6px", letterSpacing: -0.5 }}>
            OpsIntel
          </h1>
          <p style={{ fontSize: 14, color: "rgba(255,255,255,0.55)", margin: 0 }}>
            AI-Driven Intelligent IT Operations Platform
          </p>
        </div>

        {/* Login card */}
        <div style={{
          background: "#fff", borderRadius: 20, padding: "32px 32px",
          boxShadow: "0 24px 64px rgba(0,0,0,0.3)",
        }}>
          <div style={{ marginBottom: 24 }}>
            <h2 style={{ fontSize: 20, fontWeight: 700, color: C.t9, margin: "0 0 4px" }}>Sign in to your account</h2>
            <p style={{ fontSize: 13, color: C.t5, margin: 0 }}>Enter your corporate email and password</p>
          </div>

          <form onSubmit={handleSubmit}>
            {/* Email */}
            <div style={{ marginBottom: 16 }}>
              <label style={{ fontSize: 13, fontWeight: 500, color: C.t6, display: "block", marginBottom: 6 }}>
                Corporate Email
              </label>
              <div style={{ position: "relative" }}>
                <Mail size={15} color={C.t4} style={{ position: "absolute", left: 12, top: "50%", transform: "translateY(-50%)" }} />
                <input
                  type="email" value={email} onChange={function(e) { setEmail(e.target.value); setErrMsg(""); }}
                  placeholder="firstname.lastname@example.com"
                  required
                  style={{
                    width: "100%", boxSizing: "border-box",
                    padding: "11px 12px 11px 36px",
                    border: "1px solid " + (errMsg ? C.red : C.border),
                    borderRadius: 10, fontSize: 14, color: C.t9, outline: "none",
                    background: C.bg,
                  }}
                />
              </div>
            </div>

            {/* Password */}
            <div style={{ marginBottom: 20 }}>
              <label style={{ fontSize: 13, fontWeight: 500, color: C.t6, display: "block", marginBottom: 6 }}>
                Password
              </label>
              <div style={{ position: "relative" }}>
                <Lock size={15} color={C.t4} style={{ position: "absolute", left: 12, top: "50%", transform: "translateY(-50%)" }} />
                <input
                  type={showPwd ? "text" : "password"} value={password}
                  onChange={function(e) { setPassword(e.target.value); setErrMsg(""); }}
                  placeholder="firstname2025"
                  required
                  style={{
                    width: "100%", boxSizing: "border-box",
                    padding: "11px 40px 11px 36px",
                    border: "1px solid " + (errMsg ? C.red : C.border),
                    borderRadius: 10, fontSize: 14, color: C.t9, outline: "none",
                    background: C.bg,
                  }}
                />
                <button type="button" onClick={function() { setShowPwd(!showPwd); }}
                  style={{ position: "absolute", right: 12, top: "50%", transform: "translateY(-50%)",
                            background: "none", border: "none", cursor: "pointer", padding: 0 }}>
                  {showPwd ? <EyeOff size={15} color={C.t4} /> : <Eye size={15} color={C.t4} />}
                </button>
              </div>
            </div>

            {/* Error message */}
            {errMsg && (
              <div style={{ display: "flex", gap: 8, alignItems: "flex-start",
                            background: "#FEF2F2", border: "1px solid #FECACA",
                            borderRadius: 8, padding: "10px 12px", marginBottom: 16 }}>
                <AlertCircle size={15} color={C.red} style={{ flexShrink: 0, marginTop: 1 }} />
                <span style={{ fontSize: 13, color: C.red }}>{errMsg}</span>
              </div>
            )}

            {/* Submit */}
            <button type="submit" disabled={loading}
              style={{
                width: "100%", padding: "12px", borderRadius: 10, border: "none",
                background: loading ? C.t4 : C.brand, color: "#fff",
                fontSize: 15, fontWeight: 600, cursor: loading ? "default" : "pointer",
                transition: "background 0.15s",
              }}>
              {loading ? "Signing in…" : "Sign in"}
            </button>
          </form>

          {/* Demo credential hint */}
          <div style={{ marginTop: 20, borderTop: "1px solid " + C.borderLight, paddingTop: 16 }}>
            <button onClick={function() { setShowHint(!showHint); }}
              style={{ background: "none", border: "none", cursor: "pointer", fontSize: 13,
                        color: C.brand, fontWeight: 500, padding: 0, display: "flex", alignItems: "center", gap: 4 }}>
              👤 {showHint ? "Hide" : "Show"} demo credentials ({EMPLOYEES.length} users)
            </button>

            {showHint && (
              <div style={{ marginTop: 12, maxHeight: 280, overflow: "auto", border: "1px solid " + C.border, borderRadius: 10 }}>
                {ROLE_ORDER.filter(function(r) { return grouped[r]; }).map(function(role) {
                  return (
                    <div key={role}>
                      <div style={{ padding: "8px 12px", background: C.bg, fontSize: 11, fontWeight: 600,
                                    color: ROLE_COLOR[role] || C.t6, textTransform: "uppercase", letterSpacing: 0.5,
                                    borderBottom: "1px solid " + C.borderLight }}>
                        {ROLE_ICON[role]} {role}
                      </div>
                      {(grouped[role] || []).map(function(emp) {
                        return (
                          <div key={emp.employee_id}
                            onClick={function() { quickFill(emp); }}
                            style={{ padding: "8px 12px", display: "flex", justifyContent: "space-between",
                                      alignItems: "center", fontSize: 13, cursor: "pointer",
                                      borderBottom: "1px solid " + C.borderLight,
                                      transition: "background 0.1s" }}
                            onMouseEnter={function(e) { e.currentTarget.style.background = C.brandLight; }}
                            onMouseLeave={function(e) { e.currentTarget.style.background = ""; }}>
                            <div>
                              <span style={{ fontWeight: 500, color: C.t9 }}>{emp.full_name}</span>
                              <span style={{ color: C.t4, fontSize: 11, marginLeft: 6 }}>{emp.employee_id}</span>
                            </div>
                            <div style={{ textAlign: "right" }}>
                              <div style={{ fontSize: 11, color: C.t5 }}>{emp.email}</div>
                              <div style={{ fontSize: 11, color: C.brand, fontWeight: 500 }}>pwd: {emp.password}</div>
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </div>

        <div style={{ textAlign: "center", marginTop: 20, fontSize: 12, color: "rgba(255,255,255,0.3)" }}>
          ISB AMPBA Capstone 2025 · Innodatatics · OpsIntel v1.0
        </div>
      </div>
    </div>
  );
}

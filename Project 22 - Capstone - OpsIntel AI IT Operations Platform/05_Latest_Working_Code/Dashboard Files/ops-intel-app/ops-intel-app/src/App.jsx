// src/App.jsx — Credential-based login + notification bell + role-based access
import { useState } from "react";
import { C } from "./utils/tokens";
import Login from "./pages/Login";
import Sidebar from "./components/shell/Sidebar";
import Dashboard from "./pages/Dashboard";
import Tickets from "./pages/Tickets";
import SLA from "./pages/SLA";
import Maintenance from "./pages/Maintenance";
import Inventory from "./pages/Inventory";
import Executive from "./pages/Executive";
import { Search, Bell, Settings, LogOut, X } from "lucide-react";

export default function App() {
  var _auth = useState(null);         var auth = _auth[0];         var setAuth = _auth[1];
  var _page = useState("dashboard");  var page = _page[0];         var setPage = _page[1];
  var _coll = useState(false);        var collapsed = _coll[0];    var setCollapsed = _coll[1];
  var _notifs = useState([]);         var notifs = _notifs[0];     var setNotifs = _notifs[1];
  var _bell   = useState(false);      var bellOpen = _bell[0];     var setBellOpen = _bell[1];
  var _unread = useState(0);          var unread = _unread[0];     var setUnread = _unread[1];
  var _settingsOpen = useState(false); var settingsOpen = _settingsOpen[0]; var setSettingsOpen = _settingsOpen[1];

  // Called when a new ticket is created — adds a notification
  function addNotification(msg) {
    var ts = new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
    setNotifs(function(prev) { return [{ id: Date.now(), msg: msg, ts: ts, read: false }].concat(prev.slice(0, 19)); });
    setUnread(function(n) { return n + 1; });
  }

  if (!auth) {
    return (
      <Login onLogin={function(empId, roleObj) {
        setAuth({ empId: empId, title: roleObj.title, pages: roleObj.pages, user: roleObj.user, color: roleObj.color });
        setPage(roleObj.pages[0] || "dashboard");
      }} />
    );
  }

  var allowedPages = auth.pages || ["dashboard"];

  function handleLogout() { setAuth(null); setPage("dashboard"); setNotifs([]); setUnread(0); }

  function handleNavigate(p) {
    if (allowedPages.indexOf(p) >= 0) setPage(p);
    else alert("Access denied. Your role (" + auth.title + ") does not have access to this module.");
  }

  function renderPage() {
    if (allowedPages.indexOf(page) < 0) {
      return (
        <div style={{ padding: 60, textAlign: "center" }}>
          <div style={{ fontSize: 48, marginBottom: 16 }}>🔒</div>
          <div style={{ fontSize: 20, fontWeight: 700, color: C.t9, marginBottom: 8 }}>Access Restricted</div>
          <div style={{ fontSize: 14, color: C.t5 }}>{"Your role (" + auth.title + ") does not have access to this page."}</div>
        </div>
      );
    }
    switch (page) {
      case "dashboard":    return <Dashboard />;
      case "tickets":      return <Tickets onTicketCreated={addNotification} />;
      case "sla":          return <SLA />;
      case "maintenance":  return <Maintenance />;
      case "inventory":    return <Inventory />;
      case "executive":    return <Executive />;
      default:             return <Dashboard />;
    }
  }

  return (
    <div style={{ display: "flex", height: "100vh", background: C.bg }}>
      <Sidebar
        activePage={page} onNavigate={handleNavigate}
        collapsed={collapsed} onCollapse={function() { setCollapsed(!collapsed); }}
        allowedPages={allowedPages} onLogout={handleLogout}
      />

      <div style={{ flex: 1, display: "flex", flexDirection: "column", overflow: "hidden" }}>

        {/* Top bar */}
        <div style={{ height: 56, borderBottom: "1px solid " + C.border, background: C.white,
                      display: "flex", alignItems: "center", justifyContent: "space-between",
                      padding: "0 24px", flexShrink: 0 }}>

          <div style={{ display: "flex", alignItems: "center", gap: 8, background: C.bg,
                        borderRadius: 8, padding: "6px 12px", width: 360 }}>
            <Search size={14} color={C.t4} />
            <input placeholder="Search assets, tickets, or documentation…"
              style={{ border: "none", background: "transparent", outline: "none", fontSize: 13, color: C.t7, width: "100%" }} />
          </div>

          <div style={{ display: "flex", alignItems: "center", gap: 16 }}>

            {/* ── NOTIFICATION BELL ── */}
            <div style={{ position: "relative" }}>
              <button onClick={function() { setBellOpen(!bellOpen); setUnread(0); setNotifs(function(ns) { return ns.map(function(n) { return Object.assign({}, n, { read: true }); }); }); }}
                style={{ background: "none", border: "none", cursor: "pointer", padding: 4,
                          display: "flex", alignItems: "center", justifyContent: "center", position: "relative" }}>
                <Bell size={18} color={unread > 0 ? C.brand : C.t6} />
                {unread > 0 && (
                  <div style={{ position: "absolute", top: 0, right: 0, minWidth: 16, height: 16,
                                borderRadius: 8, background: C.rose, border: "2px solid " + C.white,
                                display: "flex", alignItems: "center", justifyContent: "center",
                                fontSize: 9, fontWeight: 700, color: "#fff", padding: "0 3px" }}>
                    {unread > 9 ? "9+" : unread}
                  </div>
                )}
                {unread === 0 && (
                  <div style={{ position: "absolute", top: 2, right: 2, width: 7, height: 7,
                                borderRadius: "50%", background: C.border, border: "2px solid " + C.white }} />
                )}
              </button>

              {/* Notification panel */}
              {bellOpen && (
                <div style={{ position: "absolute", top: 40, right: 0, width: 340, zIndex: 200,
                              background: C.white, border: "1px solid " + C.border,
                              borderRadius: 12, boxShadow: "0 8px 32px rgba(0,0,0,0.12)", overflow: "hidden" }}>
                  <div style={{ padding: "14px 16px", borderBottom: "1px solid " + C.borderLight,
                                display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                    <span style={{ fontSize: 14, fontWeight: 600, color: C.t9 }}>Notifications</span>
                    <button onClick={function() { setBellOpen(false); }}
                      style={{ background: "none", border: "none", cursor: "pointer", padding: 2 }}>
                      <X size={14} color={C.t5} />
                    </button>
                  </div>
                  {notifs.length === 0 ? (
                    <div style={{ padding: "24px 16px", textAlign: "center", color: C.t5, fontSize: 13 }}>
                      No notifications yet.<br />
                      <span style={{ fontSize: 12, color: C.t4 }}>Create a ticket to see alerts here.</span>
                    </div>
                  ) : notifs.map(function(n) {
                    return (
                      <div key={n.id} style={{ padding: "12px 16px", borderBottom: "1px solid " + C.borderLight,
                                               background: n.read ? "transparent" : C.brandLight }}>
                        <div style={{ fontSize: 13, color: C.t9, lineHeight: 1.4 }}>{n.msg}</div>
                        <div style={{ fontSize: 11, color: C.t4, marginTop: 3 }}>{n.ts}</div>
                      </div>
                    );
                  })}
                  {notifs.length > 0 && (
                    <div style={{ padding: "10px 16px", borderTop: "1px solid " + C.borderLight, textAlign: "center" }}>
                      <button onClick={function() { setNotifs([]); setUnread(0); setBellOpen(false); }}
                        style={{ background: "none", border: "none", cursor: "pointer",
                                  fontSize: 12, color: C.t5 }}>
                        Clear all
                      </button>
                    </div>
                  )}
                </div>
              )}
            </div>

            <div style={{ position: "relative" }}>
              <button onClick={function() { setSettingsOpen(!settingsOpen); setBellOpen(false); }}
                style={{ background: "none", border: "none", cursor: "pointer", padding: 4,
                          display: "flex", alignItems: "center", justifyContent: "center" }}>
                <Settings size={18} color={settingsOpen ? C.brand : C.t6} />
              </button>
              {settingsOpen && (
                <div style={{ position: "absolute", top: 40, right: 0, width: 300, zIndex: 200,
                              background: C.white, border: "1px solid " + C.border,
                              borderRadius: 12, boxShadow: "0 8px 32px rgba(0,0,0,0.12)", overflow: "hidden" }}>
                  <div style={{ padding: "14px 16px", borderBottom: "1px solid " + C.borderLight,
                                display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                    <span style={{ fontSize: 14, fontWeight: 600, color: C.t9 }}>Settings</span>
                    <button onClick={function() { setSettingsOpen(false); }}
                      style={{ background: "none", border: "none", cursor: "pointer", padding: 2 }}>
                      <X size={14} color={C.t5} />
                    </button>
                  </div>
                  <div style={{ padding: "12px 16px" }}>
                    <div style={{ fontSize: 11, fontWeight: 600, color: C.t5, textTransform: "uppercase",
                                  letterSpacing: 0.5, marginBottom: 10 }}>Account</div>
                    <div style={{ marginBottom: 10 }}>
                      <div style={{ fontSize: 13, color: C.t9, fontWeight: 500 }}>{auth.user.name}</div>
                      <div style={{ fontSize: 12, color: C.t5 }}>{auth.user.email}</div>
                      <div style={{ fontSize: 12, color: C.t5 }}>{auth.title} · {auth.user.dept}</div>
                    </div>
                    <div style={{ fontSize: 11, color: C.t4, marginBottom: 4 }}>Experience: {auth.user.exp} yrs · Shift: {auth.user.shift}</div>
                  </div>
                  <div style={{ borderTop: "1px solid " + C.borderLight, padding: "12px 16px" }}>
                    <div style={{ fontSize: 11, fontWeight: 600, color: C.t5, textTransform: "uppercase",
                                  letterSpacing: 0.5, marginBottom: 10 }}>Dashboard Access</div>
                    {(auth.pages || []).map(function(pg) {
                      return (
                        <div key={pg} style={{ display: "flex", alignItems: "center", gap: 8,
                                               marginBottom: 6, padding: "4px 8px", borderRadius: 6,
                                               background: page === pg ? C.brandLight : "transparent",
                                               cursor: "pointer" }}
                             onClick={function() { if ((auth.pages||[]).indexOf(pg)>=0){setPage(pg);} setSettingsOpen(false); }}>
                          <div style={{ width: 6, height: 6, borderRadius: "50%",
                                        background: page === pg ? C.brand : C.t4 }} />
                          <span style={{ fontSize: 12, color: page === pg ? C.brand : C.t7,
                                          textTransform: "capitalize" }}>{pg}</span>
                        </div>
                      );
                    })}
                  </div>
                  <div style={{ borderTop: "1px solid " + C.borderLight, padding: "12px 16px" }}>
                    <div style={{ fontSize: 11, fontWeight: 600, color: C.t5, textTransform: "uppercase",
                                  letterSpacing: 0.5, marginBottom: 8 }}>Preferences</div>
                    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center",
                                  marginBottom: 6 }}>
                      <span style={{ fontSize: 12, color: C.t7 }}>Email notifications</span>
                      <div style={{ width: 34, height: 18, borderRadius: 9, background: C.brand,
                                    display: "flex", alignItems: "center", justifyContent: "flex-end",
                                    padding: "0 2px", cursor: "pointer" }}>
                        <div style={{ width: 14, height: 14, borderRadius: "50%", background: "#fff" }} />
                      </div>
                    </div>
                    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                      <span style={{ fontSize: 12, color: C.t7 }}>AI breach alerts</span>
                      <div style={{ width: 34, height: 18, borderRadius: 9, background: C.brand,
                                    display: "flex", alignItems: "center", justifyContent: "flex-end",
                                    padding: "0 2px", cursor: "pointer" }}>
                        <div style={{ width: 14, height: 14, borderRadius: "50%", background: "#fff" }} />
                      </div>
                    </div>
                  </div>
                  <div style={{ borderTop: "1px solid " + C.borderLight, padding: "10px 16px",
                                display: "flex", gap: 8 }}>
                    <button onClick={function() { setSettingsOpen(false); handleLogout(); }}
                      style={{ flex: 1, padding: "7px", borderRadius: 6, border: "1px solid #FECACA",
                                background: "#FEF2F2", color: C.rose, fontSize: 12, fontWeight: 500,
                                cursor: "pointer" }}>
                      Sign Out
                    </button>
                    <button onClick={function() { setSettingsOpen(false); }}
                      style={{ flex: 1, padding: "7px", borderRadius: 6, border: "1px solid " + C.border,
                                background: C.bg, color: C.t7, fontSize: 12, fontWeight: 500,
                                cursor: "pointer" }}>
                      Close
                    </button>
                  </div>
                </div>
              )}
            </div>
            <div style={{ width: 1, height: 24, background: C.border }} />

            {/* User info */}
            <div style={{ textAlign: "right" }}>
              <div style={{ fontSize: 13, fontWeight: 600, color: C.t9 }}>{auth.user.name}</div>
              <div style={{ fontSize: 11, color: C.t5 }}>{auth.title}</div>
            </div>
            <div style={{ width: 34, height: 34, borderRadius: "50%", display: "flex", alignItems: "center",
                          justifyContent: "center", fontSize: 12, fontWeight: 700, color: "#fff",
                          background: auth.color || C.brand, position: "relative", cursor: "pointer" }}
                 title={"Logged in as " + auth.user.name + " · " + auth.title}>
              {auth.user.avatar}
              <div style={{ position: "absolute", bottom: -1, right: -1, width: 10, height: 10,
                            borderRadius: "50%", background: "#22C55E", border: "2px solid " + C.white }} />
            </div>

            <button onClick={handleLogout}
              style={{ display: "flex", alignItems: "center", gap: 5, padding: "6px 10px",
                        borderRadius: 6, fontSize: 12, fontWeight: 500, background: C.bg,
                        color: C.rose, border: "1px solid " + C.border, cursor: "pointer" }}>
              <LogOut size={12} /> Logout
            </button>
          </div>
        </div>

        {/* Page content */}
        <div style={{ flex: 1, overflow: "auto", padding: 24 }}>
          {renderPage()}
          <div style={{ marginTop: 24, paddingTop: 16, borderTop: "1px solid " + C.borderLight,
                        display: "flex", justifyContent: "space-between", fontSize: 12, color: C.t4 }}>
            <span>{"© 2025 OpsIntel — AI-Driven IT Operations · " + auth.user.name + " (" + auth.title + ")"}</span>
            <div style={{ display: "flex", gap: 16 }}>
              <span style={{ cursor: "pointer" }}>Support</span>
              <span style={{ cursor: "pointer" }}>Terms</span>
              <span style={{ cursor: "pointer" }}>Privacy</span>
            </div>
          </div>
        </div>
      </div>

      {/* Click-away to close bell */}
      {settingsOpen && <div onClick={function() { setSettingsOpen(false); }}
        style={{ position: "fixed", inset: 0, zIndex: 100 }} />}
      {bellOpen && <div onClick={function() { setBellOpen(false); }}
        style={{ position: "fixed", inset: 0, zIndex: 100 }} />}
    </div>
  );
}

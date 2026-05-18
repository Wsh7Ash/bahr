
export default function BahrDashboard() {
  return <div className="min-h-screen bg-blue-50">
    <header className="bg-blue-800 text-white p-4 text-xl font-bold">Bahr - Water Budget Simulator</header>
    <main className="p-4 max-w-6xl mx-auto">
      <div className="grid grid-cols-3 gap-4 mb-6">
        {[["Jordan River Basin", "18,400 km2", "250 mm/yr"], ["Tigris-Euphrates", "879,000 km2", "200 mm/yr"], ["Nile Basin", "3,349,000 km2", "600 mm/yr"]].map(([n,a,p]) =>
          <div key={n} className="bg-white rounded-lg shadow p-4 hover:shadow-md cursor-pointer">
            <div className="font-semibold">{n}</div><div className="text-gray-500 text-sm">{a}</div><div className="text-blue-600 font-bold">{p}</div>
          </div>)}
      </div>
      <div className="grid grid-cols-2 gap-4">
        <div className="bg-white rounded-lg shadow p-4">
          <h3 className="font-semibold mb-2">Scenario Builder</h3>
          <div className="space-y-2">
            {["Climate Change (%)", "Population Growth (%)", "Irrigation Efficiency (%)"].map(label =>
              <div key={label}><label className="text-sm text-gray-600">{label}</label><input className="w-full border rounded p-2" type="number" /></div>)}
            <button className="bg-blue-600 text-white w-full p-2 rounded hover:bg-blue-700">Run Simulation</button>
          </div>
        </div>
        <div className="bg-white rounded-lg shadow p-4">
          <h3 className="font-semibold mb-2">Water Balance</h3>
          <div className="space-y-3">
            {[["Precipitation", "2,500 M m3"], ["Evapotranspiration", "1,800 M m3"], ["Runoff", "400 M m3"], ["Recharge", "300 M m3"]].map(([k,v],i) =>
              <div key={k} className="flex justify-between"><span>{k}</span><span className={"font-bold " + (i===0?"text-blue-600":"text-gray-600")}>{v}</span></div>)}
          </div>
        </div>
      </div>
    </main>
  </div>;
}
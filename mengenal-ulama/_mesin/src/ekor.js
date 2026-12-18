window.ready=(async()=>{
  const topo=await (await fetch('node_modules/world-atlas/countries-50m.json')).json();
  countries=topojson.feature(topo,topo.objects.countries);for(const f of countries.features)byId[f.id]=f;graticule=d3.geoGraticule10();
  const fl=['700 40px Amiri','400 40px Amiri','700 40px Playfair','600 40px Playfair','italic 400 40px Playfair','italic 600 40px Playfair','400 40px Poppins','500 40px Poppins','600 40px Poppins'];
  await Promise.all(fl.map(f=>document.fonts.load(f,f.includes('Amiri')?'اللهُ':'Aa')));
  return true;
})();
</script></body></html>

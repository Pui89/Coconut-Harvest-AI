// PUI89 Coconut Harvest AI — tracked chassis concept geometry
// Document: PUI89-CHAI-MECH-PACK-002 | Revision: 0.1
// STATUS: CONCEPT ONLY. NOT A MANUFACTURING CAD MODEL.
// All dimensions below are editable illustrative envelope parameters.
// Do not use for fabrication, load calculations, safety or procurement.

$fn = 48;
show_labels = false;

// Illustrative envelope parameters (mm; not validated dimensions)
chassis_L = 2500;
chassis_W = 1320;
chassis_H = 820;
track_outer_W = 330;
track_length = 1900;
track_height = 620;
track_belt_thickness = 95;
roller_count = 6;
roller_d = 210;
drive_sprocket_d = 270;
idler_d = 260;
track_z = chassis_W/2 + track_outer_W/2 - 30;
ground_y = 0;
track_center_y = track_height/2 + ground_y;
outrigger_spread = 3300;
outrigger_reach = 720;
boom_base_y = 1450;
boom_section_1_L = 1700;
boom_section_2_L = 1200;

module rounded_box(size=[100,100,100], r=20) {
  hull() for (x=[r,size[0]-r], y=[r,size[1]-r], z=[r,size[2]-r])
    translate([x,y,z]) sphere(r=r);
}
module roller(x,y,z,d=roller_d,w=track_belt_thickness) {
  rotate([90,0,0]) translate([0,0,0])
    color([0.18,0.22,0.25]) cylinder(d=d,h=w,center=true);
  rotate([90,0,0]) color([0.55,0.62,0.67])
    translate([0,0,0]) cylinder(d=d*0.38,h=w+4,center=true);
}
module track_module(zsign=1) {
  z = zsign*track_z;
  // Concept continuous belt: hull around front/rear end wheels.
  color([0.07,0.09,0.10])
  hull() {
    translate([-track_length/2+idler_d/2,track_center_y,z])
      rotate([90,0,0]) cylinder(d=idler_d+track_belt_thickness,h=track_belt_thickness,center=true);
    translate([ track_length/2-drive_sprocket_d/2,track_center_y,z])
      rotate([90,0,0]) cylinder(d=drive_sprocket_d+track_belt_thickness,h=track_belt_thickness,center=true);
  }
  // End wheel hubs and rollers, all shown as simplified cylinders.
  roller(-track_length/2+idler_d/2,track_center_y,z,idler_d);
  roller(track_length/2-drive_sprocket_d/2,track_center_y,z,drive_sprocket_d);
  for(i=[0:roller_count-1]) {
    x=-track_length/2+idler_d+100+i*(track_length-idler_d-drive_sprocket_d-200)/(roller_count-1);
    roller(x,track_center_y,z,roller_d);
  }
  // Simplified tread lugs; pattern is visual only, not belt tooth geometry.
  for(i=[0:23]) {
    x=-track_length/2+100+i*(track_length-200)/23;
    translate([x,ground_y+22,z])
      color([0.12,0.15,0.17]) cube([42,38,track_belt_thickness+12],center=true);
  }
}
module outrigger(xsign=1,zsign=1) {
  x=xsign*(chassis_L/2-220);
  z=zsign*(chassis_W/2-80);
  color([0.60,0.68,0.73]) translate([x+xsign*outrigger_reach/2,700,z])
    cube([outrigger_reach,110,100],center=true);
  color([0.22,0.28,0.33]) translate([x+xsign*outrigger_reach,360,z])
    cube([100,680,100],center=true);
  color([0.45,0.52,0.58]) translate([x+xsign*outrigger_reach,35,z])
    cylinder(d=360,h=70,center=true);
}
module chassis() {
  color([0.12,0.42,0.45]) translate([0,900,0])
    rounded_box([chassis_L,chassis_H,chassis_W],70);
  // Low-mounted battery / powertrain mass placeholders.
  color([0.16,0.20,0.24]) translate([-450,700,0])
    rounded_box([780,360,900],45);
  color([0.38,0.45,0.50]) translate([420,650,0])
    rounded_box([850,220,820],35);
  // Protective top deck / service panel.
  color([0.25,0.32,0.36]) translate([0,1370,0])
    cube([chassis_L-180,65,chassis_W-160],center=true);
}
module boom_concept() {
  color([0.22,0.29,0.34]) translate([0,boom_base_y,0])
    cylinder(d=760,h=160,center=true);
  color([0.12,0.42,0.45]) translate([0,boom_base_y+300,0])
    cube([520,600,520],center=true);
  // Stowed/low-angle simplified boom sections.
  color([0.18,0.24,0.28]) translate([720,boom_base_y+520,0])
    rotate([0,0,-18]) cube([boom_section_1_L,230,260],center=true);
  color([0.60,0.68,0.73]) translate([1800,boom_base_y+850,0])
    rotate([0,0,-18]) cube([boom_section_2_L,145,170],center=true);
  color([0.78,0.48,0.20]) translate([2500,boom_base_y+1080,0])
    sphere(d=230);
}
module sensor_mast() {
  color([0.20,0.26,0.30]) translate([-chassis_L/2+360,boom_base_y+180,0])
    cube([100,460,100],center=true);
  color([0.10,0.25,0.34]) translate([-chassis_L/2+360,boom_base_y+430,0])
    cube([220,130,180],center=true);
}

module assembly() {
  chassis();
  track_module(-1);
  track_module(1);
  for(xs=[-1,1]) for(zs=[-1,1]) outrigger(xs,zs);
  boom_concept();
  sensor_mast();
}
assembly();

// Coordinate axes (visual orientation only)
%color([1,0,0,0.45]) cube([chassis_L+600,3,3],center=true);
%color([0,1,0,0.45]) cube([3,3,chassis_W+1200],center=true);

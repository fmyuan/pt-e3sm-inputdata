#!/usr/bin/env python
# coding: utf-8

"""Generate ATS ExodusII mesh that is identical to an ELM column"""

import sys,os
import numpy as np
import h5py
from copy import deepcopy

# This is the standard path for ATS's source directory
#os.environ['ATS_SRC_DIR']='/Users/f9y/mygithub/ATS_REPOS/COMPASS-ELM-ATS/amanzi/src/physics/ats'
os.environ['SEACAS_DIR']='/Users/f9y/micromamba/amanzi-ats-tools/seacas-exodus'
sys.path.append(os.path.join(os.environ['SEACAS_DIR'],'lib'))
import exodus3
os.environ['WW_DIR']='/Users/f9y/mygithub/ATS_REPOS/COMPASS-ELM-ATS/watershed_workflow'
  
try:
    #import watershed_workflow
    import watershed_workflow.mesh as meshing_ats
except ImportError:
    try:
        sys.path.append(os.path.join(os.environ['WW_DIR'],'watershed_workflow','mesh'))
        import mesh as meshing_ats
    except ImportError:
        sys.path.append(os.path.join('/Users/f9y/mygithub/ATS_REPOS/watershed_workflow', \
                                     'watershed_workflow','mesh'))
        import mesh as meshing_ats

#single column of 0.1x0.1km
"""
ywidth = 100.0
x = np.array([0.0, 100.0],'d')
elv = np.array([5.5, 4.0], 'd')
"""
# set up the surface mesh, which is 5 single column of surface area of 100 m x100 m
# TODO - read-in latixy/longxy/topo from 'surfdata.nc' and do some lat/lon<->x/y conversion
#    - ETC: this can be done with WW straightforwardly
"""
x = np.array([0.0, 100.0, 200.0, 300.0, 400.0, 500.0],'d')
elv = np.array([5.0, 4.0, 3.0, 2.0, 1.0, 0.0], 'd')
ywidth = np.ones_like(x)*100.0
latc = np.array([41.7505, 41.7505, 41.7505, 41.7505, 41.7505],'d')
lonc = np.array([276.7505, 276.7515, 276.7525, 276.7535, 276.7545], 'd')
"""

# FME TEMPEST 2d transect mesh, which is 110 single column of surface area of 5mx5m
# it could be done by read-in a .csv file.
""""""
ywidth = 5.0
x = np.array([0,5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95,100, \
              105,110,115,120,125,130,135,140,145,150,155,160,165,170,175,180,185,190,195,200, \
              205,210,215,220,225,230,235,240,245,250,255,260,265,270,275,280,285,290,295,300, \
              305,310,315,320,325,330,335,340,345,350,355,360,365,370,375,380,385,390,395,400, \
              405,410,415,420,425,430,435,440,445,450,455,460,465,470,475,480,485,490,495,500, \
              505,510,515,520,525,530,535,540,545,550], 'd')
elv = np.array([5.928725719,7.684549809,7.684549809,10.44994926,10.44994926, \
                10.44994926,10.28713322,10.28713322,9.041090965,9.041090965, \
                9.041090965,7.968013287,7.968013287,7.968013287,7.949603558, \
                7.949603558,7.369748116,7.369748116,7.369748116,6.619918346, \
                6.619918346,6.40005064,6.140310287,6.140310287,5.439850807, \
                5.439850807,5.439850807,4.42961216,4.42961216,3.979708195, \
                4.158915997,4.158915997,3.319620132,3.319620132,2.504986286, \
                2.349324703,2.349324703,1.934007287,1.260437131,0.899600208, \
                0.500280082,0.500280082,0.518239498,0.444148928,0.444148928, \
                0.310068965,0.120093837,0.03994659,0.149989188,0.149989188, \
                0.130099535,0.266325474,0.17209363,0.17209363,0.430608124, \
                0.450624019,0.280581057,0.561076939,0.561076939,0.227149785, \
                0.37964052,0.37964052,0.344920576,0.349661797,0.409951836, \
                0.440762758,0.440762758,0.547970831,0.140034392,0.140034392, \
                0.067026392,0.067026392,0.066911057,0.255801648,0.255801648, \
                0.036286131,0.14028585,0.14028585,0.240036875,0.240036875, \
                0.317082435,0.850632846,0.850632846,0.386627734,0.386627734, \
                0.386627734,0.429962695,0.429962695,0.449939907,0.449939907, \
                0.449939907,0.480018884,0.480018884,0.480018884,0.537275672, \
                0.537275672,0.409960508,0.409960508,0.409960508,0.390062124, \
                0.390062124,0.51285255,0.477470964,0.477470964,0.010256663, \
                0.010256663,0.01,0.01,0.01,0.01,0.01], 'd')
# submerged (ocean): 0, low-marsh: 1, high-marsh: 2, upland: 3
topo_class = np.array([3,3,3,3,3,3,3,3,3,3, \
                 3,3,3,3,3,3,3,3,3,3, \
                 3,3,3,3,3,3,3,3,3,3, \
                 3,3,3,3,3,3,3,3,3,3, \
                 2,2,1,1,1,1,1,2,2,1, \
                 2,2,2,2,2,1,1,2,2,2, \
                 2,2,2,2,1,1,2,1,1,1, \
                 1,1,1,1,1,1,1,2,2,2, \
                 2,2,2,2,2,2,2,2,2,2, \
                 2,2,2,2,2,2,2,2,2,2, \
                 2,1,1,0,0,0,0,0,0,0], 'i')

#surface cell mid-points.
latc = np.array([38.87287986, 38.87291576, 38.87295166, 38.87298756, 38.87302347, 
    38.87305937, 38.87309527, 38.87313117, 38.87316707, 38.87320297, 
    38.87323887, 38.87327477, 38.87331067, 38.87334657, 38.87338247, 
    38.87341837, 38.87345427, 38.87349017, 38.87352607, 38.87356197, 
    38.87359787, 38.87363377, 38.87366967, 38.87370557, 38.87374148, 
    38.87377738, 38.87381328, 38.87384918, 38.87388508, 38.87392098, 
    38.87395688, 38.87399278, 38.87402868, 38.87406458, 38.87410048, 
    38.87413638, 38.87417228, 38.87420818, 38.87424408, 38.87427998, 
    38.87431588, 38.87435178, 38.87438768, 38.87442358, 38.87445948, 
    38.87449538, 38.87453128, 38.87456718, 38.87460308, 38.87463898, 
    38.87467488, 38.87471078, 38.87474668, 38.87478258, 38.87481848, 
    38.87485438, 38.87489028, 38.87492618, 38.87496208, 38.87499798, 
    38.87503388, 38.87506978, 38.87510568, 38.87514158, 38.87517748, 
    38.87521338, 38.87524928, 38.87528518, 38.87532108, 38.87535698, 
    38.87539288, 38.87542878, 38.87546468, 38.87550058, 38.87553648, 
    38.87557238, 38.87560828, 38.87564418, 38.87568008, 38.87571598, 
    38.87575188, 38.87578778, 38.87582368, 38.87585958, 38.87589548, 
    38.87593138, 38.87596728, 38.87600318, 38.87603908, 38.87607498, 
    38.87611088, 38.87614678, 38.87618268, 38.87621858, 38.87625448, 
    38.87629038, 38.87632628, 38.87636218, 38.87639807, 38.87643397, 
    38.87646987, 38.87650577, 38.87654167, 38.87657757, 38.87661347, 
    38.87664937, 38.87668527, 38.87672117, 38.87675707, 38.87679297],'d')

lonc = np.array([283.44742766, 283.44746246, 283.44749726, 283.44753206, 283.44756685, 
    283.44760165, 283.44763645, 283.44767124, 283.44770604, 283.44774084, 
    283.44777564, 283.44781043, 283.44784523, 283.44788003, 283.44791483, 
    283.44794962, 283.44798442, 283.44801922, 283.44805402, 283.44808881, 
    283.44812361, 283.44815841, 283.44819321, 283.44822801, 283.4482628, 
    283.4482976, 283.4483324, 283.4483672, 283.448402, 283.44843679, 
    283.44847159, 283.44850639, 283.44854119, 283.44857599, 283.44861078, 
    283.44864558, 283.44868038, 283.44871518, 283.44874998, 283.44878478, 
    283.44881957, 283.44885437, 283.44888917, 283.44892397, 283.44895877, 
    283.44899357, 283.44902837, 283.44906317, 283.44909796, 283.44913276, 
    283.44916756, 283.44920236, 283.44923716, 283.44927196, 283.44930676, 
    283.44934156, 283.44937636, 283.44941115, 283.44944595, 283.44948075, 
    283.44951555, 283.44955035, 283.44958515, 283.44961995, 283.44965475, 
    283.44968955, 283.44972435, 283.44975915, 283.44979395, 283.44982875, 
    283.44986355, 283.44989834, 283.44993314, 283.44996794, 283.45000274, 
    283.45003754, 283.45007234, 283.45010714, 283.45014194, 283.45017674, 
    283.45021154, 283.45024634, 283.45028114, 283.45031594, 283.45035074, 
    283.45038554, 283.45042034, 283.45045514, 283.45048994, 283.45052474, 
    283.45055954, 283.45059434, 283.45062914, 283.45066394, 283.45069874, 
    283.45073354, 283.45076834, 283.45080315, 283.45083795, 283.45087275, 
    283.45090755, 283.45094235, 283.45097715, 283.45101195, 283.45104675, 
    283.45108155, 283.45111635, 283.45115115, 283.45118595, 283.45122075],'d')

""""""

elvc = elv[:-1]+np.diff(elv)/2.0
ng = x.size-1

# using from_Transect extrudes the x,elv line in the y-direction to
# create 1 cell in y.  This results in a single cell.
m2 = meshing_ats.Mesh2D.from_Transect(x, elv, width=ywidth)
m2 = m2.partition(1, True)

# layer extrusion
# -- data structures needed for extrusion
layer_types = []
layer_data = []
layer_ncells = []
layer_mat_ids = []

# -- standard soil layers from ELM's 15-layer column--
#  variable layer thickness
#  15 layers
#  mat-id for each top 10 layer and 1 for rest 5 layers (called bedrock in ELM)
ncells = 15
jidx = np.array(range(ncells))+1 
zsoi = 0.025*(np.exp(0.5*(jidx-0.5))-1.0)       #ELM soil layer node depths - somewhere inside a layer but not centroid
dzsoi= np.zeros_like(zsoi)
dzsoi[0] = 0.5*(zsoi[0]+zsoi[1])                #thickness b/n two vertical interfaces (vertices)
for j in range(1,ncells-1):
    dzsoi[j]= 0.5*(zsoi[j+1]-zsoi[j-1])
dzsoi[ncells-1] = zsoi[ncells-1]-zsoi[ncells-2]

nlevsoi = 10
z = 0.0
for j in range(ncells):
    z = z - dzsoi[j]
    print('j, z, z_centroid: ', j, z, z+dzsoi[j]/2.0)
    layer_types.append("constant")
    layer_data.append(dzsoi[j])
    layer_ncells.append(1)
    if j<nlevsoi:
        layer_mat_ids.append(1001+j)
    else:
        layer_mat_ids.append(1001+nlevsoi)


# Extrude the 3D model with this structure and write to file
meshing_ats.Mesh3D.summarizeExtrusion(layer_types, 
                                      layer_data, 
                                      layer_ncells, 
                                      layer_mat_ids)

m3 = meshing_ats.Mesh3D.extruded_Mesh2D(m2, layer_types, 
                                        layer_data,                               # here 'layer_data' shall be 'z', depth of vertical vertices 
                                        layer_ncells, 
                                        layer_mat_ids)

if ng==1:
    if os.path.exists('soilcolumn_elm4ats.exo'):
        os.remove('soilcolumn_elm4ats.exo')
    m3.writeExodus("soilcolumn_elm4ats.exo", 'one block')
elif ng>1:
    if os.path.exists('hillslope_elm4ats.exo'):
        os.remove('hillslope_elm4ats.exo')
    m3.writeExodus("hillslope_elm4ats.exo",'one block')
    
# surface cell longitude, latitude, elevation. This is useful since ats_mesh is in metrics
with h5py.File('surface_xyz.h5', 'w') as fid:
    grp1 = fid.create_group('longitude.cell.0')
    grp1.create_dataset('0', data=lonc)

    grp2 = fid.create_group('latitude.cell.0')
    grp2.create_dataset('0', data=latc)

    grp3 = fid.create_group('elevation.cell.0')
    grp3.create_dataset('0', data=elvc)


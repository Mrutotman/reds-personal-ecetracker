import sys; sys.path.insert(0,'/tmp'); from grc import grc
S=480000
fsrc=lambda f,rep='True':('blocks_file_source','source',dict(type='complex',file=f,repeat=rep,vlen=1,begin_tag='pmt.PMT_NIL'),16,110)
thr=('blocks_throttle2','throttle',dict(type='complex',samples_per_second='samp_rate',vlen=1),250,110)
fq=lambda n,t,bw,x,y,typ='complex',fc='0',pos='':('qtgui_freq_sink_x',n,dict(type=typ,name=f'"{t}"',fftsize=4096,wintype='window.WIN_BLACKMAN_hARRIS',fc=fc,bw=bw,ymin=-120,ymax=10,average=0.1,nconnections=1,gui_hint=pos,freqhalf='True' if typ=='complex' else 'False'),x,y)
wf=lambda n,t,bw,x,y,pos='':('qtgui_waterfall_sink_x',n,dict(type='complex',name=f'"{t}"',fftsize=1024,fc=0,bw=bw,int_min=-100,int_max=0,nconnections=1,gui_hint=pos),x,y)
grc('band.grc','band','Lab 1: what is on the air?',dict(samp_rate=S),[fsrc('band.iq'),thr,fq('spectrum','Spectrum','samp_rate',500,60,pos='0,0'),wf('waterfall','Waterfall','samp_rate',500,180,'1,0')],[('source','throttle'),('throttle','spectrum'),('throttle','waterfall')])
rx=[('freq_xlating_fir_filter_xxx','tuner',dict(type='ccf',center_freq='freq',samp_rate='samp_rate',decim=10,taps='firdes.low_pass(1, samp_rate, 8000, 4000)'),500,300),
    ('analog_nbfm_rx','nbfm',dict(audio_rate=48000,quad_rate=48000,tau='75e-6',max_dev='5e3'),760,300),('blocks_multiply_const_vxx','volume',dict(type='float',const='0.4',vlen=1),950,300),
    fq('audio_spectrum','Audio spectrum',48000,1100,360,'float',pos='2,0')]
grc('solutions/band.grc','band_solution','Lab 1: receiver',dict(samp_rate=S,freq=62500),[fsrc('band.iq'),thr,fq('spectrum','Spectrum','samp_rate',500,60,pos='0,0'),wf('waterfall','Waterfall','samp_rate',500,180,'1,0'),*rx,('audio_sink','speaker',dict(samp_rate=48000,device_name='',ok_to_block='True'),1100,260),('import','import_firdes',dict(imports='from gnuradio.filter import firdes'),16,420)],
    [('source','throttle'),('throttle','spectrum'),('throttle','waterfall'),('throttle','tuner'),('tuner','nbfm'),('nbfm','volume'),('volume','speaker'),('volume','audio_spectrum')])
# lab 3: symbols through noise, bit errors
def ber(path,id,title,con,k,snr):
    grc(path,id,title,dict(samp_rate=200000,k=k),[('variable_constellation','con',dict(comment='Points of the constellation: average power 1',type='calcdist',sym_map=con[1],const_points=con[0],rot_sym=4,dims=1,precision=8,soft_dec_lut='None',normalization='digital.constellation.POWER_NORMALIZATION'),420,12),
     ('variable_qtgui_range','ebn0',dict(label='Eb/N0 in dB',value=snr,start=0,stop=16,step=.5,widget='counter_slider',rangeType='float',min_len=200,gui_hint='0,0'),640,12),
     ('analog_random_source_x','bits',dict(type='byte',min=0,max='2**k',num_samps=1000003,repeat='True'),16,250),('blocks_throttle2','throttle',dict(type='byte',samples_per_second='samp_rate',vlen=1),190,265),
     ('digital_constellation_encoder_bc','mapper',dict(constellation='con'),370,270),('analog_noise_source_x','noise',dict(type='complex',noise_type='analog.GR_GAUSSIAN',amp='10 ** (-(ebn0 + 10 * math.log10(k)) / 20)',seed=1),370,390),('blocks_add_xx','channel',dict(type='complex',num_inputs=2,vlen=1),620,290),
     ('digital_constellation_decoder_cb','decider',dict(constellation='con'),760,300),('blocks_unpack_k_bits_bb','unpack_rx',dict(k='k'),1010,300),('blocks_unpack_k_bits_bb','unpack_tx',dict(k='k'),1010,430),
     ('blocks_xor_xx','compare',dict(type='byte',num_inputs=2,vlen=1),1200,340),('blocks_uchar_to_float','to_float',{},1330,350),('blocks_moving_average_xx','average',dict(type='float',length=1000000,scale='1e-6',max_iter=4000,vlen=1),1470,330),
     ('qtgui_number_sink','meter',dict(name='"Bit error rate, mean of 1,000,000 bits"',type='float',autoscale='False',avg=0,graph_type='qtgui.NUM_GRAPH_NONE',nconnections=1,min=0,max=1,update_time='0.10',label1='BER',factor1=1,gui_hint='1,0'),1680,320),
     ('qtgui_const_sink_x','picture',dict(type='complex',name='"Received symbols"',size=1024,xmin=-2,xmax=2,ymin=-2,ymax=2,nconnections=1,gui_hint='2,0'),760,170),('import','import_math',dict(imports='import math'),16,560)],
     [('bits','throttle'),('throttle','mapper'),('mapper','channel'),('noise',0,'channel',1),('channel','decider'),('channel','picture'),('decider','unpack_rx'),('throttle','unpack_tx'),('unpack_rx','compare'),('unpack_tx',0,'compare',1),('compare','to_float'),('to_float','average'),('average','meter')])
Q=('[-1-1j, 1-1j, -1+1j, 1+1j]','[0, 1, 2, 3]'); L=[-3,-1,3,1]      # Gray: neighbors differ in one bit
Q16=('['+', '.join(f"{L[v>>2]}{L[v&3]:+d}j" for v in range(16))+']',str(list(range(16))))
ber('ber.grc','ber','Lab 3: bits through noise',Q,2,6); ber('solutions/ber16.grc','ber16','Lab 3: 16-QAM',Q16,4,10)
# project
base=[fsrc('packet.iq'),thr,fq('spectrum','Spectrum','samp_rate',500,20,pos='0,0')]
cs=lambda n,t,x,y,p:('qtgui_const_sink_x',n,dict(type='complex',name=f'"{t}"',size=1024,xmin=-2,xmax=2,ymin=-2,ymax=2,nconnections=1,gui_hint=p),x,y)
grc('packet.grc','packet','Project: packets',dict(samp_rate=200000,sps=8),[*base,cs('before','Before the receiver',500,140,'0,1')],[('source','throttle'),('throttle','spectrum'),('throttle','before')])
grc('solutions/packet.grc','packet_solution','Project: receiver',dict(samp_rate=200000,sps=8),[fsrc('packet.iq','False'),thr,fq('spectrum','Spectrum','samp_rate',500,20,pos='0,0'),
  ('variable_constellation','con',dict(type='qpsk',normalization='digital.constellation.NO_NORMALIZATION'),420,12) ,('blocks_multiply_const_vxx','gain',dict(type='complex',const=5,vlen=1),420,200),('root_raised_cosine_filter','matched',dict(type='fir_filter_ccf',decim=1,interp=1,gain=1,samp_rate='samp_rate',sym_rate='samp_rate/sps',alpha=.35,ntaps='11*sps'),580,200),
  ('digital_symbol_sync_xx','timing',dict(type='cc',ted_type='digital.TED_GARDNER',constellation='digital.constellation_qpsk().base()',sps='sps',ted_gain=1.0,loop_bw=.045,damping=1.0,max_dev=1.5,osps=1,resamp_type='digital.IR_MMSE_8TAP',nfilters=128,pfb_mf_taps='[]'),760,200),
  ('digital_costas_loop_cc','carrier',dict(w=.0628,order=4,use_snr='False'),1000,200),cs('after','After the receiver',1180,60,'0,1'),('digital_constellation_decoder_cb','decider',dict(constellation='con'),1180,200),('digital_map_bb','quadrant',dict(map='[2, 3, 1, 0]'),1360,200),
  ('digital_diff_decoder_bb','differential',dict(modulus=4,coding='digital.DIFF_DIFFERENTIAL'),1500,200),('digital_map_bb','gray',dict(map='[0, 1, 3, 2]'),1660,200),('blocks_unpack_k_bits_bb','to_bits',dict(k=2),1800,200),('blocks_file_sink','file',dict(type='byte',file='bits.bin',vlen=1,unbuffered='True',append='False'),1940,200)],
  [('source','throttle'),('throttle','spectrum'),('throttle','gain'),('gain','matched'),('matched','timing'),('timing','carrier'),('carrier','after'),('carrier','decider'),('decider','quadrant'),('quadrant','differential'),('differential','gray'),('gray','to_bits'),('to_bits','file')])

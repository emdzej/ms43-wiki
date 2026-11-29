# System Monitoring

91 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_eff_iga_lim_mon2` | constant | `0x70B4D` | `0x0B4D` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_n_max_mtc_lih_thd_mon2` | constant | `0x70C08` | `0x0C08` | scalar | u8 le | `32.0*X` |  | Engine speed threshold for the detection of a fault in the engine speed limitation  ✓ |
| `c_t_tqi_mon2` | constant | `0x70CCD` | `0x0CCD` | scalar | u8 le | `0.04*X` |  | Dead time for torque decrease  ✓ |
| `c_tqi_msr_ofs_mon2` | constant | `0x70D69` | `0x0D69` | scalar | u8 le | `2.0*X` |  |   ✓ |
| `c_tqi_sp_dec_max_mon2` | constant | `0x70D6A` | `0x0D6A` | scalar | u8 le | `0.125*X` |  | Maximum negative gradient of desired indicated engine torque  ✓ |
| `id_ans_mon2__idx` | table | `0x70EB2` | `0x0EB2` | 10 | u8 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `c_fac_tqi_cor_max_mon` | constant | `0x712C8` | `0x12C8` | scalar | u16 le | `0.00012207031*X` |  |   ✓ |
| `c_fac_tqi_cor_min_mon` | constant | `0x712CA` | `0x12CA` | scalar | u16 le | `0.00012207031*X` |  |   ✓ |
| `c_maf_sub_mmv_crlc_mon` | constant | `0x712CC` | `0x12CC` | scalar | u16 le | `0.000015259022*X` |  |   ✓ |
| `c_t_iga_ch_mon` | constant | `0x712CE` | `0x12CE` | scalar | u16 le | `0.04*X` |  |   ✓ |
| `c_tps_slop_mon` | constant | `0x712D0` | `0x12D0` | scalar | u16 le | `0.011764706*X` |  | Slope value of throttle position value used during system monitoring  ✓ |
| `c_v_pvs_is_thd_1_mon` | constant | `0x712D2` | `0x12D2` | scalar | u16 le | `0.0048828125*X` |  | System monitoring threshold for accelerator pedal sensor 1 during idle  ✓ |
| `c_v_pvs_is_thd_2_mon` | constant | `0x712D4` | `0x12D4` | scalar | u16 le | `0.0048828125*X` |  | System monitoring threshold for accelerator pedal sensor 2 during idle  ✓ |
| `c_v_tps_1_lih_mon` | constant | `0x712D6` | `0x12D6` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_v_tps_2_lih_mon` | constant | `0x712D8` | `0x12D8` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_vs_fil_amt_mon` | constant | `0x712DA` | `0x12DA` | scalar | u16 le | `0.0078124999*X` |  |   ✓ |
| `c_can_vb_min_diag_mon` | constant | `0x712F0` | `0x12F0` | scalar | u8 le | `0.10196078*X` |  | Threshold of battery voltage for CAN diagnosis  ✓ |
| `c_eff_iga_lim_mon` | constant | `0x712F1` | `0x12F1` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_n_32_dif_max_mon` | constant | `0x712F2` | `0x12F2` | scalar | u8 le | `32.0*X` |  | Maximum difference between n_32 and the monitoring systems n_32 substitute value  ✓ |
| `c_n_max_etc_lih_mon` | constant | `0x712F3` | `0x12F3` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_mtc_lih_thd_mon` | constant | `0x712F4` | `0x12F4` | scalar | u8 le | `32.0*X` |  | Engine speed threshold for the detection of a fault in the engine speed limitation  ✓ |
| `c_n_min_maf_diag_mon` | constant | `0x712F5` | `0x12F5` | scalar | u8 le | `32.0*X` |  | Minimum engine speed threshold for diagnosis of the MAF signal  ✓ |
| `c_n_tps_min_diag_mon` | constant | `0x712F6` | `0x12F6` | scalar | u8 le | `32.0*X` |  | Minimum engine speed for diagnosis of TPS ratio error  ✓ |
| `c_pv_pvs_slop_mon` | constant | `0x712F7` | `0x12F7` | scalar | u8 le | `0.0094117647*X` |  | Slope value of accelerator pedal value used during system monitoring  ✓ |
| `c_pvs_lih_max_mon` | constant | `0x712F8` | `0x12F8` | scalar | u8 le | `0.390625*X` |  | Maximum pedal position in case of any accelerator pedal error  ✓ |
| `c_t_amt_inh_mon` | constant | `0x712F9` | `0x12F9` | scalar | u8 le | `0.04*X` |  | Delay time for disable of AMT torque demand in diagnostic monitoring  ✓ |
| `c_t_cru_inh_mon` | constant | `0x712FA` | `0x12FA` | scalar | u8 le | `0.04*X` |  | Delay time for disable of cruise control charge demand in system monitoring  ✓ |
| `c_t_max_ctr_amt_diag_mon` | constant | `0x712FB` | `0x12FB` | scalar | u8 le | `0.04*X` |  |   ✓ |
| `c_t_max_state_amt_1_diag_mon` | constant | `0x712FC` | `0x12FC` | scalar | u8 le | `0.04*X` |  | Max Intervention  in shift phase 1 - Diagnostic monitoring  ✓ |
| `c_t_max_state_amt_2_diag_mon` | constant | `0x712FD` | `0x12FD` | scalar | u8 le | `0.04*X` |  | Max Intervention in shift phase 2 - Diagnostic monitoring  ✓ |
| `c_t_max_state_amt_3_diag_mon` | constant | `0x712FE` | `0x12FE` | scalar | u8 le | `0.04*X` |  | Max Intervention  in shift phase 3 - Diagnostic monitoring  ✓ |
| `c_t_max_state_clu_amt_diag_mon` | constant | `0x712FF` | `0x12FF` | scalar | u8 le | `0.04*X` |  | Max. time at clutch - Diagnostic monitoring  ✓ |
| `c_t_max_tqi_amt_diag_mon` | constant | `0x71300` | `0x1300` | scalar | u8 le | `0.04*X` |  |   ✓ |
| `c_t_msr_inh_mon` | constant | `0x71301` | `0x1301` | scalar | u8 le | `0.04*X` |  | Delay time for disabling of MSR torque demand in monitoring level  ✓ |
| `c_t_tco_grd_max_mon` | constant | `0x71302` | `0x1302` | scalar | u8 le | `0.04*X` |  | Minimum time before a new change of the coolant temperature monitor value is allowed  ✓ |
| `c_t_tqi_mon` | constant | `0x71303` | `0x1303` | scalar | u8 le | `0.04*X` |  | Dead time for torque decrease  ✓ |
| `c_tco_grd_max_mon` | constant | `0x71304` | `0x1304` | scalar | u8 le | `0.75*X` |  | Maximum allowed gradient for the coolant temperature monitoring value  ✓ |
| `c_tco_sub_thd_max_mon` | constant | `0x71305` | `0x1305` | scalar | u8 le | `0.75*X-48.0` |  | Maximum coolant substitute temperature while coolant temperature is lower than c_tco_thd_min_mon  ✓ |
| `c_tco_thd_min_mon` | constant | `0x71306` | `0x1306` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature while coolant  substitute temperature is higher than c_tco_sub_thd_max_mon  ✓ |
| `c_tqi_amt_can_es_mon` | constant | `0x71307` | `0x1307` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_tqi_amt_cond_diag_mon` | constant | `0x71308` | `0x1308` | scalar | u8 le | `2.0*X` |  |   ✓ |
| `c_tqi_amt_diag_mon` | constant | `0x71309` | `0x1309` | scalar | u8 le | `2.0*X` |  |   ✓ |
| `c_tqi_msr_ofs_mon` | constant | `0x7130A` | `0x130A` | scalar | u8 le | `2.0*X` |  |   ✓ |
| `c_tqi_sp_dec_max_mon` | constant | `0x7130B` | `0x130B` | scalar | u8 le | `0.125*X` |  | Maximum negative gradient of desired indicated engine torque  ✓ |
| `c_tqi_stnd_mon` | constant | `0x7130C` | `0x130C` | scalar | u8 le | `2.0*X` |  |   ✓ |
| `c_v_conv_thd_deac_mon` | constant | `0x7130D` | `0x130D` | scalar | u8 le | `0.01953125*X` |  | Threshold for A/D-converter test deactivation  ✓ |
| `c_v_pvs_2_conv_ratio_hys_mon` | constant | `0x7130E` | `0x130E` | scalar | u8 le | `0.01953125*X` |  | Maximum ratio between accelerator pedal channel 2 on main controller and on monitoring unit  ✓ |
| `c_v_pvs_slop_1_mon` | constant | `0x7130F` | `0x130F` | scalar | u8 le | `0.3125*X` |  | Slope of the accelerator pedal sensor 1  ✓ |
| `c_v_pvs_slop_2_mon` | constant | `0x71310` | `0x1310` | scalar | u8 le | `0.625*X` |  | Slope of the accelerator pedal sensor 2  ✓ |
| `c_v_tps_ad_el_bol_1_mon` | constant | `0x71311` | `0x1311` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_ad_el_bol_2_mon` | constant | `0x71312` | `0x1312` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_max_mon` | constant | `0x71313` | `0x1313` | scalar | u8 le | `0.01953125*X` |  | Maximum nominal voltage of the TPS fully opened  ✓ |
| `c_v_tps_ratio_hys_mon` | constant | `0x71314` | `0x1314` | scalar | u8 le | `0.01953125*X` |  | Maximum TPS ratio error allowed  ✓ |
| `c_vs_min_cru_mon` | constant | `0x71315` | `0x1315` | scalar | u8 le | `2.0*X` |  | Minimum vehicle speed for cruise control monitoring  ✓ |
| `id_abc_tqi_av_mon2__idx` | table | `0x758BE` | `0x58BE` | 10 | u8 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_abc_tqi_n_max_mon2__idx` | table | `0x758C8` | `0x58C8` | 10 | u8 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_iga_egr_mon2__idx` | table | `0x7597A` | `0x597A` | 10 | u8 le | `0.375*X-48.0` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_iga_igc_mon2__idx` | table | `0x75984` | `0x5984` | 10 | u8 le | `0.375*X-23.625` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_maf_mon2__idx` | table | `0x75CC2` | `0x5CC2` | 10 | u8 le | `5.4470588*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of mass air flow  ✓ |
| `id_n_32_mon2__idx` | table | `0x75CD2` | `0x5CD2` | 10 | u8 le | `32.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of engine speed  ✓ |
| `id_pvs_av_mon2__idx` | table | `0x75D5B` | `0x5D5B` | 10 | u8 le | `0.46875*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of pedal values  ✓ |
| `id_pvs_cru_mon2__idx` | table | `0x75D65` | `0x5D65` | 10 | u8 le | `0.46875*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_t_tqi_mon2__idx` | table | `0x75E75` | `0x5E75` | 10 | u8 le | `0.04*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_tco_min_diag_sa__tam_mon_sa` | table | `0x75E7F` | `0x5E7F` | 6 | u8 le | `0.75*X-48.0` | Y: `ldp_tam_mon_sa__tco_min_diag_sa` | Minimum load to start the secondary air diagnosis  ✓ |
| `id_tco_mon2__idx` | table | `0x75E85` | `0x5E85` | 10 | u8 le | `0.75*X-48.0` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_tqi_amt_mon2__idx` | table | `0x75F3B` | `0x5F3B` | 10 | u8 le | `2.0*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_tqi_msr_mon2__idx` | table | `0x75F45` | `0x5F45` | 10 | u8 le | `2.0*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_tqi_sp_mon2__idx` | table | `0x75F4F` | `0x5F4F` | 10 | u8 le | `2.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of resulting desired indicated engine torque  ✓ |
| `ip_eff_iga_mon2` | table | `0x7663F` | `0x663F` | 8 | u8 le | `0.0078125*X` | Y: `ldp_iga_dif_av__eff_iga_mon2` | Basic ignition efficiency for system monitoring  ✓ |
| `ip_iga_ref_mon2` | table | `0x77195` | `0x7195` | 8 × 8 | u8 le | `0.375*X-23.625` | X: `ldp_maf__iga_ref_mon2`, Y: `ldp_n_32__iga_ref_mon2` | Reference ignition angle for system monitoring  ✓ |
| `ip_tq_loss_mon2` | table | `0x79061` | `0x9061` | 8 × 8 | u8 le | `2.0*X` | X: `ldp_tco_mon__tq_loss_mon2`, Y: `ldp_n_32_mon__tq_loss_mon2` |   ✓ |
| `ip_tq_max_mon2` | table | `0x790A1` | `0x90A1` | 8 × 8 | u8 le | `2.0*X` | X: `ldp_pvs_max_mon__tqi_max_mon2`, Y: `ldp_n_32_mon__tqi_max_mon2` |   ✓ |
| `ip_tqi_dif_max_mon2` | table | `0x790E1` | `0x90E1` | 4 × 4 | u8 le | `2.0*X` | X: `ldp_tqi_sp__tqi_dif_max_mon2`, Y: `ldp_n_32__tqi_dif_max_mon2` |   ✓ |
| `ip_tqi_ref_mon2` | table | `0x79121` | `0x9121` | 16 × 4 | u8 le | `2.0*X` | X: `ldp_maf__tqi_ref_mon2`, Y: `ldp_n_32__tqi_ref_mon2` | Indicated engine torque at reference conditions  ✓ |
| `id_sf_1_mon2__idx` | table | `0x79326` | `0x9326` | 10 | u16 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring table of logical starting values 1  ✓ |
| `id_sf_2_mon2__idx` | table | `0x7933A` | `0x933A` | 10 | u16 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring table of logical starting values 2  ✓ |
| `id_state_iv_mon2__idx` | table | `0x7934E` | `0x934E` | 10 | u16 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitor injectors state in the last cycle  ✓ |
| `id_t_iga_ch_mon2__idx` | table | `0x79392` | `0x9392` | 10 | u16 le | `0.04*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `ip_eff_iga_mon` | table | `0x7EC60` | `0xEC60` | 8 | u8 le | `0.0078125*X` | Y: `ldp_iga_dif_av__eff_iga_mon` | Basic ignition efficiency for system monitoring  ✓ |
| `ip_fac_pq_isa_mon` | table | `0x7EC68` | `0xEC68` | 4 | u8 le | `0.0078125*X` | Y: `ldp_isapwm__fac_pq_isa_mon` |   ✓ |
| `ip_fac_tps_isa_mon` | table | `0x7EC6C` | `0xEC6C` | 6 | u8 le | `0.41662745*X` | Y: `ldp_tps_av_mon__fac_tps_isa_mon` |   ✓ |
| `ip_iga_ref_mon` | table | `0x7EC72` | `0xEC72` | 8 × 8 | u8 le | `0.375*X-23.625` | X: `ldp_maf__iga_ref_mon`, Y: `ldp_n_32__iga_ref_mon` | Reference ignition angle for system monitoring  ✓ |
| `ip_maf_sub_mmv_thd_mon` | table | `0x7ECB2` | `0xECB2` | 2 | u8 le | `5.4470588*X` | Y: `ldp_maf_sub__maf_sub_mmv_thd_mon` |   ✓ |
| `ip_maf_sub_mon` | table | `0x7ECB4` | `0xECB4` | 8 × 8 | u8 le | `5.4470588*X` | X: `ldp_tps_av_mon__maf_sub_mon`, Y: `ldp_n_32_mon__maf_sub_mon` | MAF substitute for signal monitoring  ✓ |
| `ip_pq_main_col_tq_mon` | table | `0x7ECF4` | `0xECF4` | 8 × 8 | u8 le | `0.00390625*X` | X: `ldp_tps_sum_av_mon__pq_main_col`, Y: `ldp_n_32_mon__pq_main_col_tq` |   ✓ |
| `ip_pvs_ratio_hys_mon` | table | `0x7ED34` | `0xED34` | 6 | u8 le | `0.390625*X` | Y: `ldp_pv_av_min__pvs_ratio_hys_mon` | Maximum accelerator pedal ratio error allowed  ✓ |
| `ip_tq_loss_mon` | table | `0x7ED3A` | `0xED3A` | 8 × 8 | u8 le | `2.0*X` | X: `ldp_tco_mon__tq_loss_mon`, Y: `ldp_n_32_mon__tq_loss_mon` |   ✓ |
| `ip_tq_max_mon` | table | `0x7ED7A` | `0xED7A` | 8 × 8 | u8 le | `2.0*X` | X: `ldp_pvs_max_mon__tqi_max_mon`, Y: `ldp_n_32_mon__tqi_max_mon` |   ✓ |
| `ip_tqi_dif_max_mon` | table | `0x7EDBA` | `0xEDBA` | 4 × 4 | u8 le | `2.0*X` | X: `ldp_tqi_sp__tqi_dif_max_mon`, Y: `ldp_n_32__tqi_dif_max_mon` | Threshold for diagnosis of engine torque overflow  ✓ |
| `ip_tqi_ref_mon` | table | `0x7EDCA` | `0xEDCA` | 16 × 4 | u8 le | `2.0*X` | X: `ldp_maf__tqi_ref_mon`, Y: `ldp_n_32__tqi_ref_mon` | Indicated engine torque at reference conditions  ✓ |
| `ip_maf_max_isa_mon` | table | `0x7EE0A` | `0xEE0A` | 6 | u16 le | `0.25*X` | Y: `ldp_pq_turb_sys_mon__fac_pq_isa` |   ✓ |

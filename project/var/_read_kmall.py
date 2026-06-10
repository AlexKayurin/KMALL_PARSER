# https://www3.mbari.org/products/mbsystem/formatdoc/KongsbergKmall/EMdgmFormat_RevI/html/index.html


# dataFromSensor_BYTES = numBytesDgm(SingleHeader.iloc[0][0]) - EMdgmHeader length(=20) - dgm length - 4

import os
import struct
import pandas as pd

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)


#infilename = 'C://QPS//_WorkingAK//_PY//KMALL_Reader//data//0007_20190513_154724_ASVBEN.kmall'
#infilename = 'C://QPS//_WorkingAK//_PY//KMALL_Reader//data//0008_20250423_224820(EM304).kmall'
#infilename = 'C://QPS//_WorkingAK//_PY//KMALL_Reader//data//0004_20200917_014959_HiResPhase_subset.kmall'
#infilename = 'C://QPS//_WorkingAK//_PY//KMALL_Reader//data//0191_20250512_062847_Enarete_024_MBES_03.kmwcd'
infilename = 'C://QPS//_WorkingAK//_PY//KMALL_Reader//data//0200_20250512_233907_Sisifo_067_SBP_X03(xxx).kmwcd'



EMdgmHeader_FIELDS = ['numBytesDgm', 'dgmType', 'dgmVersion', 'SystemID', 'EchosounderID', 'time_sec',
                      'time_nanosec']
EMdgmIIP_FIELDS = ['dgmID', 'dgmHEADER', 'numBytesCmnPart', 'info', 'status', 'IIP', 'numBytesDgm_end']
EMdgmIOP_FIELDS = ['dgmID', 'dgmHEADER', 'numBytesCmnPart', 'info', 'status', 'IOP', 'numBytesDgm_end']
EMdgmSVP_FIELDS = ['dgmID', 'dgmHEADER', 'numBytesCmnPart', 'numSamples', 'sensorFormat', 'time_sec', 'latitude_deg',
                   'longitude_deg', 'sensorDat', 'numBytesDgm_end']
EMdgmMRZ_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmMpartition', 'EMdgmMbody', 'EMdgmMRZ_pingInfo', 'EMdgmMRZ_txSectorInfo',
                   'EMdgmMRZ_rxInfo', 'EMdgmMRZ_extraDetClassInfo', 'EMdgmMRZ_sounding', 'SIsample_desidB']
EMdgmMWC_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmMpartition', 'EMdgmMbody', 'EMdgmMWCtxInfo', 'EMdgmMWCtxSectorData',
                   'EMdgmMWCrxInfo', 'EMdgmMWCrxBeamData']
EMdgmSCL_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmScommon', 'EMdgmSCLdataFromSensor']
EMdgmSPO_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmScommon', 'EMdgmSPOdataBlock']
EMdgmCPO_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmScommon', 'EMdgmCPOdataBlock']
EMdgmSVT_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmSVTinfo', 'EMdgmSVTsample']
EMdgmSKM_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmSKMinfo', 'KMbinary', 'KMdelayedHeave']
EMdgmCHE_FIELDS = ['dgmID', 'dgmHEADER', 'EMdgmMbody', 'EMdgmCHEdata']

EMdgmHeader = pd.DataFrame(columns=EMdgmHeader_FIELDS, dtype='object')
EMdgmIIP = pd.DataFrame(columns=EMdgmIIP_FIELDS, dtype='object')
EMdgmIOP = pd.DataFrame(columns=EMdgmIOP_FIELDS, dtype='object')
EMdgmSVP = pd.DataFrame(columns=EMdgmSVP_FIELDS, dtype='object')
EMdgmMRZ = pd.DataFrame(columns=EMdgmMRZ_FIELDS, dtype='object')
EMdgmMWC = pd.DataFrame(columns=EMdgmMWC_FIELDS, dtype='object')
EMdgmSCL = pd.DataFrame(columns=EMdgmSCL_FIELDS, dtype='object')
EMdgmSPO = pd.DataFrame(columns=EMdgmSPO_FIELDS, dtype='object')
EMdgmCPO = pd.DataFrame(columns=EMdgmCPO_FIELDS, dtype='object')
EMdgmSVT = pd.DataFrame(columns=EMdgmSVT_FIELDS, dtype='object')
EMdgmSKM = pd.DataFrame(columns=EMdgmSKM_FIELDS, dtype='object')
EMdgmCHE = pd.DataFrame(columns=EMdgmCHE_FIELDS, dtype='object')

infilesize = os.stat(infilename).st_size

with open(infilename, 'rb') as infile:
    # bytes counter
    bytes_read = 0
    # datagrams counter
    dgms_read = -1
    while True:
        # try:
        dgms_read += 1
        # !!!!!! END FIELD IN EACH DGM: numBytesDgm_end = numBytesDgm
        # ***** EMdgmHeader:
        # uint32 - numBytesDgm
        # uint8 - dgmType[4]
        # uint8 - dgmVersion
        # uint8 - systemID
        # uint16 - echoSounderID
        # uint32 - time_sec
        # uint32 - time_nanosec
        EMdgmHeader_DATA = struct.unpack('<I', infile.read(4)) + \
                           (infile.read(4).decode('utf-8'),) + \
                           struct.unpack('2BH2I', infile.read(12))
        numBytesDgm, dgmType, dgmVersion = EMdgmHeader_DATA[0], EMdgmHeader_DATA[1], EMdgmHeader_DATA[2]
        SingleHeader = pd.DataFrame(((EMdgmHeader_DATA),),
                                    columns=EMdgmHeader_FIELDS)  # convert read tuple to tuple of tuples ((), ) and add dgmID
        print(SingleHeader)

        EMdgmHeader = pd.concat([EMdgmHeader, SingleHeader], ignore_index=True)  # concatenate df

        if dgmType == '#IIP':
            # ***** IIP dgm - INSTALLATION PARAMETERS:
            # uint16 - numBytesCmnPart
            # uint16 - info
            # uint16 - status
            # uint8 - installxt
            DATA = struct.unpack('<3H', infile.read(6))
            numBytesCmnPart, info, status = DATA

            # IIP len = numBytesDgm-(EMdgmHeader len(20)+IIP dgm header len(6)+End dgm size len(4))
            IIP = infile.read(numBytesDgm - (20 + 6 + 4)).decode('utf-8')

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, numBytesCmnPart, info, status, IIP, numBytesDgm_end),),
                               columns=EMdgmIIP_FIELDS)
            EMdgmIIP = pd.concat([EMdgmIIP, DGM], ignore_index=True)

        if dgmType == '#IOP':
            # ***** IOP dgm - OPERATIONS SETTINGS:
            # uint16 - numBytesCmnPart
            # uint16 - info
            # uint16 - status
            # uint8 - runtime_txt
            DATA = struct.unpack('<3H', infile.read(6))
            numBytesCmnPart = DATA[0]

            # IOP len = numBytesDgm-(EMdgmHeader len(20)+IOP dgm header len(6)+End dgm size len(4))
            IOP = infile.read(numBytesDgm - (20 + 6 + 4)).decode('utf-8')

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, numBytesCmnPart, info, status, IOP, numBytesDgm_end),),
                               columns=EMdgmIOP_FIELDS)
            EMdgmIOP = pd.concat([EMdgmIOP, DGM], ignore_index=True)

        if dgmType == '#SVP':
            # ***** SVP dgm - SOUND VELOCITY PROFILE:
            # ***** HEADER:
            # uint16 - numBytesCmnPart
            # uint16 - numSamples
            # uint8 - sensorFormat[4]
            # uint32 - time_sec
            # double - latitude_deg
            # double - longitude_deg
            DATA = struct.unpack('<2H', infile.read(4)) + \
                   (infile.read(4).decode('utf-8'),) + \
                   struct.unpack('<I2d', infile.read(20))
            numBytesCmnPart, numSamples, SensorFormat, time_sec, latitude_deg, longitude_deg = DATA

            # ***** EMdgmSVPpoint[numSamples]:
            # float - depth_m
            # float - soundVelocity_mPerSec
            # uint32 - padding
            # float - temp_C
            # float - salinity

            # !!!!! numSamples may be wrong. To be corrected based on dgm size as:
            # numSamples_corr=(numBytesDgm-(EMdgmHeader len(20)+SVP dgm header len(28)+End dgm size len(4)))/EMdgmSVPpoint len(20)
            numSamples_corr = int((numBytesDgm - (20 + 28 + 4)) / 20)
            sensorDat = []
            for _ in range(numSamples_corr):
                sensorDat.append(struct.unpack('<2fI2f', infile.read(20)))

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]

            DGM = pd.DataFrame(
                ((dgms_read, EMdgmHeader_DATA, numBytesCmnPart, numSamples, SensorFormat, time_sec, latitude_deg,
                  longitude_deg, sensorDat,
                  numBytesDgm_end),), columns=EMdgmSVP_FIELDS)
            EMdgmSVP = pd.concat([EMdgmSVP, DGM], ignore_index=True)

        if dgmType == '#SVT':
            # ***** SVT dgm - Sound Velocity at Transducer

            # ***** EMdgmSVTinfo
            # uint16 - numBytesInfoPart
            # uint16 - sensorStatus
            # uint16 - sensorInputFormat
            # uint16 - numSamplesArray
            # uint16 - numBytesPerSample
            # uint16 - sensorDataContents
            # float - filterTime_sec
            # float - soundVelocity_mPerSec_offset
            EMdgmSVTinfo = struct.unpack('<6H2f', infile.read(20))
            numSamplesArray = EMdgmSVTinfo[3]

            # ***** EMdgmSVTsample[numSamplesArray]
            # uint32 - time_sec
            # uint32 - time_nanosec
            # float - soundVelocity_mPerSec
            # float - temp_C
            # float - pressure_Pa
            # float - salinity

            # !!!!! numSamplesArray may be wrong. To be corrected based on dgm size as:
            # numSamplesArray_corr=(numBytesDgm-(EMdgmHeader len(20)+SVT dgm header len(20)+End dgm size len(4)))/EMdgmSVTsample len(24)
            numSamplesArray_corr = int((numBytesDgm - (20 + 20 + 4)) / 24)
            EMdgmSVTsample = []
            for _ in range(numSamplesArray_corr):
                EMdgmSVTsample.append(struct.unpack('<2I4f', infile.read(24)))

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmSVTinfo, EMdgmSVTsample),), columns=EMdgmSVT_FIELDS)
            EMdgmSVT = pd.concat([EMdgmSVT, DGM], ignore_index=True)

        if dgmType == '#SPO':
            # ***** SPO dgm - POSITION SENSOR:

            # 'dataFromSensor' len = numBytesDgm-(EMdgmHeader len(20)+SPO dgm header len(48)+End dgm size len(4))
            dataFromSensor_BYTES = numBytesDgm - (20 + 48 + 4)  # length of 'dataFromSensor' string

            # ***** EMdgmScommon
            # uint16 - numBytesCmnPart
            # uint16 - sensorSystem
            # uint16 - sensorStatus
            # uint16 - padding
            EMdgmScommon = struct.unpack('<4H', infile.read(8))

            # ***** EMdgmSPOdataBlock
            # uint32 - timeFromSensor_sec
            # uint32 - timeFromSensor_nanosec
            # float - posFixQuality_m
            # double - correctedLat_deg
            # double - correctedLong_deg
            # float - speedOverGround_mPerSec
            # float - courseOverGround_deg
            # float - ellipsoidHeightReRefPoint_m
            # int8 - posDataFromSensor[dataFromSensor_BYTES] - STRING
            EMdgmSPOdataBlock_0 = struct.unpack('<2If2d3f', infile.read(40))
            EMdgmSPOdataBlock_1 = (infile.read(dataFromSensor_BYTES).decode('utf-8'), )  # Sensor datastring[dataFromSensor_BYTES]
            EMdgmSPOdataBlock = EMdgmSPOdataBlock_0 + EMdgmSPOdataBlock_1

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmScommon, EMdgmSPOdataBlock),),
                               columns=EMdgmSPO_FIELDS)
            EMdgmSPO = pd.concat([EMdgmSPO, DGM], ignore_index=True)

        if dgmType == '#CPO':
            # ***** CPO dgm - COMPATABILITY POSITION SENSOR (MOTION CORRECTED)

            # 'dataFromSensor' len = numBytesDgm-(EMdgmHeader len(20)+SPO dgm header len(48)+End dgm size len(4))
            dataFromSensor_BYTES = numBytesDgm - (20 + 48 + 4)  # length of 'dataFromSensor' string

            # ***** EMdgmScommon
            # uint16 - numBytesCmnPart
            # uint16 - sensorSystem
            # uint16 - sensorStatus
            # uint16 - padding
            EMdgmScommon = struct.unpack('<4H', infile.read(8))

            # ***** EMdgmCPOdataBlock
            # uint32 - timeFromSensor_sec
            # uint32 - timeFromSensor_nanosec
            # float - posFixQuality_m
            # double - correctedLat_deg
            # double - correctedLong_deg
            # float - speedOverGround_mPerSec
            # float - courseOverGround_deg
            # float - ellipsoidHeightReRefPoint_m
            # int8 - posDataFromSensor[dataFromSensor_BYTES] - STRING
            EMdgmCPOdataBlock_0 = struct.unpack('<2If2d3f', infile.read(40))
            EMdgmCPOdataBlock_1 = (infile.read(dataFromSensor_BYTES).decode('utf-8'),)
            EMdgmCPOdataBlock = EMdgmCPOdataBlock_0 + EMdgmCPOdataBlock_1

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmScommon, EMdgmCPOdataBlock),),
                               columns=EMdgmCPO_FIELDS)
            EMdgmCPO = pd.concat([EMdgmCPO, DGM], ignore_index=True)

        if dgmType == '#SKM':
            # ***** SKM dgm - data from attitude and attitude velocity sensors:

            # ***** EMdgmSKMinfo
            # uint16 - numBytesInfoPart
            # uint8 - sensorSystem
            # uint8 - sensorStatus
            # uint16 - sensorInputFormat
            # uint16 - numSamplesArray
            # uint16 - numBytesPerSample
            # uint16 - sensorDataContents
            EMdgmSKMinfo = struct.unpack('<H2B4H', infile.read(12))
            numSamplesArray = EMdgmSKMinfo[4]

            # ***** EMdgmSKMsample[numSamplesArray]: KMbinary[numSamplesArray] & KMdelayedHeave[numSamplesArray]

            # ***** KMbinary[numSamplesArray]
            # uint8 - dgmType[4] / STRING
            # uint16 - numBytesDgm
            # uint16 - dgmVersion
            # uint32 - time_sec
            # uint32 - time_nanosec
            # uint32 - status
            # ***** Position
            # double - latitude_deg
            # double - longitude_deg
            # float - ellipsoidHeight_m
            # ***** Attitude
            # float - roll_deg
            # float - pitch_deg
            # float - heading_deg
            # float - heave_m
            # ***** Rates
            # float - rollRate
            # float - pitchRate
            # float - yawRate
            # ***** Velocities
            # float - velNorth
            # float - velEast
            # float - velDown
            # ***** Errors in data. Sensor data quality, as standard deviations
            # float - latitudeError_m
            # float - longitudeError_m
            # float - ellipsoidHeightError_m
            # float - rollError_deg
            # float - pitchError_deg
            # float - headingError_deg
            # float - heaveError_m
            # ***** Acceleration
            # float - northAcceleration
            # float - eastAcceleration
            # float - downAcceleration

            # ***** KMdelayedHeave[numSamplesArray]
            # uint32 - time_sec
            # uint32 - time_nanosec
            # float - delayedHeave_m

            # !!!!! numSamples may be wrong. To be corrected based on dgm size as:
            # numSamplesArray_corr=(numBytesDgm-(EMdgmHeader len(20)+SKM dgm header len(12)+End dgm size len(4)))/KMbinary+KMdelayedHeave len(132)
            numSamplesArray_corr = int((numBytesDgm - (20 + 12 + 4)) / 132)
            KMbinary, KMdelayedHeave = [], []
            for i in range(numSamplesArray_corr):
                KMbinary_0 = (infile.read(4).decode('utf-8'),) + struct.unpack('<2H3I', infile.read(16))
                KMbinary_1 = struct.unpack('<2df', infile.read(20))
                KMbinary_2 = struct.unpack('<4f', infile.read(16))
                KMbinary_3 = struct.unpack('<3f', infile.read(12))
                KMbinary_4 = struct.unpack('<3f', infile.read(12))
                KMbinary_5 = struct.unpack('<7f', infile.read(28))
                KMbinary_6 = struct.unpack('<3f', infile.read(12))

                KMbinary.append(KMbinary_0 + KMbinary_1 +
                                KMbinary_2 + KMbinary_3 +
                                KMbinary_4 + KMbinary_5 + KMbinary_6)

                KMdelayedHeave.append(struct.unpack('<2If', infile.read(12)))

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmSKMinfo, KMbinary, KMdelayedHeave),),
                               columns=EMdgmSKM_FIELDS)
            EMdgmSKM = pd.concat([EMdgmSKM, DGM], ignore_index=True)

        if dgmType == '#CHE':
            # ***** CHE dgm - COMPATIBILITY HEAVE SENSOR:

            # ***** EMdgmMbody
            # uint16 - numBytesCmnPart
            # uint16 - pingCnt
            # uint8 - rxFansPerPing
            # uint8 - rxFanIndex
            # uint8 - swathsPerPing
            # uint8 - swathAlongPosition
            # uint8 - txTransducerInd
            # uint8 - rxTransducerInd
            # uint8 - numRxTransducers
            # uint8 - algorithmType
            EMdgmMbody = struct.unpack('<2H8B', infile.read(12))

            # ***** EMdgmCHEdata
            # float - heave_m
            EMdgmCHEdata = struct.unpack('<f', infile.read(4))

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmMbody, EMdgmCHEdata),),
                               columns=EMdgmCHE_FIELDS)
            EMdgmCHE = pd.concat([EMdgmCHE, DGM], ignore_index=True)

        if dgmType == '#SCL':
            # ***** SCL dgm - CLOCK:

            # 'dataFromSensor' len = numBytesDgm-(EMdgmHeader len(20)+SCL dgm header len(16)+End dgm size len(4))
            dataFromSensor_BYTES = numBytesDgm - (20 + 16 + 4)

            # ***** EMdgmScommon
            # uint16 - numBytesCmnPart
            # uint16 - sensorSystem
            # uint16 - sensorStatus
            # uint16 - padding
            EMdgmScommon = struct.unpack('<4H', infile.read(8))

            # ***** EMdgmSCLdataFromSensor
            # float - offset_sec
            # int32 - clockDevPU_microsec
            # uint8 - dataFromSensor[dataFromSensor_BYTES] - STRING
            EMdgmSCLdataFromSensor_0 = struct.unpack('<fi', infile.read(8))
            EMdgmSCLdataFromSensor_1 = (infile.read(dataFromSensor_BYTES).decode('utf-8'),)
            EMdgmSCLdataFromSensor = EMdgmSCLdataFromSensor_0 + EMdgmSCLdataFromSensor_1

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmScommon, EMdgmSCLdataFromSensor),),
                               columns=EMdgmSCL_FIELDS)
            EMdgmSCL = pd.concat([EMdgmSCL, DGM], ignore_index=True)

        if dgmType == '#MRZ':
            # ***** MRZ dgm - SOUNDINGS / BACKSCATTER:

            # ***** EMdgmMpartition
            # uint16 - numOfDgms
            # uint16 - dgmNum
            EMdgmMpartition = struct.unpack('<2H', infile.read(4))

            # ***** EMdgmMbody
            # uint16 - numBytesCmnPart
            # uint16 - pingCnt
            # uint8 - rxFansPerPing
            # uint8 - rxFanIndex
            # uint8 - swathsPerPing
            # uint8 - swathAlongPosition
            # uint8 - txTransducerInd
            # uint8 - rxTransducerInd
            # uint8 - numRxTransducers
            # uint8 - algorithmType
            EMdgmMbody = struct.unpack('<2H8B', infile.read(12))

            # ***** EMdgmMRZ_pingInfo
            # uint16 - numBytesInfoData
            # uint16 - padding0
            # ***** Ping info
            # float - pingRate_Hz
            # uint8 - beamSpacing
            # uint8 - depthMode
            # uint8 - subDepthMode
            # uint8 - distanceBtwSwath
            # uint8 - detectionMode
            # uint8 - pulseForm
            # uint16 - padding1
            # float - frequencyMode_Hz
            # float - freqRangeLowLim_Hz
            # float - freqRangeHighLim_Hz
            # float - maxTotalTxPulseLength_sec
            # float - maxEffTxPulseLength_sec
            # float - maxEffTxBandWidth_Hz
            # float - absCoeff_dBPerkm
            # float - portSectorEdge_deg
            # float - starbSectorEdge_deg
            # float - portMeanCov_deg
            # float - starbMeanCov_deg
            # int16 - portMeanCov_m
            # int16 - starbMeanCov_m
            # uint8 - modeAndStabilisation
            # uint8 - runtimeFilter1
            # uint16 - runtimeFilter2
            # uint32 - pipeTrackingStatus
            # float - transmitArraySizeUsed_deg
            # float - receiveArraySizeUsed_deg
            # float - transmitPower_dB
            # uint16 - SLrampUpTimeRemaining
            # uint16 - padding2
            # float - yawAngle_deg
            # ***** Info of tx sector data block, EMdgmMRZ_txSectorInfo
            # uint16 - numTxSectors
            # uint16 - numBytesPerTxSector
            # ***** Info at time of midpoint of first tx pulse
            # float - headingVessel_deg
            # float - soundSpeedAtTxDepth_mPerSec
            # float - txTransducerDepth_m
            # float - z_waterLevelReRefPoint_m
            # float - x_kmallToall_m
            # float - y_kmallToall_m
            # uint8 - latLongInfo
            # uint8 - posSensorStatus
            # uint8 - attitudeSensorStatus
            # uint8 - padding3
            # double - latitude_deg
            # double - longitude_deg
            # float - ellipsoidHeightReRefPoint_m
            EMdgmMRZ_pingInfo_0 = struct.unpack('<2H', infile.read(4))
            EMdgmMRZ_pingInfo_1 = struct.unpack('<f6BH11f2h2BHI3f2Hf', infile.read(88))
            EMdgmMRZ_pingInfo_2 = struct.unpack('<2H', infile.read(4))
            EMdgmMRZ_pingInfo_3 = struct.unpack('<6f4B2df', infile.read(48))
            EMdgmMRZ_pingInfo = EMdgmMRZ_pingInfo_0 + EMdgmMRZ_pingInfo_1 + \
                                EMdgmMRZ_pingInfo_2 + EMdgmMRZ_pingInfo_3

            if dgmVersion > 0:
                # ***** Additional parameters #MRZ Version 1
                # float - bsCorrectionOffset_dB
                # uint8 - lambertsLawApplied
                # uint8 - iceWindow
                # uint16 - activeModes
                EMdgmMRZ_pingInfo_4 = struct.unpack('<f2BH', infile.read(8))
                EMdgmMRZ_pingInfo += EMdgmMRZ_pingInfo_4

            numTxSectors = EMdgmMRZ_pingInfo_2[0]


            # ***** EMdgmMRZ_txSectorInfo[numTxSectors]
            # uint8 - txSectorNumb
            # uint8 - txArrNumber
            # uint8 - txSubArray
            # uint8 - padding0
            # float - sectorTransmitDelay_sec
            # float - tiltAngleReTx_deg
            # float - txNominalSourceLevel_dB
            # float - txFocusRange_m
            # float - centreFreq_Hz
            # float - signalBandWidth_Hz
            # float - totalSignalLength_sec
            # uint8 - pulseShading
            # uint8 - signalWaveForm
            # uint16 - padding1
            EMdgmMRZ_txSectorInfo = []
            for i in range(numTxSectors):
                EMdgmMRZ_txSectorInfo_0 = struct.unpack('<4B7f2BH', infile.read(36))

            # ***** Additional parameters #MRZ Version 1
            # float - highVoltageLevel_dB
            # float - sectorTrackingCorr_dB
            # float - effectiveSignalLength_sec
                if dgmVersion == 0:
                    EMdgmMRZ_txSectorInfo.append(EMdgmMRZ_txSectorInfo_0)
                else:
                    EMdgmMRZ_txSectorInfo_1 = struct.unpack('<3f', infile.read(12))
                    EMdgmMRZ_txSectorInfo.append(EMdgmMRZ_txSectorInfo_0 + EMdgmMRZ_txSectorInfo_1)


            # EMdgmMRZ_rxInfo
            # uint16 - numBytesRxInfo
            # uint16 - numSoundingsMaxMain
            # uint16 - numSoundingsValidMain
            # uint16 - numBytesPerSounding
            # float - WCSampleRate
            # float - seabedImageSampleRate
            # float - BSnormal_dB
            # float - BSoblique_dB
            # uint16 - extraDetectionAlarmFlag
            # uint16 - numExtraDetections
            # uint16 - numExtraDetectionClasses
            # uint16 - numBytesPerClass
            EMdgmMRZ_rxInfo = struct.unpack('<4H4f4H', infile.read(32))  # Rx info[12]

            numSoundingsMaxMain = EMdgmMRZ_rxInfo[1]
            numExtraDetectionClasses = EMdgmMRZ_rxInfo[10]

            # ***** EMdgmMRZ_extraDetClassInfo[numExtraDetectionClasses]
            # uint16 - numExtraDetInClass
            # int8 - padding
            # uint8 - alarmFlag
            EMdgmMRZ_extraDetClassInfo = []
            for _ in range(numExtraDetectionClasses):
                EMdgmMRZ_extraDetClassInfo.append(
                    struct.unpack('<H2B', infile.read(4)))  # Extra Detections info[3]

            # ***** EMdgmMRZ_sounding[numSoundingsMaxMain + numExtraDetectionClasses]
            # uint16 - soundingIndex
            # uint8 - txSectorNumb
            # ***** Detection info
            # uint8 - detectionType
            # uint8 - detectionMethod
            # uint8 - rejectionInfo1
            # uint8 - rejectionInfo2
            # uint8 - postProcessingInfo
            # uint8 - detectionClass
            # uint8 - detectionConfidenceLevel
            # uint16 - padding
            # float - rangeFactor
            # float - qualityFactor
            # float - detectionUncertaintyVer_m
            # float - detectionUncertaintyHor_m
            # float - detectionWindowLength_sec
            # float - echoLength_sec
            # ***** Water column paramters
            # uint16 - WCBeamNumb
            # uint16 - WCrange_samples
            # float - WCNomBeamAngleAcross_deg
            # ***** Reflectivity data (backscatter (BS) data)
            # float - meanAbsCoeff_dBPerkm
            # float - reflectivity1_dB
            # float - reflectivity2_dB
            # float - receiverSensitivityApplied_dB
            # float - sourceLevelApplied_dB
            # float - BScalibration_dB
            # float - TVG_dB
            # ***** Range and angle data
            # float - beamAngleReRx_deg
            # float - beamAngleCorrection_deg
            # float - twoWayTravelTime_sec
            # float - twoWayTravelTimeCorrection_sec
            # ***** Georeferenced depth points
            # float - deltaLatitude_deg
            # float - deltaLongitude_deg
            # float - z_reRefPoint_m
            # float - y_reRefPoint_m
            # float - x_reRefPoint_m
            # float - beamIncAngleAdj_deg
            # uint16 - realTimeCleanInfo
            # ***** Seabed image
            # uint16 - SIstartRange_samples
            # uint16 - SIcentreSample
            # uint16 - SInumSamples
            SInumSamples = 0
            EMdgmMRZ_sounding = []
            for _ in range(numSoundingsMaxMain + numExtraDetectionClasses):
                EMdgmMRZ_sounding_0 = struct.unpack('<HB', infile.read(3))
                EMdgmMRZ_sounding_1 = struct.unpack('<7BH6f', infile.read(33))
                EMdgmMRZ_sounding_2 = struct.unpack('<2Hf', infile.read(8))
                EMdgmMRZ_sounding_3 = struct.unpack('<7f', infile.read(28))
                EMdgmMRZ_sounding_4 = struct.unpack('<4f', infile.read(16))
                EMdgmMRZ_sounding_5 = struct.unpack('<6fH', infile.read(26))
                EMdgmMRZ_sounding_6 = struct.unpack('<3H', infile.read(6))
                SInumSamples += EMdgmMRZ_sounding_6[2]

                EMdgmMRZ_sounding.append(EMdgmMRZ_sounding_0 + EMdgmMRZ_sounding_1 + \
                                         EMdgmMRZ_sounding_2 + EMdgmMRZ_sounding_3 + \
                                         EMdgmMRZ_sounding_4 + EMdgmMRZ_sounding_5 + \
                                         EMdgmMRZ_sounding_6)

            # ***** SIsample_desidB[SUM(SInumSamples) - in all beams]
            # int16 - SIsample_desidB
            SIsample_desidB = []
            for __ in range(SInumSamples):
                SIsample_desidB.append(struct.unpack('<h', infile.read(2)))

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(
                ((dgms_read, EMdgmHeader_DATA, EMdgmMpartition, EMdgmMbody, EMdgmMRZ_pingInfo, EMdgmMRZ_txSectorInfo,
                  EMdgmMRZ_rxInfo,
                  EMdgmMRZ_extraDetClassInfo, EMdgmMRZ_sounding, SIsample_desidB),), columns=EMdgmMRZ_FIELDS)
            EMdgmMRZ = pd.concat([EMdgmMRZ, DGM], ignore_index=True)

        if dgmType == '#MWC':
            # ***** MWC dgm - WATER COLUMN:

            # ***** EMdgmMpartition
            # uint16 - numOfDgms
            # uint16 - dgmNum
            EMdgmMpartition = struct.unpack('<2H', infile.read(4))
            #print(f'EMdgmMpartition {EMdgmMpartition}')

            # ***** EMdgmMbody
            # uint16 - numBytesCmnPart
            # uint16 - pingCnt
            # uint8 - rxFansPerPing
            # uint8 - rxFanIndex
            # uint8 - swathsPerPing
            # uint8 - swathAlongPosition
            # uint8 - txTransducerInd
            # uint8 - rxTransducerInd
            # uint8 - numRxTransducers
            # uint8 - algorithmType
            EMdgmMbody = struct.unpack('<2H8B', infile.read(12))
            print(f'EMdgmMbody {EMdgmMbody}')

            # ***** EMdgmMWCtxInfo
            # uint16 - numBytesTxInfo
            # uint16 - numTxSectors
            # uint16 - numBytesPerTxSector
            # uint16 - padding
            # float - heave_m
            EMdgmMWCtxInfo = struct.unpack('<4Hf', infile.read(12))
            print(f'EMdgmMWCtxInfo {EMdgmMWCtxInfo}')

            numTxSectors = EMdgmMWCtxInfo[1]
            # print(f'numTxSectors {numTxSectors}')

            # ***** EMdgmMWCtxSectorData
            # float - tiltAngleReTx_deg
            # float - centreFreq_Hz
            # float - txBeamWidthAlong_deg
            # uint16 - txSectorNum
            # int16 - padding
            EMdgmMWCtxSectorData = []
            for i in range(numTxSectors):
                DATA = struct.unpack('<3fHh', infile.read(16))
                EMdgmMWCtxSectorData.append(DATA)
                print(f'EMdgmMWCtxSectorData {DATA}')

            # ***** EMdgmMWCrxInfo
            # uint16 - numBytesRxInfo
            # uint16 - numBeams
            # uint8 - numBytesPerBeamEntry
            # uint8 - phaseFlag
            # uint8 - TVGfunctionApplied
            # int8 - TVGoffset_dB
            # float - sampleFreq_Hz
            # float - soundVelocity_mPerSec
            EMdgmMWCrxInfo = struct.unpack('<2H3Bb2f', infile.read(16))
            numBeams, numBytesPerBeamEntry, phaseFlag =  EMdgmMWCrxInfo[1], EMdgmMWCrxInfo[2], EMdgmMWCrxInfo[3]
            print(f'EMdgmMWCrxInfo {EMdgmMWCrxInfo}')
            print(f'numBeams {numBeams}')
            print(f'numBytesPerBeamEntry {numBytesPerBeamEntry}')
            print(f'phaseFlag {phaseFlag}')

            EMdgmMWCrxBeamData = []
            for i in range(numBeams):
                # **** EMdgmMWCrxBeamData
                # float - beamPointAngReVertical_deg
                # uint16 - startRangeSampleNum
                # uint16 - detectedRangeInSamples
                # uint16 - beamTxSectorNum
                # uint16 - numSampleData
                # ????????? NOT INCLUDED in dgmVersion = 0: float - detectedRangeInSamplesHighResolution

                if dgmVersion == 0:
                    EMdgmMWCrxBeamData_0 = struct.unpack('<f4H', infile.read(12))
                else:
                    EMdgmMWCrxBeamData_0 = struct.unpack('<f4Hf', infile.read(16))

                numSampleData = EMdgmMWCrxBeamData_0[4]
                print(f'EMdgmMWCrxBeamData_0 {EMdgmMWCrxBeamData_0}')
                print(f'numSampleData {numSampleData}')

                # int8 - sampleAmplitude05dB_p
                sampleAmplitude05dB_format = '<' + numSampleData * 'b'
                sampleAmplitude05dB = struct.unpack(sampleAmplitude05dB_format, infile.read(numSampleData))
                #print(f'sampleAmplitude05dB {sampleAmplitude05dB}')

                EMdgmMWCrxBeamPhase_format = ''

                if  phaseFlag== 1:
                    # int8 - EMdgmMWCrxBeamPhase if phaseFlag == 1
                    EMdgmMWCrxBeamPhase_format = '<' + numSampleData * 'b'
                elif phaseFlag == 2:
                    # int16 - EMdgmMWCrxBeamPhase if phaseFlag == 2
                    EMdgmMWCrxBeamPhase_format = '<' + numSampleData * 'h'

                EMdgmMWCrxBeamPhase  = struct.unpack(EMdgmMWCrxBeamPhase_format, infile.read(numSampleData * phaseFlag))

                #print(f'EMdgmMWCrxBeamPhase {EMdgmMWCrxBeamPhase}')

                EMdgmMWCrxBeamData.append([EMdgmMWCrxBeamData_0]) #, sampleAmplitude05dB, EMdgmMWCrxBeamPhase]) - not loading to df

            numBytesDgm_end = struct.unpack('<I', infile.read(4))[0]  # END FIELD

            DGM = pd.DataFrame(((dgms_read, EMdgmHeader_DATA, EMdgmMpartition, EMdgmMbody, EMdgmMWCtxInfo,
                                 EMdgmMWCtxSectorData, EMdgmMWCrxInfo, EMdgmMWCrxBeamData),),
                               columns=EMdgmMWC_FIELDS)
            EMdgmMWC = pd.concat([EMdgmMWC, DGM], ignore_index=True)




















        bytes_read += numBytesDgm

        # check if EOF (bytes_read == infilesize)
        if bytes_read == infilesize:
            print(f'EOF - Datagrams read: {dgms_read}')
            print(f'Bytes read: {bytes_read}')

            DGMS = [EMdgmHeader, EMdgmIIP, EMdgmIOP, EMdgmSCL, EMdgmSVP, EMdgmSVT, EMdgmSPO, EMdgmCPO, EMdgmSKM,
                    EMdgmMRZ]

            # print(EMdgmHeader)
            break

        # except:
        #     DGMS = [EMdgmHeader, EMdgmIIP, EMdgmIOP, EMdgmSCL, EMdgmSVP, EMdgmSVT, EMdgmSPO, EMdgmCPO, EMdgmSKM,
        #             EMdgmMRZ]
        #
        #     # print(EMdgmHeader)
        #     break
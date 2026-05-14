import os
import sys
import logging

# 1. 상세 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SparkDebug")

try:
    logger.info("🚀 환경 변수 설정 시작...")
    # 경로를 r"..." 형태로 감싸서 백슬래시 문제를 방지합니다.
    os.environ['JAVA_HOME'] = r"C:\Program Files\Amazon Corretto\jdk17.0.19_10" 
    os.environ['HADOOP_HOME'] = r"C:\hadoop"
    os.environ['PYSPARK_PYTHON'] = sys.executable
    os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
    
    # 💡 [핵심] 윈도우 소켓 충돌 방지를 위한 환경 변수 강제 설정
    os.environ['PYTHONPATH'] = os.environ.get('PYTHONPATH', '')
    
    from pyspark.sql import SparkSession

    logger.info("🏗️ 스파크 세션 빌드 중...")
    spark = SparkSession.builder \
        .appName("LineDebugSession") \
        .master("local[1]") \
        .config("spark.driver.memory", "512m") \
        .config("spark.executor.memory", "512m") \
        .config("spark.python.worker.reuse", "true") \
        .getOrCreate()

    # 스파크 내부 로그 레벨 조정 (에러만 보기)
    spark.sparkContext.setLogLevel("ERROR")
    logger.info("✨ 세션 생성 완료!")

    logger.info("📝 테스트 데이터 생성 중...")
    data = [("Step1", "Setting"), ("Step2", "Loading")]
    df = spark.createDataFrame(data, ["Step", "Status"])

    logger.info("📊 데이터 출력 시도 (여기가 고비입니다)...")
    df.show()
    
    logger.info("🎉 모든 단계 성공!")
    spark.stop()

except Exception as e:
    logger.error(f"❌ [에러 지점 파악]: {str(e)}")
    # 상세 에러 추적을 위해 시스템 에러 메시지도 출력
    import traceback
    traceback.print_exc()

finally:
    logger.info("🔚 프로세스 종료")
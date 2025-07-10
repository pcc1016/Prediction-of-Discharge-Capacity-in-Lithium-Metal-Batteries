import pandas as pd
import os


def process_file(file_path):
    # 파일명에서 배터리 번호, 사이클 횟수, 방전용량을 추출
    file_name = os.path.basename(file_path)
    battery_num, cycle_count, discharge_capacity = file_name.replace('.txt', '').split('_')

    # 텍스트 파일을 pandas 데이터프레임으로 읽어들이기
    df = pd.read_csv(file_path, delimiter='\t')

    # 배터리 번호, 사이클 횟수, 방전용량 열 추가
    df['Battery Number'] = battery_num
    df['Cycle Count'] = int(cycle_count)
    df['Discharge Capacity'] = float(discharge_capacity)

    return df


def process_files_in_directory(directory):
    all_data = []
    for file_name in os.listdir(directory):
        if file_name.endswith('.txt'):
            file_path = os.path.join(directory, file_name)
            df = process_file(file_path)
            all_data.append(df)

    # 모든 데이터를 하나의 데이터프레임으로 합치기
    final_df = pd.concat(all_data, ignore_index=True)

    # 열 순서를 재정렬
    cols = final_df.columns.tolist()
    # 9, 10, 11번째 열을 1, 2, 3번째로 이동
    new_order = cols[-3:] + cols[:-3]
    final_df = final_df[new_order]

    # 배터리 번호에서 'ch'를 제거하고 숫자로 변환
    final_df['Battery Number Int'] = final_df['Battery Number'].str.replace('ch', '').astype(int)

    # 배터리 번호(숫자)와 사이클 회수로 정렬
    final_df = final_df.sort_values(by=['Battery Number Int', 'Cycle Count'])

    # 정렬에 사용된 임시 열 제거
    final_df = final_df.drop(columns=['Battery Number Int'])

    return final_df


# 디렉토리 경로를 지정하세요
directory_path = 'C:\융합연구_리튬\data2'
final_df = process_files_in_directory(directory_path)

# 엑셀 파일로 저장
final_df.to_excel('C:\융합연구_리튬\ch1~ch30 Labelled data\data_excel.xlsx', index=False)

# 최종 데이터프레임을 확인
print(final_df)
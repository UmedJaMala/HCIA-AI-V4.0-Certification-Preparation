#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
HUAWEI HCIA-AI V4.0 (H13-311_V4.0) • OFFICIAL INTERACTIVE EXAM SIMULATOR
Authentic Pearson VUE Testing Environment • 60 Questions • 1000 Points • 90 Minutes
Primary Reference: 01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf
Official Preparation Suite • v2.1 (Dec 2026)
================================================================================
"""

import sys
import os
import re
import json
import random
import time
from datetime import datetime

# Configure UTF-8 for console output
try:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass


class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[35m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    DIM = '\033[2m'
    RESET = '\033[0m'


# Enable Windows terminal ANSI colors
if os.name == 'nt' and not os.environ.get('WT_SESSION') and not os.environ.get('ANSICON'):
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except Exception:
        pass


def cprint(text, color=Colors.RESET, bold=False, end='\n'):
    prefix = Colors.BOLD if bold else ''
    print(f"{prefix}{color}{text}{Colors.RESET}", end=end)


# Resolve Database Path robustly
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
POSSIBLE_PATHS = [
    os.path.join(CURRENT_DIR, 'exam_database.json'),
    os.path.join(CURRENT_DIR, '03_Interactive_Exam_Simulator', 'exam_database.json'),
    os.path.join(os.path.dirname(CURRENT_DIR), '03_Interactive_Exam_Simulator', 'exam_database.json'),
]

DB_PATH = next((p for p in POSSIBLE_PATHS if os.path.exists(p)), None)

CANONICAL_CHAPTERS = [
    ("Chapter 1: AI Overview", 6),
    ("Chapter 2: Machine Learning Overview", 12),
    ("Chapter 3: Deep Learning & Foundation Models", 18),
    ("Chapter 4: AI Development Framework (PyTorch)", 12),
    ("Chapter 5: AI Business Process & Prompt Engineering", 9),
    ("Chapter 6: Cutting-Edge AI Applications", 3),
]


def load_database():
    if not DB_PATH or not os.path.exists(DB_PATH):
        cprint("Error: Question database not found! Checked locations:\n" + "\n".join(POSSIBLE_PATHS), Colors.RED, bold=True)
        sys.exit(1)
    with open(DB_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def format_time(seconds):
    seconds = max(0, int(seconds))
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins:02d}:{secs:02d}"


def normalize_cbt_answer(ans_str):
    """Normalize objective CBT answer string to sorted uppercase letters A-D."""
    if not ans_str:
        return ""
    cleaned = ans_str.upper().strip()
    if cleaned in ('TRUE', 'T'):
        return 'A'
    if cleaned in ('FALSE', 'F'):
        return 'B'
    if not re.fullmatch(r'[A-D,\s]+', cleaned):
        return ""
    chars = [c for c in cleaned if c in 'ABCD']
    return "".join(sorted(set(chars)))


def normalize_fib_text(text):
    """Normalize fill-in-the-blank text for flexible case-insensitive grading."""
    s = (text or "").strip().lower()
    s = re.sub(r'\s+', ' ', s)
    return s


def is_answer_correct(question, user_ans):
    """Evaluate correctness for both CBT objective items and Fill-in-the-Blank items."""
    if not user_ans:
        return False
    if question.get('type') == 'Fill-in-the-Blank Question':
        u_norm = normalize_fib_text(user_ans)
        u_compact = re.sub(r'[\s_]+', '', u_norm)
        accepted = question.get('accepted_answers') or [question.get('answer', '')]
        for cand in accepted:
            c_norm = normalize_fib_text(cand)
            c_compact = re.sub(r'[\s_]+', '', c_norm)
            if u_norm == c_norm or (c_compact and u_compact == c_compact):
                return True
        return False
    correct_norm = normalize_cbt_answer(question.get('answer', ''))
    return normalize_cbt_answer(user_ans) == correct_norm


def interleave_and_score(selected, target_total):
    """Interleave question types Pearson VUE style and assign exact integer points."""
    num_q = len(selected)
    if num_q == 0:
        return []
    base_pts = target_total // num_q
    remainder = target_total - (base_pts * num_q)

    singles = [q for q in selected if q.get('type') == 'Single-Answer Question']
    tfs = [q for q in selected if q.get('type') == 'True or False']
    multis = [q for q in selected if q.get('type') == 'Multiple-Answer Question']
    others = [q for q in selected if q.get('type') not in ('Single-Answer Question', 'True or False', 'Multiple-Answer Question')]

    interleaved = []
    max_len = max(len(singles), len(tfs), len(multis), len(others), 1)
    for i in range(max_len):
        if i < len(singles):
            interleaved.append(singles[i])
        if i < len(tfs):
            interleaved.append(tfs[i])
        if i < len(multis):
            interleaved.append(multis[i])
        if i < len(others):
            interleaved.append(others[i])

    final_questions = interleaved[:num_q]
    for idx, q in enumerate(final_questions):
        q_copy = dict(q)
        q_copy['exam_pts'] = base_pts + (1 if idx < remainder else 0)
        final_questions[idx] = q_copy
    return final_questions


def select_exam_questions(all_questions, mode, chapter_idx=None):
    """
    Selects and randomizes questions for 5 distinct modes:
    1: Official Real Exam Simulation (60Q Pearson VUE Recalls, 1000 pts)
    2: Official Syllabus-Weighted Mock Exam (60Q CBT matching 10/20/30/20/15/5% weights, 1000 pts)
    3: Hard & Tricky Exam Traps Sprint (20Q High-Difficulty CBT items, 300 pts)
    4: Code & Terminology Fill-in-the-Blank Drill (20Q Active Recall items, 300 pts)
    5: Chapter-Focused Practice (20Q CBT items from chosen Chapter 1-6, 300 pts)
    """
    cbt_pool = [q for q in all_questions if q.get('type') != 'Fill-in-the-Blank Question']

    if mode == 1:
        recall_pool = [q for q in all_questions if q.get('is_real_recall')]
        random.shuffle(recall_pool)
        return interleave_and_score(recall_pool[:60], target_total=1000)

    elif mode == 2:
        selected = []
        used_ids = set()
        for ch_name, quota in CANONICAL_CHAPTERS:
            ch_items = [q for q in cbt_pool if q.get('module') == ch_name]
            random.shuffle(ch_items)
            picked = ch_items[:quota]
            selected.extend(picked)
            used_ids.update(q['id'] for q in picked)
        if len(selected) < 60:
            leftovers = [q for q in cbt_pool if q['id'] not in used_ids]
            random.shuffle(leftovers)
            selected.extend(leftovers[:60 - len(selected)])
        random.shuffle(selected)
        return interleave_and_score(selected[:60], target_total=1000)

    elif mode == 3:
        tricky_pool = [q for q in cbt_pool if q.get('difficulty') == 'tricky']
        random.shuffle(tricky_pool)
        return interleave_and_score(tricky_pool[:20], target_total=300)

    elif mode == 4:
        fib_pool = [q for q in all_questions if q.get('type') == 'Fill-in-the-Blank Question']
        cnn_softmax_fibs = [
            q for q in fib_pool
            if q.get('source_set') in ('CNN Code & Math Mastery', 'CNN & Softmax Mastery')
            or any(k in q.get('question', '').lower() for k in ('cnn', 'conv', 'softmax'))
        ]
        other_fibs = [q for q in fib_pool if q not in cnn_softmax_fibs]
        random.shuffle(cnn_softmax_fibs)
        random.shuffle(other_fibs)
        picked = cnn_softmax_fibs[:14] + other_fibs[:20 - len(cnn_softmax_fibs[:14])]
        random.shuffle(picked)
        return interleave_and_score(picked[:20], target_total=300)

    elif mode == 5 and chapter_idx is not None:
        ch_name = CANONICAL_CHAPTERS[chapter_idx][0]
        ch_pool = [q for q in cbt_pool if q.get('module') == ch_name]
        random.shuffle(ch_pool)
        return interleave_and_score(ch_pool[:20], target_total=300)

    return []


def run_exam_session(questions, mode_title, time_limit_minutes=90):
    """Run an interactive exam session. Returns 'retake' if user chooses retake, else 'exit'."""
    total_q = len(questions)
    user_answers = {i: "" for i in range(total_q)}
    flagged = {i: False for i in range(total_q)}
    show_slide_ref = {i: False for i in range(total_q)}

    start_time = time.time()
    total_seconds = time_limit_minutes * 60
    current_idx = 0

    while True:
        elapsed = time.time() - start_time
        remaining = total_seconds - elapsed
        if remaining <= 0:
            cprint(f"\nTIME IS UP! The {time_limit_minutes}-minute examination window has expired.", Colors.RED, bold=True)
            time.sleep(2)
            break

        clear_screen()
        q = questions[current_idx]
        is_fib = (q.get('type') == 'Fill-in-the-Blank Question')

        ver_badge = (
            f"{Colors.GREEN}[VERIFIED SLIDE CITATION]{Colors.RESET}"
            if q.get('verified_against_official_slides')
            else f"{Colors.YELLOW}[PRACTICE BANK]{Colors.RESET}"
        )
        diff = q.get('difficulty', 'moderate')
        tier_badge = (
            f"{Colors.MAGENTA}[Level: Hard & Tricky]{Colors.RESET}"
            if diff == 'tricky'
            else f"{Colors.BLUE}[Level: Moderate]{Colors.RESET}"
        )
        flag_status = f"{Colors.YELLOW}[★ FLAGGED]{Colors.RESET}" if flagged[current_idx] else ""

        # Header Bar
        cprint("==========================================================================================", Colors.CYAN)
        cprint(f"  HCIA-AI V4.0 EXAM SIMULATOR • {mode_title.upper()}", Colors.BOLD)
        cprint(f"  Question {current_idx + 1} of {total_q}  |  Type: {q.get('type')}  |  Points: {q['exam_pts']}  |  Time: {format_time(remaining)}  {flag_status}", Colors.CYAN)
        cprint(f"  {q.get('module', 'General AI')}  |  {tier_badge}  |  {ver_badge}", Colors.DIM)
        cprint("==========================================================================================", Colors.CYAN)
        print()

        # Question Text
        cprint(f"Q{current_idx + 1}. {q['question']}", Colors.BOLD)
        print()

        # Options or Fill-in-the-Blank Prompt
        if is_fib:
            cprint("   [Fill-in-the-Blank: Type the exact missing keyword, API name, or number]", Colors.YELLOW)
        else:
            for opt in q.get('options', []):
                print(f"   {opt}")
        print()

        # Current Answer Display
        ans_now = user_answers[current_idx]
        if ans_now:
            cprint(f"Current Answer: {ans_now}", Colors.GREEN, bold=True)
        else:
            cprint("Current Answer: [None - Unanswered]", Colors.DIM)
        print()

        # Inline Official Slide Reference Toggle Box
        if show_slide_ref[current_idx]:
            cprint("┌────────────────────────────────────────────────────────────────────────────────────────┐", Colors.YELLOW)
            cprint("│ OFFICIAL HUAWEI COURSEWARE REFERENCE                                                   │", Colors.YELLOW, bold=True)
            cprint("├────────────────────────────────────────────────────────────────────────────────────────┤", Colors.YELLOW)
            ref_text = q.get('official_source_reference', 'No reference available.')
            for chunk in ref_text.split(' | '):
                cprint(f"│ • {chunk}", Colors.CYAN)
            cprint("│ Source: 01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf                │", Colors.DIM)
            cprint("└────────────────────────────────────────────────────────────────────────────────────────┘", Colors.YELLOW)
            print()

        # Navigation Instructions
        cprint("------------------------------------------------------------------------------------------", Colors.DIM)
        if is_fib:
            cprint("Commands: Type answer text  |  [/s] Slide Ref  |  [/n] Next  |  [/b] Back  |  [/f] Flag  |  [/r] Review  |  [/q] Quit", Colors.DIM)
        else:
            cprint("Commands: [A-D] Answer  |  [S] Slide Ref  |  [N]ext  |  [B]ack  |  [F]lag  |  [R]eview  |  [Q]uit", Colors.DIM)
        cprint("------------------------------------------------------------------------------------------", Colors.DIM)

        user_input = input(f"{Colors.BOLD}Enter Answer / Command > {Colors.RESET}").strip()
        cmd = user_input.lower()

        if not user_input:
            if current_idx < total_q - 1:
                current_idx += 1
            else:
                chosen_q = show_review_screen(questions, user_answers, flagged, remaining)
                if chosen_q == -1:
                    break
                current_idx = chosen_q
            continue

        # Slash commands work in ALL modes; bare single-letter commands work in CBT modes
        nav_cmd = cmd[1:] if cmd.startswith('/') else (cmd if not is_fib else None)

        if nav_cmd == 's':
            show_slide_ref[current_idx] = not show_slide_ref[current_idx]
            continue
        elif nav_cmd == 'n':
            if current_idx < total_q - 1:
                current_idx += 1
            else:
                chosen_q = show_review_screen(questions, user_answers, flagged, remaining)
                if chosen_q == -1:
                    break
                current_idx = chosen_q
        elif nav_cmd == 'b':
            if current_idx > 0:
                current_idx -= 1
        elif nav_cmd == 'f':
            flagged[current_idx] = not flagged[current_idx]
        elif nav_cmd == 'r':
            chosen_q = show_review_screen(questions, user_answers, flagged, remaining)
            if chosen_q == -1:
                break
            current_idx = chosen_q
        elif nav_cmd == 'q':
            confirm = input("Are you sure you want to exit and grade the exam now? (y/n): ").strip().lower()
            if confirm == 'y':
                break
        elif is_fib:
            user_answers[current_idx] = user_input
            if current_idx < total_q - 1:
                current_idx += 1
            else:
                chosen_q = show_review_screen(questions, user_answers, flagged, remaining)
                if chosen_q == -1:
                    break
                current_idx = chosen_q
        else:
            norm = normalize_cbt_answer(user_input)
            if norm:
                user_answers[current_idx] = norm
                if q.get('type') in ('Single-Answer Question', 'True or False'):
                    if current_idx < total_q - 1:
                        current_idx += 1
                    else:
                        chosen_q = show_review_screen(questions, user_answers, flagged, remaining)
                        if chosen_q == -1:
                            break
                        current_idx = chosen_q
            else:
                cprint("Invalid input! Enter option letters [A-D] (e.g. A or ACD), [S] for slide citation, or navigation commands.", Colors.RED)
                time.sleep(1)

    return generate_score_report(questions, user_answers, mode_title, elapsed=time.time() - start_time)


def show_review_screen(questions, user_answers, flagged, remaining):
    """Pearson VUE Review Grid before final submission."""
    total_q = len(questions)
    while True:
        clear_screen()
        cprint("==========================================================================================", Colors.YELLOW)
        cprint("                        PEARSON VUE EXAM REVIEW SCREEN                                    ", Colors.BOLD)
        cprint(f"  Time Remaining: {format_time(remaining)}  |  Total Items: {total_q}", Colors.YELLOW)
        cprint("==========================================================================================", Colors.YELLOW)
        print()

        answered_cnt = sum(1 for a in user_answers.values() if a)
        unanswered_cnt = total_q - answered_cnt
        flagged_cnt = sum(1 for f in flagged.values() if f)

        cprint(f"  Status Summary:  [✓] Answered: {answered_cnt}  |  [ ] Unanswered: {unanswered_cnt}  |  [★] Flagged: {flagged_cnt}", Colors.CYAN, bold=True)
        print()

        cols = 3
        rows = (total_q + cols - 1) // cols
        for r in range(rows):
            line_str = ""
            for c in range(cols):
                idx = r + c * rows
                if idx < total_q:
                    ans = user_answers[idx]
                    is_flag = flagged[idx]
                    diff_sym = "[T]" if questions[idx].get('difficulty') == 'tricky' else "[M]"
                    status_symbol = "[✓]" if ans else "[ ]"
                    flag_symbol = "★" if is_flag else " "
                    short_ans = (ans[:6] + "..") if len(ans) > 8 else ans
                    ans_label = f"({short_ans})" if ans else "(--)"
                    col_text = f"Q{idx+1:02d} {flag_symbol}{status_symbol}{diff_sym} {ans_label:<8}"
                    line_str += f"{col_text:<29}"
            print(f"  {line_str}")
        print()
        cprint("------------------------------------------------------------------------------------------", Colors.DIM)
        cprint("Legend: [M] Moderate  |  [T] Tricky  |  [✓] Answered  |  ★ Flagged", Colors.DIM)
        cprint("Commands:", Colors.BOLD)
        print(f"  • Enter question number (1 - {total_q}) to jump directly to that question")
        print("  • Enter 'U' to jump to first unanswered question")
        print("  • Enter 'F' to jump to first flagged question")
        print("  • Enter 'FINISH' to submit your exam and view diagnostic score report")
        print("  • Enter 'RETURN' to resume taking the exam")
        cprint("------------------------------------------------------------------------------------------", Colors.DIM)

        choice = input(f"{Colors.BOLD}Review Command > {Colors.RESET}").strip().upper()

        if choice in ('FINISH', 'SUBMIT', 'END'):
            if unanswered_cnt > 0:
                cprint(f"\nWARNING: You still have {unanswered_cnt} unanswered questions!", Colors.YELLOW, bold=True)
                confirm = input("Submit and grade the exam anyway? (yes/no): ").strip().lower()
                if confirm in ('y', 'yes'):
                    return -1
            else:
                return -1
        elif choice in ('RETURN', 'RESUME', 'R', ''):
            return 0
        elif choice == 'U':
            for i in range(total_q):
                if not user_answers[i]:
                    return i
            cprint("No unanswered questions remaining!", Colors.GREEN)
            time.sleep(1)
        elif choice == 'F':
            for i in range(total_q):
                if flagged[i]:
                    return i
            cprint("No flagged questions remaining!", Colors.GREEN)
            time.sleep(1)
        elif choice.isdigit():
            q_num = int(choice)
            if 1 <= q_num <= total_q:
                return q_num - 1
            cprint(f"Please enter a valid question number between 1 and {total_q}!", Colors.RED)
            time.sleep(1)
        else:
            cprint("Invalid command. Please try again.", Colors.RED)
            time.sleep(1)


def sort_module_keys(keys):
    order = {name: idx for idx, (name, _) in enumerate(CANONICAL_CHAPTERS)}
    return sorted(keys, key=lambda k: (order.get(k, 99), k))


def generate_score_report(questions, user_answers, mode_title, elapsed):
    clear_screen()
    total_q = len(questions)
    earned_pts = 0
    max_pts = sum(q['exam_pts'] for q in questions)
    pass_pts = 600 if max_pts == 1000 else int(round(max_pts * 0.6))

    incorrect_list = []
    module_stats = {}
    type_stats = {}

    for idx, q in enumerate(questions):
        user_ans = user_answers[idx]
        is_fib = (q.get('type') == 'Fill-in-the-Blank Question')
        correct_disp = q.get('answer', '') if is_fib else normalize_cbt_answer(q.get('answer', ''))
        is_correct = is_answer_correct(q, user_ans)

        pts = q['exam_pts']
        mod = q.get('module', 'General')
        qtype = q.get('type', 'Standard')
        diff = q.get('difficulty', 'moderate')

        if mod not in module_stats:
            module_stats[mod] = {'earned': 0, 'total': 0, 'correct': 0, 'count': 0}
        module_stats[mod]['total'] += pts
        module_stats[mod]['count'] += 1

        if qtype not in type_stats:
            type_stats[qtype] = {'correct': 0, 'count': 0}
        type_stats[qtype]['count'] += 1

        if is_correct:
            earned_pts += pts
            module_stats[mod]['earned'] += pts
            module_stats[mod]['correct'] += 1
            type_stats[qtype]['correct'] += 1
        else:
            incorrect_list.append({
                'num': idx + 1,
                'question': q['question'],
                'options': q.get('options', []),
                'user_ans': user_ans if user_ans else 'Unanswered',
                'correct_ans': correct_disp,
                'explanation': q.get('explanation', ''),
                'official_ref': q.get('official_source_reference', ''),
                'module': mod,
                'difficulty': diff,
                'points': pts,
            })

    pct = (earned_pts / max_pts) * 100 if max_pts > 0 else 0.0
    is_passed = (earned_pts >= pass_pts)

    cprint("==========================================================================================", Colors.BLUE)
    cprint("                   HUAWEI HCIA-AI V4.0 • OFFICIAL EXAM SCORE REPORT                       ", Colors.BOLD)
    cprint("==========================================================================================", Colors.BLUE)
    print()
    print(f"  Examination Mode:  {mode_title}")
    print(f"  Date & Time:       {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Time Elapsed:      {format_time(elapsed)}")
    print(f"  Total Questions:   {total_q}")
    print(f"  Passing Threshold: {pass_pts} / {max_pts} Points (60.0%)")
    print()
    cprint("------------------------------------------------------------------------------------------", Colors.DIM)

    if is_passed:
        cprint(f"  FINAL SCORE: {earned_pts} / {max_pts} Points  ({pct:.1f}%)", Colors.GREEN, bold=True)
        cprint("  VERDICT:     CONGRATULATIONS! YOU PASSED", Colors.GREEN, bold=True)
    else:
        cprint(f"  FINAL SCORE: {earned_pts} / {max_pts} Points  ({pct:.1f}%)", Colors.RED, bold=True)
        cprint("  VERDICT:     DID NOT PASS - REVIEW & RETAKE RECOMMENDED", Colors.RED, bold=True)
        pts_needed = max(0, pass_pts - earned_pts)
        cprint(f"  Gap to Pass: You need {pts_needed} more points to reach the {pass_pts}-point threshold.", Colors.YELLOW)

    cprint("------------------------------------------------------------------------------------------", Colors.DIM)
    print()

    cprint("Performance by Official Syllabus Chapter:", Colors.BOLD)
    for mod in sort_module_keys(module_stats.keys()):
        s = module_stats[mod]
        m_pct = (s['earned'] / s['total']) * 100 if s['total'] > 0 else 0
        filled = int(m_pct // 10)
        bar = "█" * filled + "░" * (10 - filled)
        color = Colors.GREEN if m_pct >= 60 else Colors.RED
        cprint(f"  • {mod:<52} [{bar}] {s['earned']:>3}/{s['total']:<3} pts ({m_pct:>5.1f}%)", color)
    print()

    while True:
        cprint("==========================================================================================", Colors.BLUE)
        print("Options:")
        print("  [1] Review Missed Questions (With Official Slide Citations & Trap Analysis)")
        print("  [2] Save Diagnostic Score Report (.txt)")
        print("  [3] Return to Main Menu / Retake Exam")
        print("  [Q] Exit Simulator")
        cprint("==========================================================================================", Colors.BLUE)

        rep_choice = input(f"{Colors.BOLD}Select Option > {Colors.RESET}").strip().lower()
        if rep_choice == '1':
            review_missed_questions(incorrect_list)
        elif rep_choice == '2':
            save_report_file(earned_pts, max_pts, pass_pts, pct, is_passed, module_stats, incorrect_list, mode_title)
        elif rep_choice == '3':
            return 'retake'
        elif rep_choice in ('q', 'exit', 'quit'):
            cprint("\nGood luck on your official HCIA-AI V4.0 Pearson VUE exam!", Colors.CYAN, bold=True)
            return 'exit'
        else:
            cprint("Invalid choice, please select 1, 2, 3, or Q.", Colors.RED)


def review_missed_questions(incorrect_list):
    if not incorrect_list:
        cprint("\nPERFECT SCORE! You answered every question correctly in this session!", Colors.GREEN, bold=True)
        input("\nPress [Enter] to return...")
        return

    clear_screen()
    cprint("==========================================================================================", Colors.RED)
    cprint(f"               DETAILED REVIEW OF MISSED QUESTIONS ({len(incorrect_list)} ITEMS)                   ", Colors.BOLD)
    cprint("==========================================================================================", Colors.RED)
    print()

    for item in incorrect_list:
        tier_str = "Hard & Tricky" if item.get('difficulty') == 'tricky' else "Moderate"
        cprint(f"Question #{item['num']} • {item['module']} • [{tier_str}] ({item['points']} Points)", Colors.YELLOW, bold=True)
        print(f"Prompt: {item['question']}")
        print()
        if item['options']:
            print("Options:")
            for opt in item['options']:
                print(f"  {opt}")
            print()
        cprint(f"Your Answer:     {item['user_ans']}", Colors.RED, bold=True)
        cprint(f"Correct Answer:  {item['correct_ans']}", Colors.GREEN, bold=True)
        print()

        if item.get('official_ref'):
            cprint("┌────────────────────────────────────────────────────────────────────────────────────────┐", Colors.CYAN)
            cprint("│ OFFICIAL HUAWEI SLIDE REFERENCE                                                        │", Colors.CYAN, bold=True)
            cprint("├────────────────────────────────────────────────────────────────────────────────────────┤", Colors.CYAN)
            for chunk in item['official_ref'].split(' | '):
                cprint(f"│ {chunk}", Colors.YELLOW)
            cprint("│ Source: 01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf                │", Colors.DIM)
            cprint("└────────────────────────────────────────────────────────────────────────────────────────┘", Colors.CYAN)

        if item.get('explanation'):
            clean_expl = (
                item['explanation']
                .replace('<b>', '').replace('</b>', '')
                .replace('<i>', '').replace('</i>', '')
                .replace('<br/>', '\n')
            )
            print(f"\nExplanation & Trap Analysis:\n{clean_expl}")

        cprint("------------------------------------------------------------------------------------------", Colors.DIM)
        print()

    input("\nPress [Enter] to return to Score Report...")


def save_report_file(earned_pts, max_pts, pass_pts, pct, is_passed, module_stats, incorrect_list, mode_title):
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"HCIA_AI_Exam_Report_{timestamp}.txt"
    filepath = os.path.join(CURRENT_DIR, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("==========================================================================================\n")
        f.write("                   HUAWEI HCIA-AI V4.0 • OFFICIAL EXAM SCORE REPORT                       \n")
        f.write("==========================================================================================\n\n")
        f.write(f"Examination Mode:  {mode_title}\n")
        f.write(f"Date & Time:       {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Score:             {earned_pts} / {max_pts} Points ({pct:.1f}%)\n")
        f.write(f"Passing Threshold: {pass_pts} / {max_pts} Points (60.0%)\n")
        f.write(f"Verdict:           {'PASS' if is_passed else 'FAIL'}\n\n")

        f.write("Performance by Official Syllabus Chapter:\n")
        for mod in sort_module_keys(module_stats.keys()):
            s = module_stats[mod]
            m_pct = (s['earned'] / s['total']) * 100 if s['total'] > 0 else 0
            f.write(f"  • {mod:<52} : {s['earned']:>3}/{s['total']:<3} pts ({m_pct:>5.1f}%)\n")
        f.write("\n")

        if incorrect_list:
            f.write("==========================================================================================\n")
            f.write(f"Missed Questions ({len(incorrect_list)} Items):\n")
            f.write("==========================================================================================\n\n")
            for item in incorrect_list:
                f.write(f"Q#{item['num']} ({item['module']}): {item['question']}\n")
                f.write(f"Your Answer:    {item['user_ans']}\n")
                f.write(f"Correct Answer: {item['correct_ans']}\n")
                if item.get('official_ref'):
                    f.write(f"Official Slide Reference: {item['official_ref']}\n")
                if item.get('explanation'):
                    clean_expl = (
                        item['explanation']
                        .replace('<b>', '').replace('</b>', '')
                        .replace('<i>', '').replace('</i>', '')
                        .replace('<br/>', '\n')
                    )
                    f.write(f"Explanation:    {clean_expl}\n")
                f.write("------------------------------------------------------------------------------------------\n\n")

    cprint(f"\n[OK] Diagnostic score report saved to: {filepath}", Colors.GREEN, bold=True)
    time.sleep(2)


def prompt_chapter_selection():
    """Prompt user to pick Chapter 1-6 for Mode 5."""
    clear_screen()
    cprint("==========================================================================================", Colors.CYAN)
    cprint("  SELECT OFFICIAL HUAWEI HCIA-AI V4.0 SYLLABUS CHAPTER", Colors.BOLD)
    cprint("==========================================================================================", Colors.CYAN)
    print()
    weights = ["10%", "20%", "30%", "20%", "15%", "5%"]
    for idx, (ch_name, _) in enumerate(CANONICAL_CHAPTERS):
        print(f"  [{idx + 1}] {ch_name:<54} (Exam Weight: {weights[idx]})")
    print("  [B] Back to Main Menu")
    print()
    choice = input(f"{Colors.BOLD}Select Chapter (1-6 or B) > {Colors.RESET}").strip().lower()
    if choice in ('1', '2', '3', '4', '5', '6'):
        return int(choice) - 1
    return None


def main():
    db = load_database()
    all_qs = db.get('questions', [])
    total_bank = len(all_qs)
    recall_count = sum(1 for q in all_qs if q.get('is_real_recall'))

    while True:
        clear_screen()
        cprint("==========================================================================================", Colors.CYAN)
        cprint("  HUAWEI CERTIFIED ICT ASSOCIATE (HCIA-AI V4.0) • INTERACTIVE CBT EXAM SIMULATOR", Colors.BOLD)
        cprint(f"  Authentic Pearson VUE Testing Engine • {total_bank} Verified V4.0 Items • v2.1 (Dec 2026)", Colors.CYAN)
        cprint("  Primary Source: 01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf (473 Slides)", Colors.DIM)
        cprint("==========================================================================================", Colors.CYAN)
        print()
        cprint("Select Examination Mode:", Colors.BOLD)
        print()
        cprint("  [1] Official Real Exam Simulation (60Q Pearson VUE Recalls · 90 Min · 1000 Pts)", Colors.GREEN, bold=True)
        print(f"      • 60Q sampled from {recall_count} authentic candidate-recalled questions with 6-chapter diagnostics")
        print()
        cprint("  [2] Official Syllabus-Weighted Mock Exam (60Q Blueprint · 90 Min · 1000 Pts) ⭐ RECOMMENDED", Colors.YELLOW, bold=True)
        print("      • Exact H13-311_V4.0 module distribution: Ch1 10% · Ch2 20% · Ch3 30% · Ch4 20% · Ch5 15% · Ch6 5%")
        print("      • Press [S] on any item to toggle inline Huawei slide citations")
        print()
        print("  [3] Hard & Tricky Exam Traps Sprint (20Q High-Difficulty · 25 Min · 300 Pts)")
        print("      • Intensive drill targeting subtle Pearson VUE wording traps & multi-select items")
        print()
        print("  [4] CNN, Softmax & PyTorch Code Fill-in-the-Blank Drill (20Q · 25 Min · 300 Pts)")
        print("      • Prioritizes CNN shape/parameter math, Softmax/CrossEntropy & PyTorch/Scikit-Learn APIs")
        print()
        print("  [5] Chapter-Focused Practice (Choose Chapter 01–06 · 20Q · 25 Min · 300 Pts)")
        print("      • Targeted drill on a single Huawei HCIA-AI V4.0 syllabus module")
        print()
        print("  [Q] Exit Simulator")
        print()
        cprint("------------------------------------------------------------------------------------------", Colors.DIM)

        choice = input(f"{Colors.BOLD}Enter Mode (1, 2, 3, 4, 5, or Q) > {Colors.RESET}").strip().lower()

        if choice == '1':
            selected_qs = select_exam_questions(all_qs, mode=1)
            action = run_exam_session(selected_qs, "Official Real Exam Simulation (60Q)", time_limit_minutes=90)
            if action != 'retake':
                break
        elif choice == '2':
            selected_qs = select_exam_questions(all_qs, mode=2)
            action = run_exam_session(selected_qs, "Official Syllabus-Weighted Mock Exam (60Q)", time_limit_minutes=90)
            if action != 'retake':
                break
        elif choice == '3':
            selected_qs = select_exam_questions(all_qs, mode=3)
            action = run_exam_session(selected_qs, "Hard & Tricky Exam Traps Sprint (20Q)", time_limit_minutes=25)
            if action != 'retake':
                break
        elif choice == '4':
            selected_qs = select_exam_questions(all_qs, mode=4)
            action = run_exam_session(selected_qs, "Code & Terminology Fill-in-the-Blank Drill (20Q)", time_limit_minutes=25)
            if action != 'retake':
                break
        elif choice == '5':
            ch_idx = prompt_chapter_selection()
            if ch_idx is None:
                continue
            ch_title = CANONICAL_CHAPTERS[ch_idx][0]
            selected_qs = select_exam_questions(all_qs, mode=5, chapter_idx=ch_idx)
            action = run_exam_session(selected_qs, f"{ch_title} (20Q)", time_limit_minutes=25)
            if action != 'retake':
                break
        elif choice in ('q', 'exit', 'quit'):
            cprint("\nExiting Exam Simulator. Good luck with your study!", Colors.CYAN)
            break
        else:
            cprint("Invalid choice, please select 1, 2, 3, 4, 5, or Q.", Colors.RED)
            time.sleep(1)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
import os
import re
from html.parser import HTMLParser
from pathlib import Path
import json

class DiscordMessageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.messages = []
        self.current_message = {}
        self.in_author = False
        self.in_content = False
        self.in_timestamp = False
        self.current_text = ""
        
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        if 'class' in attrs_dict:
            if 'chatlog__author' in attrs_dict['class']:
                self.in_author = True
            elif 'chatlog__content' in attrs_dict['class']:
                self.in_content = True
            elif 'chatlog__timestamp' in attrs_dict['class'] or 'chatlog__system-notification-timestamp' in attrs_dict['class']:
                self.in_timestamp = True
                
    def handle_endtag(self, tag):
        if self.in_author or self.in_content or self.in_timestamp:
            self.current_text = self.current_text.strip()
            if self.current_text:
                if self.in_author:
                    self.current_message['author'] = self.current_text
                elif self.in_content:
                    self.current_message['content'] = self.current_text
                elif self.in_timestamp:
                    self.current_message['timestamp'] = self.current_text
            
            self.in_author = False
            self.in_content = False
            self.in_timestamp = False
            self.current_text = ""
            
    def handle_data(self, data):
        if self.in_author or self.in_content or self.in_timestamp:
            self.current_text += data

def extract_messages(html_file):
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all message containers
    message_pattern = r'data-message-id="(\d+)".*?<span class="chatlog__system-notification-author.*?">(.*?)</span>.*?<span>(.*?)joined the server\.</span>'
    messages = []
    
    # Extract join messages
    for match in re.finditer(message_pattern, content, re.DOTALL):
        messages.append({
            'type': 'join',
            'author': match.group(2).strip(),
            'timestamp': ''
        })
    
    # Extract regular messages  
    msg_container_pattern = r'class="chatlog__message-container[^"]*".*?data-message-id="(\d+)".*?class="chatlog__author[^"]*"[^>]*>(.*?)</span>.*?class="chatlog__content[^"]*"[^>]*>(.*?)</div>.*?<a href=[^>]*>(.*?)</a>'
    
    for match in re.finditer(msg_container_pattern, content, re.DOTALL):
        content_text = re.sub(r'<[^>]+>', '', match.group(3)).strip()
        if content_text and not 'joined the server' in content_text:
            messages.append({
                'type': 'message',
                'author': re.sub(r'<[^>]+>', '', match.group(2)).strip(),
                'content': content_text,
                'timestamp': re.sub(r'<[^>]+>', '', match.group(4)).strip()
            })
    
    return messages

def extract_links_and_projects(content):
    """Extract GitHub links and project mentions"""
    projects = []
    github_pattern = r'https://github\.com/[^\s<>"\)]+'
    for match in re.finditer(github_pattern, content):
        link = match.group(0).rstrip('.,')
        projects.append(link)
    return list(set(projects))

def parse_all_files():
    workspace = Path('/workspace')
    html_files = list(workspace.glob('*.html'))
    
    all_data = {
        'messages': [],
        'projects': set(),
        'channels': {}
    }
    
    for html_file in html_files:
        channel_name = html_file.stem.split(' - ')[1] if ' - ' in html_file.stem else 'general'
        print(f"Parsing {html_file.name}...")
        
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract GitHub projects
        projects = extract_links_and_projects(content)
        all_data['projects'].update(projects)
        
        # Store by channel
        if channel_name not in all_data['channels']:
            all_data['channels'][channel_name] = []
        
        # Simple extraction of text content
        text_content = re.sub(r'<[^>]+>', ' ', content)
        text_content = re.sub(r'\s+', ' ', text_content).strip()
        
        all_data['channels'][channel_name].append({
            'file': html_file.name,
            'content_preview': text_content[:500] if len(text_content) > 500 else text_content
        })
    
    all_data['projects'] = list(all_data['projects'])
    return all_data

if __name__ == '__main__':
    data = parse_all_files()
    
    # Save parsed data
    with open('/workspace/parsed_data.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\nParsed {len(data['channels'])} channels")
    print(f"Found {len(data['projects'])} unique GitHub projects")
    print("\nProjects found:")
    for proj in data['projects'][:20]:
        print(f"  - {proj}")

-- Drop tables if they already exist
DROP TABLE IF EXISTS document_term_frequency;
DROP TABLE IF EXISTS search_history;
DROP TABLE IF EXISTS term;
DROP TABLE IF EXISTS document;

-- Document table
CREATE TABLE document (
    id SERIAL PRIMARY KEY,
    url TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    keywords TEXT
);

-- Term table
CREATE TABLE term (
    id SERIAL PRIMARY KEY,
    word VARCHAR(255) UNIQUE NOT NULL
);

-- Document-Term Frequency table
CREATE TABLE document_term_frequency (
    document_id INT NOT NULL,
    term_id INT NOT NULL,
    frequency INT NOT NULL,

    PRIMARY KEY (document_id, term_id),

    FOREIGN KEY (document_id)
        REFERENCES document(id)
        ON DELETE CASCADE,

    FOREIGN KEY (term_id)
        REFERENCES term(id)
        ON DELETE CASCADE
);

-- Search History
CREATE TABLE search_history (
    id SERIAL PRIMARY KEY,
    keyword VARCHAR(255) NOT NULL,
    searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for faster searching
CREATE INDEX idx_term_word
ON term(word);

CREATE INDEX idx_document_url
ON document(url);

CREATE INDEX idx_frequency
ON document_term_frequency(frequency);
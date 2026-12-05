package xiaozhi.modules.knowledge.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import xiaozhi.modules.knowledge.rag.KnowledgeBaseAdapterFactory;

/**
 * Basis PengetahuanKonfigurasi
 * KonfigurasiBasis PengetahuanBean
 */
@Configuration
public class KnowledgeBaseConfig {

    /**
 * KnowledgeBaseAdapterFactoryBean
 * @return KnowledgeBaseAdapterFactory
     */
    @Bean
    public KnowledgeBaseAdapterFactory knowledgeBaseAdapterFactory() {
        return new KnowledgeBaseAdapterFactory();
    }
}
class CustomPagination:
    page_size = 10

    def get_paginated_response(self, page, data):
        if page == 1:
            data = data[:self.page_size]
        else:
            end = self.page_size * page
            offset = end - self.page_size + 1
            data = data[offset:end]
        return {
            # 'count': data.count(),
            'current_page': page,
            'page_size': self.page_size,
            'results': data,
        }

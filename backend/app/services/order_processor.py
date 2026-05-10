def process_order(order_data: dict):
    # This is a 'God Method' that is way too long and complex
    if order_data:
        if 'id' in order_data:
            if order_data['status'] == 'NEW':
                if 'items' in order_data:
                    for item in order_data['items']:
                        if item['price'] > 0:
                            # MAGIC NUMBER: 0.15 is some kind of tax/discount but it's not named
                            item['final_price'] = item['price'] * 0.85 + 5.0
                            if item['final_price'] > 1000:
                                # MAGIC NUMBER: 0.9
                                item['final_price'] = item['final_price'] * 0.9
                        else:
                            # SILENT FAILURE: Just ignoring bad data without logging
                            pass
                
                # Doing billing logic inside the order processor
                try:
                    # Fake billing logic
                    pass
                except Exception:
                    # DANGEROUS: Silent exception catch-all
                    pass
                
                # Doing email logic inside the order processor
                if order_data.get('email'):
                    # Fake email logic
                    pass
                
                # MAGIC STRING: 'DB_STATUS_01'
                order_data['internal_state'] = 'DB_STATUS_01'
            elif order_data['status'] == 'PENDING':
                # More nested logic...
                if order_data.get('retry_count', 0) < 3:
                    order_data['retry_count'] = order_data.get('retry_count', 0) + 1
                else:
                    # MAGIC NUMBER: 99
                    order_data['error_code'] = 99
            else:
                pass
    return order_data

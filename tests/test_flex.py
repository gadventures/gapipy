# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import datetime
from decimal import Decimal
from unittest import TestCase

from gapipy.client import Client
from gapipy.models import (
    CancellationTermTerm,
    CancellationTermWindow,
    DocumentInfo,
    EffectiveDays,
    FlexTierTerm,
    FlexTierTermWindow,
)
from gapipy.models.room import Room
from gapipy.resources import (
    CancellationTerm,
    Customer,
    DepartureService,
    FlexCancellationTerm,
    FlexPlan,
    FlexPlanService,
    FlexPlanServiceAddon,
    FlexTier,
    ServiceCancellationTerm,
)
from gapipy.resources.booking.service_cancellation_term import (
    ServiceCancellationTermTerms,
    ServiceCancellationTermWindow,
)


# Payloads below mirror records served by https://rest.gadventures.com

FLEX_TIER_DATA = {
    'id': '1',
    'href': 'https://rest.gadventures.com/flex_tiers/1',
    'date_created': '2026-08-18T14:49:40Z',
    'name': 'Flexier',
    'product_line': 'FLEX',
    'booking_company': {'id': '1', 'href': 'https://rest.gadventures.com/booking_companies/1', 'name': 'G Adventures'},
    'terms': {
        'lifetime_deposit_retention': 'An amount equivalent to the deposit value of the tour is retained.',
        'windows': [
            {
                'effective_days': {'from_start_date': None, 'to_start_date': 60},
                'refund_percent': '100.00',
                'travel_credit_percent': '0.00',
            },
            {
                'effective_days': {'from_start_date': 59, 'to_start_date': 30},
                'refund_percent': '50.00',
                'travel_credit_percent': '50.00',
            },
        ],
    },
}

CANCELLATION_TERM_WINDOWS = [
    {
        'effective_from_date': None,
        'effective_from_datetime_utc': None,
        'effective_until_date': '2027-01-03',
        'effective_until_datetime_utc': '2027-01-04T05:00:00Z',
        'effective_days': {'from_start_date': None, 'to_start_date': 60},
        'refund_percent': '100.00',
        'travel_credit_percent': '0.00',
    },
    {
        'effective_from_date': '2027-01-04',
        'effective_from_datetime_utc': '2027-01-04T05:00:00Z',
        'effective_until_date': '2027-02-02',
        'effective_until_datetime_utc': '2027-02-03T05:00:00Z',
        'effective_days': {'from_start_date': 59, 'to_start_date': 30},
        'refund_percent': '50.00',
        'travel_credit_percent': '50.00',
    },
]

FLEX_PLAN_DATA = {
    'id': '188140',
    'href': 'https://rest.gadventures.com/flex_plans/188140',
    'date_created': '2026-12-01T21:08:52Z',
    'name': 'Flexier',
    'product_line': 'FLEX',
    'sku': 'FLEX-GAPSCCA270304-O1-188140',
    'type': 'flex_plans',
    'sub_type': 'Flex',
    'finish_date': '2027-01-03',
    'booking_company': {'id': '1', 'href': 'https://rest.gadventures.com/booking_companies/1'},
    'flex_tier': {'id': '1', 'href': 'https://rest.gadventures.com/flex_tiers/1', 'name': 'Flexier'},
    'flex_cancellation_terms': {'id': '188140', 'href': 'https://rest.gadventures.com/flex_cancellation_terms/188140'},
    'departure': {'id': '1242874', 'href': 'https://rest.gadventures.com/departures/1242874'},
    'availability': {'status': 'AVAILABLE'},
    'rooms': [
        {
            'code': 'STANDARD',
            'name': 'Standard',
            'price_bands': [
                {
                    'code': 'ADULT',
                    'name': 'Adult',
                    'min_age': 12,
                    'max_age': 100,
                    'prices': [
                        {'currency': 'CAD', 'amount': '198.00', 'deposit': '0.00', 'promotions': []},
                        {'currency': 'USD', 'amount': '160.00', 'deposit': '0.00', 'promotions': []},
                    ],
                },
            ],
        },
    ],
}

FLEX_CANCELLATION_TERM_DATA = {
    'id': '188140',
    'href': 'https://rest.gadventures.com/flex_cancellation_terms/188140',
    'name': 'Flexier',
    'flex_plan': {'id': '188140', 'href': 'https://rest.gadventures.com/flex_plans/188140'},
    'departure': {'id': '1242874', 'href': 'https://rest.gadventures.com/departures/1242874'},
    'booking_company': {'id': '1', 'href': 'https://rest.gadventures.com/booking_companies/1', 'name': 'G Adventures'},
    'terms_url': 'https://www.gadventures.com/terms-conditions/booking-terms/',
    'terms': {
        'lifetime_deposit_retention': 'An amount equivalent to the deposit value of the tour is retained.',
        'windows': CANCELLATION_TERM_WINDOWS,
    },
}

CANCELLATION_TERM_DATA = {
    'id': '1242874',
    'href': 'https://rest.gadventures.com/cancellation_terms/1242874',
    'name': 'Highlights of Chile & Argentina',
    'departure': {'id': '1242874', 'href': 'https://rest.gadventures.com/departures/1242874'},
    'booking_company': {'id': '1', 'href': 'https://rest.gadventures.com/booking_companies/1', 'name': 'G Adventures'},
    'terms_url': 'https://www.gadventures.com/terms-conditions/booking-terms/',
    'terms': {
        'lifetime_deposit_retention': 'An amount equivalent to the deposit value of the tour is retained.',
        'windows': CANCELLATION_TERM_WINDOWS,
    },
}

FLEX_PLAN_SERVICE_ADDON_DATA = {
    'id': 'order-abc-123',
    'href': 'https://rest.gadventures.com/flex_plan_service_addons/order-abc-123',
    'booking': {'id': '2261203'},
    'customer': {'id': '42'},
    'flex_plan_service': {'id': 'f987'},
    'order_url': 'https://app.tripadd.com/orders/zA_EfS23',
    'support_url': 'https://app.tripadd.com/orders/GADVVS08Y/support',
    'terms_url': 'https://app.tripadd.com/orders/GADVVS08Y/terms',
    'products': [
        {'category': 'LUGGAGE_PROTECTION', 'name': 'Delayed Luggage Protection'},
        {'category': 'ESIM', 'name': 'eSIM - 3GB'},
    ],
}

FLEX_PLAN_SERVICE_DATA = {
    'id': 'f987',
    'href': 'https://rest.gadventures.com/flex_plan_services/f987',
    'type': 'flex_plan_services',
    'name': 'Flexier',
    'status': 'Confirmed',
    'status_transitions': [],
    'sub_type': 'Flex',
    'customers': [
        {
            'id': '42',
            'href': 'https://rest.gadventures.com/customers/42',
            'name': {'legal_first_name': 'Jane', 'legal_last_name': 'Doe', 'title': 'Ms'},
        },
    ],
    'flags': [],
    'declined_reason': None,
    'associated_services': [
        {'id': 'd123', 'href': 'https://rest.gadventures.com/departure_services/d123'},
    ],
    'purchase_price': '150.00',
    'commission': '0.00',
    'start_date': '2027-03-04',
    'finish_date': '2027-03-14',
    'date_created': '2026-12-01T21:08:52Z',
    'booking': {'id': '2261203'},
    'product': {'id': '188140', 'href': 'https://rest.gadventures.com/flex_plans/188140'},
    'cancellation_terms': {'id': 'd123', 'href': 'https://rest.gadventures.com/service_cancellation_terms/d123'},
    'flex_plan_addons': [
        {'id': 'order-abc-123', 'href': 'https://rest.gadventures.com/flex_plan_service_addons/order-abc-123'},
        {'id': 'order-def-456', 'href': 'https://rest.gadventures.com/flex_plan_service_addons/order-def-456'},
    ],
    'documents': [{'id': 'doc-1', 'type': 'VOUCHER', 'mime_type': 'application/pdf'}],
}

SERVICE_CANCELLATION_TERM_DATA = {
    'id': 'd123',
    'href': 'https://rest.gadventures.com/service_cancellation_terms/d123',
    'date_created': '2026-12-01T21:08:52Z',
    'departure_service': {'id': 'd123', 'href': 'https://rest.gadventures.com/departure_services/d123'},
    'terms': {
        'type': 'flex_cancellation_terms',
        'terms': {'id': '188140', 'href': 'https://rest.gadventures.com/flex_cancellation_terms/188140', 'name': 'Flexier'},
    },
    'total_gross_amount': '1500.00',
    'lifetime_deposit_amount': '250.00',
    'refundable_amount': '1250.00',
    'windows': [
        {
            'effective_days': {'from_start_date': None, 'to_start_date': 60},
            'effective_from_date': None,
            'effective_from_datetime_utc': None,
            'effective_until_date': '2026-09-01',
            'effective_until_datetime_utc': '2026-09-02T04:00:00Z',
            'refund_amount': '1299.00',
            'travel_credit_amount': '0.00',
        },
    ],
}


class FlexTierTestCase(TestCase):

    def setUp(self):
        self.tier = FlexTier(FLEX_TIER_DATA, client=Client())

    def test_fields(self):
        self.assertEqual(self.tier.name, 'Flexier')
        self.assertEqual(self.tier.product_line, 'FLEX')
        self.assertEqual(self.tier.date_created, datetime.datetime(2026, 8, 18, 14, 49, 40))
        self.assertEqual(self.tier.booking_company.id, '1')

    def test_terms_windows_are_models(self):
        terms = self.tier.terms
        self.assertIsInstance(terms, FlexTierTerm)
        self.assertEqual(terms.lifetime_deposit_retention, FLEX_TIER_DATA['terms']['lifetime_deposit_retention'])

        window = terms.windows[1]
        self.assertIsInstance(window, FlexTierTermWindow)
        self.assertIsInstance(window.effective_days, EffectiveDays)
        self.assertEqual(window.effective_days.from_start_date, 59)
        self.assertEqual(window.effective_days.to_start_date, 30)
        self.assertEqual(window.refund_percent, Decimal('50.00'))
        self.assertEqual(window.travel_credit_percent, Decimal('50.00'))

    def test_to_dict_round_trips(self):
        self.assertEqual(self.tier.to_dict(), FLEX_TIER_DATA)


class FlexPlanTestCase(TestCase):

    def setUp(self):
        self.plan = FlexPlan(FLEX_PLAN_DATA, client=Client())

    def test_is_not_listable(self):
        self.assertFalse(FlexPlan._is_listable)

    def test_fields(self):
        self.assertEqual(self.plan.sku, 'FLEX-GAPSCCA270304-O1-188140')
        self.assertEqual(self.plan.type, 'flex_plans')
        self.assertEqual(self.plan.finish_date, datetime.date(2027, 1, 3))
        self.assertEqual(self.plan.date_created, datetime.datetime(2026, 12, 1, 21, 8, 52))
        self.assertEqual(self.plan.availability, {'status': 'AVAILABLE'})

    def test_resource_references_are_stubs(self):
        self.assertIsInstance(self.plan.flex_tier, FlexTier)
        self.assertTrue(self.plan.flex_tier.is_stub)
        self.assertEqual(self.plan.flex_tier.id, '1')

        self.assertIsInstance(self.plan.flex_cancellation_terms, FlexCancellationTerm)
        self.assertEqual(self.plan.flex_cancellation_terms.id, '188140')
        self.assertEqual(self.plan.departure.id, '1242874')
        self.assertEqual(self.plan.booking_company.id, '1')

    def test_rooms_are_room_models(self):
        room = self.plan.rooms[0]
        self.assertIsInstance(room, Room)
        self.assertEqual(room.code, 'STANDARD')
        price = room.price_bands[0].prices[1]
        self.assertEqual(price.currency, 'USD')
        self.assertEqual(price.amount, Decimal('160.00'))

    def test_to_dict_round_trips(self):
        self.assertEqual(self.plan.to_dict(), FLEX_PLAN_DATA)


class CancellationTermTestCase(TestCase):

    def test_is_not_listable(self):
        self.assertFalse(CancellationTerm._is_listable)
        self.assertFalse(FlexCancellationTerm._is_listable)

    def test_cancellation_term(self):
        term = CancellationTerm(CANCELLATION_TERM_DATA, client=Client())
        self.assertEqual(term.name, 'Highlights of Chile & Argentina')
        self.assertEqual(term.terms_url, CANCELLATION_TERM_DATA['terms_url'])
        self.assertEqual(term.departure.id, '1242874')
        self.assertEqual(term.booking_company.id, '1')
        self.assertIsInstance(term.terms, CancellationTermTerm)
        self.assertEqual(term.to_dict(), CANCELLATION_TERM_DATA)

    def test_flex_cancellation_term(self):
        term = FlexCancellationTerm(FLEX_CANCELLATION_TERM_DATA, client=Client())
        self.assertEqual(term.name, 'Flexier')
        self.assertIsInstance(term.flex_plan, FlexPlan)
        self.assertTrue(term.flex_plan.is_stub)
        self.assertEqual(term.flex_plan.id, '188140')
        self.assertEqual(term.departure.id, '1242874')
        self.assertIsInstance(term.terms, CancellationTermTerm)
        self.assertEqual(term.to_dict(), FLEX_CANCELLATION_TERM_DATA)

    def test_terms_windows_carry_resolved_dates(self):
        term = CancellationTerm(CANCELLATION_TERM_DATA, client=Client())
        windows = term.terms.windows
        self.assertEqual(len(windows), 2)

        unbounded, bounded = windows
        self.assertIsInstance(unbounded, CancellationTermWindow)
        self.assertIsNone(unbounded.effective_from_date)
        self.assertIsNone(unbounded.effective_from_datetime_utc)
        self.assertEqual(unbounded.effective_until_date, datetime.date(2027, 1, 3))
        self.assertEqual(unbounded.effective_until_datetime_utc, datetime.datetime(2027, 1, 4, 5, 0, 0))
        self.assertIsNone(unbounded.effective_days.from_start_date)
        self.assertEqual(unbounded.refund_percent, Decimal('100.00'))

        self.assertEqual(bounded.effective_from_date, datetime.date(2027, 1, 4))
        self.assertEqual(bounded.effective_days.from_start_date, 59)
        self.assertEqual(bounded.travel_credit_percent, Decimal('50.00'))


class FlexPlanServiceAddonTestCase(TestCase):

    def setUp(self):
        self.addon = FlexPlanServiceAddon(FLEX_PLAN_SERVICE_ADDON_DATA, client=Client())

    def test_resource_name(self):
        self.assertEqual(FlexPlanServiceAddon._resource_name, 'flex_plan_service_addons')

    def test_fields(self):
        self.assertEqual(self.addon.id, 'order-abc-123')
        self.assertEqual(self.addon.order_url, 'https://app.tripadd.com/orders/zA_EfS23')
        self.assertEqual(self.addon.support_url, 'https://app.tripadd.com/orders/GADVVS08Y/support')
        self.assertEqual(self.addon.terms_url, 'https://app.tripadd.com/orders/GADVVS08Y/terms')
        self.assertEqual(self.addon.products, FLEX_PLAN_SERVICE_ADDON_DATA['products'])

    def test_resource_references(self):
        self.assertIsInstance(self.addon.customer, Customer)
        self.assertEqual(self.addon.customer.id, '42')
        self.assertEqual(self.addon.booking.id, '2261203')
        self.assertIsInstance(self.addon.flex_plan_service, FlexPlanService)
        self.assertEqual(self.addon.flex_plan_service.id, 'f987')

    def test_to_dict_round_trips(self):
        self.assertEqual(self.addon.to_dict(), FLEX_PLAN_SERVICE_ADDON_DATA)


class FlexPlanServiceTestCase(TestCase):

    def setUp(self):
        self.service = FlexPlanService(FLEX_PLAN_SERVICE_DATA, client=Client())

    def test_service_fields(self):
        self.assertEqual(self.service.name, 'Flexier')
        self.assertEqual(self.service.status, 'Confirmed')
        self.assertEqual(self.service.purchase_price, Decimal('150.00'))
        self.assertEqual(self.service.commission, Decimal('0.00'))
        self.assertEqual(self.service.start_date, datetime.date(2027, 3, 4))
        self.assertEqual(self.service.date_created, datetime.datetime(2026, 12, 1, 21, 8, 52))
        self.assertIsNone(self.service.declined_reason)
        self.assertEqual(self.service.booking.id, '2261203')

    def test_product_is_a_flex_plan(self):
        self.assertIsInstance(self.service.product, FlexPlan)
        self.assertTrue(self.service.product.is_stub)
        self.assertEqual(self.service.product.id, '188140')

    def test_cancellation_terms(self):
        self.assertIsInstance(self.service.cancellation_terms, ServiceCancellationTerm)
        self.assertEqual(self.service.cancellation_terms.id, 'd123')

    def test_customers_are_customer_stubs(self):
        customer = self.service.customers[0]
        self.assertIsInstance(customer, Customer)
        self.assertTrue(customer.is_stub)
        self.assertEqual(customer.id, '42')

    def test_flex_plan_addons(self):
        addons = self.service.flex_plan_addons
        self.assertEqual(len(addons), 2)
        for addon in addons:
            self.assertIsInstance(addon, FlexPlanServiceAddon)
            self.assertTrue(addon.is_stub)
        self.assertEqual([addon.id for addon in addons], ['order-abc-123', 'order-def-456'])

    def test_documents(self):
        self.assertEqual(len(self.service.documents), 1)
        self.assertIsInstance(self.service.documents[0], DocumentInfo)
        self.assertEqual(self.service.documents[0].type, 'VOUCHER')

    def test_associated_services_resolve_to_service_type(self):
        associated = self.service.associated_services[0]
        self.assertIsInstance(associated, DepartureService)
        self.assertTrue(associated.is_stub)
        self.assertEqual(associated.id, 'd123')

    def test_service_type_dispatch(self):
        from gapipy.resources.booking.service import Service
        service = Service(FLEX_PLAN_SERVICE_DATA, client=Client())
        self.assertIsInstance(service, FlexPlanService)


class ServiceCancellationTermTestCase(TestCase):

    def setUp(self):
        self.term = ServiceCancellationTerm(SERVICE_CANCELLATION_TERM_DATA, client=Client())

    def test_is_not_listable(self):
        self.assertFalse(ServiceCancellationTerm._is_listable)

    def test_amounts_are_decimals(self):
        self.assertEqual(self.term.total_gross_amount, Decimal('1500.00'))
        self.assertEqual(self.term.lifetime_deposit_amount, Decimal('250.00'))
        self.assertEqual(self.term.refundable_amount, Decimal('1250.00'))
        self.assertEqual(self.term.date_created, datetime.datetime(2026, 12, 1, 21, 8, 52))

    def test_departure_service_reference(self):
        self.assertIsInstance(self.term.departure_service, DepartureService)
        self.assertEqual(self.term.departure_service.id, 'd123')

    def test_terms_resolve_to_the_resource_named_by_type(self):
        terms = self.term.terms
        self.assertIsInstance(terms, ServiceCancellationTermTerms)
        self.assertEqual(terms.type, 'flex_cancellation_terms')
        self.assertIsInstance(terms.terms, FlexCancellationTerm)
        self.assertTrue(terms.terms.is_stub)
        self.assertEqual(terms.terms.id, '188140')
        self.assertEqual(terms.terms.name, 'Flexier')

    def test_terms_of_cancellation_terms_type(self):
        data = dict(SERVICE_CANCELLATION_TERM_DATA, terms={
            'type': 'cancellation_terms',
            'terms': {'id': '1242874', 'href': 'https://rest.gadventures.com/cancellation_terms/1242874'},
        })
        term = ServiceCancellationTerm(data, client=Client())
        self.assertIsInstance(term.terms.terms, CancellationTerm)
        self.assertEqual(term.terms.terms.id, '1242874')

    def test_terms_of_unknown_type_stay_a_dict(self):
        raw = {'type': 'not_a_resource', 'terms': {'id': '1'}}
        term = ServiceCancellationTerm(dict(SERVICE_CANCELLATION_TERM_DATA, terms=raw), client=Client())
        self.assertEqual(term.terms.type, 'not_a_resource')
        self.assertEqual(term.terms.terms, {'id': '1'})
        self.assertEqual(term.terms.to_dict(), raw)

    def test_windows(self):
        window = self.term.windows[0]
        self.assertIsInstance(window, ServiceCancellationTermWindow)
        self.assertIsInstance(window.effective_days, EffectiveDays)
        self.assertEqual(window.effective_days.to_start_date, 60)
        self.assertIsNone(window.effective_from_date)
        self.assertEqual(window.effective_until_date, datetime.date(2026, 9, 1))
        self.assertEqual(window.effective_until_datetime_utc, datetime.datetime(2026, 9, 2, 4, 0, 0))
        self.assertEqual(window.refund_amount, Decimal('1299.00'))
        self.assertEqual(window.travel_credit_amount, Decimal('0.00'))

    def test_to_dict_round_trips(self):
        self.assertEqual(self.term.to_dict(), SERVICE_CANCELLATION_TERM_DATA)

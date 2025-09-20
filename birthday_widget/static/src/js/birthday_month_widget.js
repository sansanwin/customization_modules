/** @odoo-module **/

import { DatePicker, DateTimePicker } from "@web/core/datepicker/datepicker";
import { formatDate, formatDateTime } from "@web/core/l10n/dates";
import { localization } from "@web/core/l10n/localization";
import { _lt, _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { sprintf } from "@web/core/utils/strings";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

import { Component } from "@odoo/owl";


export class BirthdayMonthField extends Component {
    get hasTime() {
        return this.props.type === "datetime";
    }

    get pickerComponent() {
        return this.hasTime ? DateTimePicker : DatePicker;
    }

    onDateTimeChanged(datetime) {
        if (datetime) {
            this.props.update(datetime);
        } else if (typeof datetime === "string") {
            // when the date is cleared
            this.props.update(false);
        }
    }

    get isBirthdayMonth() {
        if (!this.props.value) {
            return false; // If no date is set, return false
        }
        const currentMonth = luxon.DateTime.local().month; // Current month
        const fieldMonth = this.props.value.month;         // Month of the given date
//        console.log('currentMonth', currentMonth, fieldMonth)
        return currentMonth === fieldMonth;               // Compare months
    }

    get BDMonthString() {
        if (this.isBirthdayMonth === true) {
            return sprintf(_t("🎉 Birthday Month"));
        }
        else{
            return sprintf(_t(" "));
        }
    }
}

BirthdayMonthField.template = "birthday_widget.BirthdayMonthField";
BirthdayMonthField.props = {
    ...standardFieldProps,
};

BirthdayMonthField.displayName = _lt("Birthday Month");
BirthdayMonthField.supportedTypes = ["date", "datetime"];

registry.category("fields").add("birthday_month", BirthdayMonthField);

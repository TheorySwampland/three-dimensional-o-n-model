# 直接用一步磁柱作速度，余量可带两端的互距

**研究推导，待复核。** 取[未修正的两动点磁表式 (2)](parallel.md#结论)及[同时修正 (3)–(4)](motion.md#用有界时间差读出速度)。原来的 $Y,v$ 只用作单时刻比较。以下给一份对每个实格长都确定的替代，仍保持[真实微分方程](drift.md#结论)和[正内积](../mobility/metric.md#结论)，并把两端割线的 $W^2$ 改成乘实际互距的费用。所用报告倍率 $b$ 如前，$\ell=\log b$。

## 选取实坐标

令 $P$ 取固定 $r$ 枚图上的行，其中 $r$ 为三次磁中心秩，$P\mathcal U_T$ 在基点可逆。可用互离点词。对未修正表 $Z_u=(h(u),T_u)$，记
$$
 \begin{aligned}
          A(Z)&=P\mathcal R_T(Z)E_\ell(D(Z)),\\
       \widehat v(u)&= A(Z_u)^{-1}\, P(T_{u+\ell}-T_u),\\
       \widehat Y_T(u)&=T_u-\mathcal C_T(Z_u)\widehat v(u),\\
       \widehat Y(u)&=\big(h_0(\widehat Y_T(u)),\widehat Y_T(u)\big).
 \end{aligned}                                                       \tag{1}
$$
$\mathcal C_T,E_\ell$ 见[同一份修正](motion.md#用有界时间差读出速度)，$h_0$ 取[固定二点](drift.md#全纯场及其物理识别)。各次解析运算留固定正参数间距，$A$ 在基点为 $\ell P\mathcal U_T$，逆一致有界。先固定这些行和 $\ell$，不因后续精度变化而改变 (1)。

在任一晚期有效实段内部，$a(u)=H_\nu(u)+\sigma(u)$，有
$$
 \boxed{\begin{aligned}
     |\widehat v(u)-v(u)|+
       \|\widehat Y(u)-Y(u)\|_{\eta_1}
                                          &\le C a(u)^2,\\
       \widehat v'&=-D(\widehat Y)\widehat v+O(a(u)^2),\\
        \widehat Y'&=\mathcal U(\widehat Y)\widehat v
                                                   +O_{\eta_2}(a(u)^2).
 \end{aligned}}                                                       \tag{2}
$$
时间导数几乎处处存在。确实[单端比较 (4)](motion.md#用有界时间差读出速度)可把时间一步一改为任意固定 $\ell$，并各自用本地 $a(u)$。也可直接从该处的未积分式读出
$$
     T_u'=\mathcal R_T(Z_u)v(u)+O_{\eta_1}(a(u)^2).
$$
截断长度变化只给指数小的尾。故 (2) 首行成立。求 (1) 的导数，$A'$、$\mathcal C_T'$ 由 Cauchy 和 $\|Z_u'\|\le C a(u)$ 均为 $O(a(u))$。用
$$
 v(u+\ell)=e^{-\ell D(Z_u)}v(u)+O(a(u)^2),\qquad
            e^{-\ell D}-1=-E_\ell(D)D
$$
给第二行。在第三行用 $\mathcal R_T+\mathcal C_T D=\mathcal U_T$，$h_0$ 作链式微分。所有单端比较只用 $\|Z_u-\widehat Y(u)\|\le C a(u)$。特别在原格速度的正内积 $G$ 中，仍有
$$
          G=1+o(1),\qquad G'=O(a(u)),\qquad
           D(\widehat Y)^{\mathsf T}G-G D(\widehat Y)=O(a(u))
$$
由[实际根的比较 (5)](point.md#全纯读数)。这里 $G$ 是沿时间的正配对，未把它认作 $\widehat Y$ 的解析函数。

## 两次实际访问

按[两端坐标](uniform.md#结论)取 $\Delta x,W$。取任意固定 $N_0\ge1$，$0<\epsilon<1/10$，记
$$
              a=|\Delta x|+W^{N_0},\qquad E=a^{2-\epsilon}+aW .
$$
沿 $t,s$ 同趋于 $Q$ 的两份晚期真实样本，有同一份 $z$，$|z|\asymp|\Delta x|$，满足
$$
 \boxed{\begin{aligned}
    \|\widehat Y(t)-\widehat Y(s)-\mathcal U(\widehat Y(s))z\|_\eta
                                                      &\le C E,\\
      |\widehat v(t)-\widehat v(s)+D(\widehat Y(s))z|&\le C E .
 \end{aligned}}                                                       \tag{3}
$$
确实[两动点同时倍率 (2)](parallel.md#结论)给 $\|Z_t-Z_s\|\le C a$，且
$$
     P\big((T_{t+\ell}-T_t)-(T_{s+\ell}-T_s)\big)
                                =-A(Z_s)D(Z_s)z+O(E).
$$
将 (1) 在两端相减。逆矩阵变化为 $O(a)$，乘上 $P(T_{t+\ell}-T_t)=O(W)$，故不另有单端的平方项。再把 $D(Z_s)$ 改到 $\widehat Y(s)$，多付 $O(W)|z|$，即得第二行。用同一论证取 $\widehat Y_T$ 的差，$\mathcal C_T$ 的变化也只乘 $O(W)$，再用 (2) 中的代数恒等式及 $h_0$ 的二次余项，即得第一行。这里没有通过 $Y$ 两端各自 $O(W^2)$ 的估计做差。

因此对任意[满秩磁柱](motion.md#结论) $y$，$J=Dy\,\mathcal U$，置
$$
            q=\widehat Y(s),\qquad
            \Delta y=y(\widehat Y(t))-y(q).
$$
对任意预定 $N$，
$$
 \boxed{\quad
       \binom{\widehat Y(t)-\widehat Y(s)}
             {\widehat v(t)-\widehat v(s)}
        =\binom{\mathcal U(q)}{-D(q)}
                  J(q)^{-1}\Delta y
           +O_{\eta,\epsilon,N}\big(|\Delta y|^{2-\epsilon}
                                   +W|\Delta y|+W^N\big) .
       \quad}                                                       \tag{4}
$$
取 (3) 的 $N_0\ge N+2$。$\Delta y=J(q)z+O(E)$ 且 $|z|\asymp|\Delta x|$，故可先吸收小倍 $|\Delta x|$，再反代即可。若两端真实磁速度至少一侧大于时间尾，$W$ 可按 $\max(|\widehat v(t)|,|\widehat v(s)|)$ 加两端时间尾读取；其余情形同样可保留两端时间尾，见[双向深度](../precision/depth.md#实际速度的有效段)。

同一坐标对所有预定 $N$ 均可使用，实际窗口和起用门槛按 $N$ 选择。式 (4) 保留 $W|\Delta y|$。它并未排除两份速度相当而位置差极小的绕行。

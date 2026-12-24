# 在绝对可和选列上去掉带一访分母的报告截断

**研究推导，待复核。** 三维最近邻零场铁磁球面模型，任意固定有限 $N\ge3$，取周期磁化率端点 $\beta_*$。沿 W 及[磁链子列](../saturation/newton/match.md)，要求 $1<\rho<3/2$ 的可积二荷纪录，$R g_R\ge c_0>0$，并要求[体积四阶亏损](moderate.md#一个横色允许任意符号)满足 $d_R\log R\to0$。磁窗取[有底的大窗](low.md)，在报告盒 $D$ 和外壳均有正常数底。**不要求 $b_R/g_R$ 有正下界**。本页的精度倍率可以是任意固定有限数，不随 $R$ 增长。

## 结论

记 $n=R^3,\ b=b_R,\ g=g_R$，物理精度为 $t/(ng)$，沿同一布朗报告历史读取一个横色。沿用[原格点记号](root.md#结论)，
$$
        C_i(t)=a_i(t)/\iota_i(t)
              =\widehat{X_iY_iX_f}/\widehat{X_i Z_i X_f Z_f},
            \qquad c_i(t)=m_i^{\rm lin}(t)/r_i^0 .
$$
以 $\mu_i$ 为[一访偏置律](visitnoise.md#结论)。任意固定 $T>0$ 和 $1\le p<\infty$，
$$
           \boxed{\qquad
       \sup_{i\in D}\mathbb E_{\mu_i}\sup_{0\le t\le T}
                              |C_i(t)-c_i(t)|^p\to0 .
                         \qquad}                                    \tag{1}
$$
特别，在**原报告律**下，
$$
    \boxed{\quad
       \sup_{i\in D,\ t\le T}
          \mathbb E\frac{|a_i(t)-\iota_i(t)c_i(t)|^2}{\iota_i(t)}
                           =o(b).
                \quad}                                              \tag{2}
$$
还得到
$$
       \sup_{i\in D,\ t\le T}\mathbb E\left|
          \frac{a_i(t)^2}{I_i^0\iota_i(t)}-c_i(t)^2\right|\to0 .
                                                                    \tag{3}
$$
在[原报告的各阶矩](calibrate.md)中还可把 (2) 的 $\iota_i(t)c_i(t)$ 换成 $\alpha q\,r_i(t)m_i^{\rm lin}(t)$，其中 $q=b/g,\ r_i(t)=\widehat{X_i X_f}$。这里没有对 $t\to\infty$ 给出可积尾界。

## 低频的中等范围

证明只需在末时 $T$ 去掉[有限维截断](finite.md#结论)，然后用偏置律的鞅。用该页的小写坐标和投影，令 $O(t)=t y_D+W(t)$，$\ell_R=M\sqrt{\log R}$，$M$ 是可任取的固定常数。下面的界允许任意预定有限个矩阶，先按所需阶数取 $P$ 的块宽系数 $\epsilon$ 充分小。$\epsilon$ **无需随 $M$ 改变**，但所得常数允许依赖 $M$。使用[固定低频报告时的估计](section.md)，先给定 $P O(t)=u$，对高频变量积纯噪声，再对 $u$ 积协方差 $t I$ 的低频纯噪声，最后以 $L_t(u)$ 改到真实报告律。由于
$$
       \psi_t(u)-\frac{\|u\|^2}{2t}
             \le -\frac{\|u\|^2}{2t(1+t\|A_P\|_{\rm op})},
$$
对任意固定阶数 $r$，在 (1)、(2) 的[截面估计](section.md#固定一个低频值)中取 $\epsilon$ 足够小，分别作 Hölder 后即有
$$
       \sup_{0\le t\le T}\mathbb E\left[\mathbf1_{\{\|P O(t)\|\le\ell_R\}}
             \left(\rho_t^{-r}+\exp(r\|G_t\|_{\rm HS})\right)\right]\le C.
                                                                    \tag{4}
$$
这里 $\rho_t=\iota_i(t)/I_i^0$。为说明 $G_t$ 的一项，像[有限维限制](finite.md#横向后验在这种限制下的指数尾)一样，先用另一份大盒固定块投影 $P_x$ 使高频块 $\|(I-P_x)G_t(I-P_x)\|_{\rm HS}$ 在**原报告律**上有任意指定强度的指数矩，这一步不限制 $P O$。低频用 $\operatorname{tr}(P_x G_t P_x)$，对每个固定块基向量用[平方实源](section.md#低频导数中的体积因子)的 Jensen 估计。$P_x$ 先于 $P$ 选定，故低频块基数固定，余下的指数系数 $C k\sigma$ 可藉选 $\epsilon$ 任意小。式 (4) 关于时间零点一致，因为上述负二次系数保留了固定倍的 $1/t$。

## 只在末时截断的最大特征值

取[一访矩阵](perron.md)的 $\lambda_t$。由 (4) 和时间 Jensen，对每个预定的 $r$，
$$
       \mathbb E\left[\mathbf1_{\{\sup_{s\le T}\|P O(s)\|\le\ell_R\}}
                       \exp\left(r\int_0^T\|G_s\|_{\rm HS}\,ds\right)
                                      \right]\le C .
$$
因此由[最大特征值对数的变差](perron.md#整程的某个正幂)及指数局部鞅的 Cauchy 估计，
$$
         \mathbb E\left[\mathbf1_{\{\sup_{s\le T}\|P O(s)\|\le\ell_R\}}
                                           \lambda_T^r\right]\le C .
$$
此时不需要在真实律下给 $L_T$ 的高阶矩。给定末时报告后，投影的布朗桥独立于信号。由[收回到一个时刻](finite.md#从整程限制收回到一个时刻)，在上述估计中可将事件换成 $\{\|P O(T)\|\le\ell_R\}$，只须把原 $M$ 换成 $M+1$ 后取充分大的 $R$。

由[散度高矩 (4)](finite.md#带权散度的高矩)，对 $J=K_T f|_D$ 乘上 $\|P O(T)\|\le\ell_R$ 内为一、$\ell_R+1$ 外为零的光滑截断。其固定阶数的右端由刚得的 $\lambda_T$ 矩、(4) 和 $J$ 的[导数比较](perron.md#在最优方向及其附近)一致控制。故对于 $U_T=a_i(T)/I_i^0$，
$$
                 \mathbb E[\mathbf1_{\{\|P O(T)\|\le\ell_R\}}
                                      |U_T|^r]\le C .
$$
换到 $\mu_i$ 的 $C_i(T)$，$r>1$ 时相应积分为
$\mathbb E[\mathbf1_{\{\|P O(T)\|\le\ell_R\}}|U_T|^r\rho_T^{1-r}]$，
由 (4) 和 Hölder 有一致上界。

## 超出中等范围的尾

先固定所求 $p$，在上节取 $r>p$。按[真实端点噪声 (2)](low.md#一个精确表示)用单位投影，
$$
                 \mathbb E_{\mu_i}|C_i(T)|^{2p}\le C_{p,T} n^p .
$$
另一方面在 $\mu_i$ 下
$$
          \Pr\{\|P O(T)\|>\ell_R\}\le C e^{-c\ell_R^2}.
$$
确实，$P$ 秩固定，对每一单位方向 $h$，[带根系数 (3)](../saturation/newton/moment.md#含一条普通桥的高阶系数)给
$|\mathbb E_{\mu_i}(h\cdot y_D)^j|\le C^{j+1}\sqrt{j!}$，偶次即可得到一致高斯尾。这一估计对[大窗](../elliptic/forecast/start.md#允许磁窗在盒内有正的底)仍成立，常数只依赖固定几何。噪声也有高斯尾。现在取 $M$ 充分大，用 Cauchy 可把 $C_i(T)$ 的 $p$ 次矩在此尾上的积分送到零。$c_i(T)$ 有一致的全部固定矩。[小正幂的收敛](uniform.md#结论)与[整盒一访总变差](visitnoise.md#结论)已给 $\mu_i$ 概率下的误差趋零，故由截断与插值，末时误差在 $p$ 阶趋零。

最后 $C_i(t)$ 是 $\mu_i$ 下的鞅。$c_i(t)$ 的漂移按[低频线性项](low.md#有限个方向的整程极限)的同一计算，是一枚二范数有界的确定向量作用于 $\mu_i$ 后验信号均值与高斯线性预测的差。由一访下的[独立报告比较](score.md#余下的线性项)，其绝对值的时间积分在全部固定阶趋零。对去漂移的差作鞅极大估计即得 (1)。乘回 $I_i^0\asymp b$ 便是 (2)。对 (3)，先对 $\rho_t |C_i(t)^2-c_i(t)^2|$ 用 (1)，余下 $|\rho_t-1| c_i(t)^2$ 用一访总变差及两律下线性读数的一致高矩。以上比较对 $i$ 都一致。

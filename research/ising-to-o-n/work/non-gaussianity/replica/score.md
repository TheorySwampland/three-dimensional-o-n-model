# 带一访分母的横向预测在典型报告上趋于线性

**研究推导，待复核。** 沿用[端点鞅](terminal.md)的三维周期磁化率端点 $\beta_*$、W、磁链子列、$R g_R\ge c>0$ 和可积二荷纪录，固定有限 $N\ge3$。允许 $q=b_R/g_R\to0$。以下取任何固定 $T>0$。与[低剂量带分母估计](../saturation/newton/match.md)相比，本页不限制固定 $T$ 的大小，结论在典型报告上使用。

## 结论

用[移动根的原单位](root.md#结论)和报告精度 $t/(ng)$，$n=R^3,\ g=g_R,\ b=b_R$。$I_i^0=\mathbb E X_i Z_i X_f Z_f$，$r_i^0=\mathbb E X_i X_f$。帽号表示读完 $Y_D$ 的报告。令
$$
         C_i(t)=\frac{\widehat{X_iY_i X_f}}
                            {\widehat{X_i Z_i X_f Z_f}},\qquad
         c_i(t)=\frac{m_i^{\rm lin}(t)}{r_i^0},
$$
$m_i^{\rm lin}$ 是普通报告下对 $Y_i$ 的最佳线性预测。以 $\mu_i$ 表按 $X_i Z_i X_f Z_f/I_i^0$ 偏置后的 $Y$ 律及其报告。则存在一批整程事件 $E_i$，其 $\mu_i$ 概率一致于 $i\in D$ 趋于一，且
$$
      \boxed{\qquad
           \sup_{i\in D}\mathbb E_{\mu_i}
                 \left[\mathbf1_{E_i}\int_0^T
                         |C_i(t)-c_i(t)|^2\,dt\right]\to0 .
               \qquad}                                              \tag{1}
$$
等价地，在原报告律下把期望中的权换为 $\mathbf1_{E_i}\widehat{X_i Z_i X_f Z_f}(T)/I_i^0$。若只用时刻 $t$ 已知的事件，可把上式中的 $\mathbf1_{E_i}$ 放到积分内，改用逐时事件 $E_i(t)$，且其失效概率的全程上确界趋零。这样在原报告律下只须乘当时的一访权。两份报告律在 $T$ 时刻的[总变差趋零](visitnoise.md#结论)，整个布朗报告历史也如此。

与 $C_i$ 的单位对应，若用逐时事件，$\widehat{X_iY_i X_f}^{\,2}/\widehat{X_i Z_i X_f Z_f}$ 在这些事件上的时间积分期望为 $O_T(b)$。本页没有把事件删去，也没有控制增长的 $T$，故尚不能代替[整段费用](../saturation/newton/window.md#结论)的上界。

## 端点密度的总变差

本节转回[端点鞅](terminal.md#结论)的小写单位。$P(t)$ 是文中的端点向量，$P^0=P(0)$。对真空报告的匹配高斯律记为 $Q_t$，其标准噪声坐标的协方差为 $\Sigma_t=I+t\,\mathbb E y_Dy_D^{\mathsf T}$。下证
$$
          \frac1{\sqrt n}\sum_{j\in D}
                 \mathbb E_{\mu_i}|P_j(T)-P_j^0|=o(1).              \tag{2}
$$
先说明一项积分性。取 $h_j=1/\sqrt n$ 于 $D$，外面取零。$P\cdot h$ 在 $\mu_i$ 下有一致可积性。实际上 $A(f)P\cdot h\le A(f+h)$，$A$ 见[锥微分 (2)](terminal.md#无噪声参数的有限图不等式)。以 $f+h$ 代替 $f$ 的一访报告在任意固定剂量仍有[一访报告 (1)、(2)](visitnoise.md#结论)的结论。下面给出取消磁窗空带所需的细节。

* 初始归一质量仍在同一单位内，上界用[一访三点矩阵](../saturation/newton/moment.md#一只盒上的范数)在大盒上的二范数，先用一枚外窗作正方向。下界只保留 $f$。同一二范数在根层的系数估计中允许两根端窗不再与根分离。
* 反射后的两个根互距仍至少 $c_l R$，每根普通腿按格体积独立求和。用[分离多点 (1)](../twoplane/envelope.md#分离多点)后先对根的近点费用和普通腿的近点费用作 Cauchy。根的平方费用至多是两个最近距离各取 $-2\rho$ 次幂的乘积，两个距离同时小时必由不同的普通点实现，故可积。普通腿的平方费用每点向最近位置付 $\rho$ 次幂，逐枝积分后剩下的圈也由 $2\rho<3$ 可积。
* 固定阶比较时各个平滑窗的端腿先作为自由位置，按[保留根的去对角](../saturation/newton/match.md#固定阶系数的二阶收敛)对全部自由标签取张量二范数，之后再同窗收缩。这一步允许窗触到根和有界的分片连续系数。

因此 $A(f+h)/A(f)$ 在 $\mu_i$ 下是两份质量比有界且报告总变差趋零的正密度之比，所称积分性成立。

在位置 $j\in D$ 及标准化报告 $o$ 上取正测度
$$
                \nu_t(j,do)=\frac{P_j(t)}{\sqrt n}
                                      \Pr_{\mu_i}\{O_t\in do\},
             \qquad \nu_t^0(j,do)=\frac{P_j^0}{\sqrt n}Q_t(do),
$$
其中 $O_t=\sqrt t\,y_D+\xi$。对任何固定的 $T'>T$，$\nu_{T'}$ 关于计数测度除以 $n$ 乘 $Q_{T'}$ 一致绝对连续。确实 $\mu_i$ 的报告与 $Q_{T'}$ 总变差趋零。在[端点空间幂 (1)](terminal.md#结论)有界处，对位置用 Hölder，余下部分用 $P\cdot h$ 一致可积。比较测度 $\nu_{T'}^0$ 也有同一性质。

若 $J_j$ 是任意固定次数的报告多项式，各自的 $Q_{T'}$ 二阶范数至多一，则
$$
              \int J_j(o)\,(d\nu_{T'}-d\nu_{T'}^0)=o(1).
$$
确实由[带根系数的同一证明](../saturation/newton/match.md#固定阶系数的二阶收敛)，对任意固定 $k$，
$$
 \sum_j\left\|
   \frac{2\mathbb E[x_iw_i x_f w_j\, y_D^{\otimes k}]}
                         {\mathbb E[x_iw_i x_f w_f]}
             - P_j^0\, \mathbb E[(y_D^{\rm G})^{\otimes k}]
                  \right\|_{\rm HS}^{\,2}=o(1).
$$
$y^{\rm G}$ 为同协方差的高斯信号。这是让一根 $w$ 端腿保持为自由位置，故 $j$ 的二阶和也在该证明的去对角范围内。分离时两根根腿必须分别接到 $x_f$ 和 $w_j$。对 $j$ 作 Cauchy 抵消 $1/\sqrt n$，按[白化](noise.md#从定阶张量到总变差)比较即可。

把 $T$ 的任意位置依赖的有界测试降精度提到 $T'$，对每个 $j$ 按匹配高斯截断 Hermite。截断误差的大值事件在上述位置与高斯乘积下几何缩小，故在 $\nu_{T'}$ 下也一致趋零。截断多项式的平方仍由刚才的定阶比较控制，先送 $R$ 后其积分至多是比较测度总质量，因为原测试模至多一。与[无根总变差](noise.md#从定阶张量到总变差)相同，得到 $\nu_T-\nu_T^0$ 的全变差范数趋零。$P$ 是密度比鞅，故降精度后确为 $\nu_T$。最后将 $Q_T$ 改回 $\mu_i$ 的报告律即得 (2)。

## 从端点一阶误差到散度

对 (2) 用非负次鞅极大值不等式，得到 $\sup_{t\le T}\|P(t)-P^0\|_1/\sqrt n\to0$ 依概率成立。取 $2<p<3/\rho$ 与[空间幂 (1)](terminal.md#结论)插值，有
$$
          \sup_{t\le T}\|P(t)-P^0\|_2\longrightarrow0
                            \qquad\text{在 }\mu_i\text{ 概率下}.     \tag{3}
$$
记 $F=P-P^0$，$\partial_l$ 仍是对 $y_l$ 的实源微分。鞅在 $\|F\|\ge\epsilon$ 时停下，停止前的 $\sum_{jl}|\partial_l F_j|^2$ 的时间积分均值至多 $\epsilon^2$，因 $F(0)=0$ 且路径连续。故未停时的该积分也依概率趋零，由 (3) 即得。对固定 $M$，在 $\|F\|\le M$ 上有
$$
           \sum_{jl}|\partial_l F_j|^2
                               \le C_M\|G\|_{\rm op}
$$
由[锥微分与 (4)](terminal.md#同号抽取的差)。整程右侧有统一二阶矩，见[一访下的差](terminal.md#一访偏置下的差趋零)。因此选光滑函数 $\chi$ 在 $[0,1]$ 上为一，在 $[4,\infty)$ 上为零，将 $\widetilde F=\chi(\|F\|^2)F$ 代入得到
$$
      \mathbb E_{\mu_i}\int_0^T
          \left(\|\widetilde F\|^2+\sum_{jl}|\partial_l\widetilde F_j|^2\right)
                                                   dt=o(1).          \tag{4}
$$

在标准化报告 $O_t$ 的 $\mu_i$ 密度 $\pi$ 下记 $\mathcal D v=-\pi^{-1}\operatorname{div}(\pi v)$。直接在 $Y,Z$ 轴共同转动，给 $Y$ 导数 $Z$、$Z$ 导数 $-Y$。对任意光滑紧支测试 $\phi$，转动 $X_i Z_i X_f\,\phi(O_t)$ 并积分得
$$
        \mathbb E_{\mu_i}[C_i(t)\phi(O_t)]
                =\frac{\sqrt t}{2}\mathbb E_{\mu_i}
                                            [P(t)\cdot\nabla\phi(O_t)].
$$
这里 $P$ 带因子二且端点 $w_j=Z_j/\sqrt{ng}$。于是 $C_i(t)=\sqrt t\,\mathcal D P/2$。由高斯平移密度
$-\nabla^2\log\pi=I-t\operatorname{Cov}_{\mu_i}(y_D\mid O_t)\preceq I$。两次分部积分给
$$
      \mathbb E_{\mu_i}|\mathcal D v|^2
        =\mathbb E_{\mu_i}\left[
             \operatorname{tr}((\nabla v)^2)-v^{\mathsf T}
                                  (\nabla^2\log\pi)v\right]
        \le\mathbb E_{\mu_i}\big[\|\nabla v\|_{\rm HS}^2+\|v\|^2\big].
$$
对 $\widetilde F$ 可先加光滑大球截断再取极限。其对 $O_t$ 的梯度为 $\sqrt t\,\partial \widetilde F$，故由 (4)，
$\sqrt t\,\mathcal D\widetilde F/2$ 在时间与 $\mu_i$ 联合二阶范数趋零。在 $E_i(t)=\{\|F(t)\|<1\}$ 处它恰是 $C_i(t)-\sqrt t\,\mathcal D P^0/2$。取 $E_i=\{\sup_{t\le T}\|F(t)\|<1\}$，由 (3) 概率趋一。

## 余下的线性项

常向量 $P^0$ 的散度为
$$
       \mathcal D P^0=P^0\cdot
             \left(O_t-\sqrt t\,\mathbb E_{\mu_i}[y_D\mid O_t]\right).
$$
括号可以在该内积中换成 $\Sigma_t^{-1} O_t$，二阶范数误差趋零。事实上[后验张量的独立报告证明](noise.md#多取一份独立报告)可直接用于先验 $\mu_i$ 和一阶张量，因[一访偏置的对数似然及总变差](visitnoise.md#结论)对任意固定精度均成立，且 $\|P^0\|$ 一致有界。所得矩界在 $t\le T$ 上一致，故可对时间积分。

回到原单位，令 $K$ 为 $Y_D$ 的协方差。由[保留根的三点逼近](../saturation/newton/initial.md#校准矩阵)中固定根的一阶系数，或直接取[带号 (2)](../saturation/newton/match.md#固定阶系数的二阶收敛)中 $k=1$，
$$
                P^0/2=\frac{K_{i,\cdot}}{\sqrt{ng}\,r_i^0}
                                      +o_{\ell^2}(1).
$$
确实分子的三点系数为 $\alpha q r_i^0 K_{i,\cdot}+o_{\ell^2}(b\sqrt{ng})$，分母为 $I_i^0\sqrt{ng}$，且 $I_i^0=\alpha q(r_i^0)^2+o(b)$。$O_t$ 对有界二范数方向的固定阶矩一致有界，仍由偏置的固定阶比较。故 $\sqrt t\,\mathcal D P^0/2$ 与 $m_i^{\rm lin}/r_i^0$ 的误差在联合二阶范数趋零，得到 (1)。

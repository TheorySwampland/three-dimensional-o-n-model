# 整个角窗的相对密度和越过临界的局部变温

研究推导，待复核。在[高斯卷积面权](convolution.md)的角表示中，给出普通 XY 角记录与外单极角记录的整窗耦合。它还允许把[实源比值](positive.md#只从实际磁通提取角响应的比值)和[温度改变](temperature.md)推广到局部升温与降温并存的任意轮廓，条件是边强始终非负。这里只允许在可控大小的窗内超过 $\beta_\chi$，不对整空间的有序相作同一断言。

## 把一个角窗全部钉住

先在有限偶环面上。取 $0\le J_e\le\beta_\chi$，$\mu_0$ 为 $J$ 的零场 XY，$\mu_h$ 为同一图的齐向正场，$\mu_K$ 为 $\mu_0$ 乘 $K(D\theta)$ 后归一的角律，$h=16e^{-1/(24c)}\le1$。$M=M_L(h)$ 是完整 $\beta_\chi$ 环面的齐向单点磁化，$L$ 是环面边长。取任意点集 $S$，$\partial_E S$ 为跨边集合。记 $\mu|_S$ 为整份角边缘，置
$$
              \delta_S=h|S|+\beta_\chi M|\partial_E S|.
$$
则对 $\nu=\mu_K,\mu_h$ 都有
$$
      \boxed{\qquad
        \frac{d(\nu|_S)}{d(\mu_0|_S)}(\sigma)\le e^{\delta_S}
             \qquad(\text{任意 }\sigma).
      \qquad}                                                       \tag{1}
$$
特别是总变差距离至多 $e^{\delta_S}-1$。$\mu_K$ 的角色矩即带外单极的配分比。这给出的整窗角律与磁通方括号各有用途，不把它们合成普通正的联合欧氏概率。

**最大值在齐向角。** $K(D\theta)$ 和 $e^{h\sum\cos\theta_x}$ 都有非负 Fourier 系数。给定 $\theta_S=\sigma$ 时，任意角色的条件均值模至多为 $\theta_S=0$ 的相应角色均值，由[任意角比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)。故两个密度比的最大值都在全零角。此处各点钉住，$S$ 内相互作用在条件均值中消掉。再用[全阶角角色夹逼 (7)](convolution.md#角角色的夹逼)，$\mu_K|_S$ 的零角密度至多为 $\mu_h|_S$ 的零角密度。可先用多维 Fejér 核替代点密度，再按连续性取极限。

**齐向磁化的代价。** 删除 $S$ 后记剩余诱导图配分为 $Z_C$；外邻点 $y$ 留下强度 $b_y=\sum_{x\in S}J_{xy}$ 的正场。齐向零角密度比等于
$$
          e^{h|S|}\frac{Z_C(h+b)}{Z_C(b)}
                                   \frac{Z_{J,0}}{Z_{J,h}} .
$$
按增边单调性，$Z_{J,h}/Z_{J,0}\ge Z_C(h)/Z_C(0)$。以 $m_C$ 表该诱导图的磁化列，则
$$
    \log\frac{Z_C(h+b)Z_C(0)}{Z_C(b) Z_C(h)}
       =\int_0^1 b\cdot(m_C(h+tb)-m_C(tb))\,dt
       \le b\cdot m_C(h)\le\beta_\chi |\partial_E S| M .
$$
这里使用[非负场磁化的次可加性](../../../ising-to-o-n/work/lee/response.md#正场与分离源)。两步合并即得 (1)。没有对小场到零作不一致的有限体积积分。

## 允许任意强的正 Fourier 扰动

若 $F(\theta_S)$ 为非负、具有非负且反号对称 Fourier 系数的连续函数，$\mu_0F>0$，则
$$
             1\le \mu_K F/\mu_0 F\le \mu_h F/\mu_0 F\le e^{\delta_S}.
                                                                    \tag{2}
$$
前两步由角色比较，最后一步由 (1)。因此在三份角律都乘 $F$ 并归一后，(1) 在 $S$ 上仍成立。扩大到包含 $S$ 的任一观察窗时，用扩大后的 $\delta$。例如 $F=\exp(\sum_{e\in E} b_e\cos(D\theta)_e)$，$b_e\ge0$ 可以任意大，并不出现在 (2) 的费用里。也可取任意强度的齐向场或先按此法钉住部分角。正 Fourier 的要求不能在此随意去掉。

特别地，改变边强从 $J$ 到 $J'$，若两表在有限集 $E$ 外相同且至多 $\beta_\chi$，$E$ 内的原值和新值都只要求非负，则以 $E$ 内全删的图为共同基准，(2) 给
$$
        \left|\log\frac{Z^W_{J'}}{Z^W_J}
                      -\log\frac{Z^{\rm XY}_{J'}}{Z^{\rm XY}_J}\right|
                         \le\delta_S,                               \tag{3}
$$
$S$ 包含 $E$ 的端点。此界不依赖最大增温或降温幅度。在所有边强都小于等于 $\beta_\chi$ 时，[直接积分的估计 (4)](temperature.md#整片改变不必展开热级数)对极小改动更精细。

## 任意实磁通源

仍取 $E$ 外的边强至多 $\beta_\chi$，$E$ 内任意非负，将所得图记为 $J'$，在 $E$ 内全删后记为 $J$。$S$ 包括 $E$ 的端点及 $q$ 的支撑，不需要限制点数或荷大小。令 $F=\exp(\sum_{e\in E}J'_e\cos(D\theta)_e)$，$P=\mu_0 F$。$\partial B=0$ 时，在删边图上用[正倾斜](window.md#共闭倾斜下的复权) $L_k(B)$、商边缘 $\pi_J$ 及条件角律 $\mu_{k,J}$。对 $l\in\mathbb Z^E$ 置
$$
\begin{aligned}
   w_l &= \prod_{e\in E} I_{l_e}(J'_e),\qquad p_l=q-\partial l,\\
   a_l(k)&=w_l\mu_{k,J}(e^{ip_l\cdot\theta})/P,\qquad
   b_l=w_l\mu_0(e^{ip_l\cdot\theta})/P,\qquad
   d_l=w_l\mu_h(e^{ip_l\cdot\theta})/P .
\end{aligned}
$$
$b_l$ 是 $J'$ 下普通 XY、外荷 $q$、指定 $n|_E=l$ 的真空归一权。由[条件角矩的比较](convolution.md#角角色的夹逼)，
$$
          |a_l(k)|\le d_l,\qquad E_{\pi_J}a_l\ge b_l\ge0.
$$
另一方面 $\sum_l(d_l-b_l)=(\mu_h-\mu_0)(F e^{iq\cdot\theta})/P$。由 (1)，$\mu_h$ 相对 $\mu_0$ 在 $S$ 上密度超过一的部分至多 $e^{\delta_S}-1$，按 $F$ 加权后其亏损部分也至多同样多，因为 $\mu_h F\ge P$。故
$$
        \sum_l(d_l-b_l)\le 2(e^{\delta_S}-1),
                 \qquad \sum_l(d_l+b_l)\le e^{\delta_S}+1 .
$$
于是对 $\delta_S\le1$，
$$
\begin{aligned}
   \sum_l\left|
      \frac{E_{\pi_J} L_k(B) a_l(k)}{E_{\pi_J}L_k(B)}
                  -b_l\right|
     &\le e^{c\|B\|^2}\sum_l\sqrt{d_l^2-b_l^2}\\
     &\le C e^{c\|B\|^2}\sqrt{\delta_S} .
\end{aligned}                                                       \tag{4}
$$
第一步是 $L^2(\pi_J)$，第二步是对 $l$ 的 Cauchy–Schwarz。它避免了按 $J'_e$ 或 $q$ 增长的任何系数。

由角积分，(4) 左边的第一项等于
$$
 \frac{[q;\mathbf1_{I|_E=l}e^{i\langle B,Y\rangle}]_{W,J'}}
       {\chi^Y_J(B)}
       \frac{\mu_K F}{P},\qquad
       \chi^Y_J(B)=[0;e^{i\langle B,Y\rangle}]_{W,J}.
$$
故 (2)、(4) 可将 $J'$ 上任意 $|f(I|_E)|\le1$ 的倾斜读数，除以**删边图**的余项特征函数后，换成 $J'$ 上的普通 XY 读数。令 $q=0,f=1$，得 $\chi^Y_{J'}(B)/\chi^Y_J(B)$ 距一也至多为 $C e^{c\|B\|^2}\sqrt{\delta_S}$，可改用 $J'$ 自身或另一份有限改动前的分母。

一般 $B$ 按[局部化分解](window.md#一般倾斜和分母)取 $T=\lceil e^{b_0/(4c)}\rceil$。先扩大 $E$ 纳入全部将读取的边和截断梯度边，$S$ 相应扩大。$B$ 的梯度部分按约束换到 $f$，$B$ 的共闭部分用 (4)。若超过 $\beta_\chi$ 的边允许异常大，截断误差仍只需 $Y$ 的[高斯界 (5)](convolution.md#精确分解)，令其中第一源为零即可，此界与 $J'$ 无关。舍入错误也只用这条界。以 $S$ 初始大小代替[窗条件 (2)](window.md#结论)中的 $|E|$，扩大后仍有 $\delta_S\le e^{(-b_0/4+o(1))/c}$，得到相同类型的指数误差。这里先固定格距送环面，$M$ 的体极限以 $\beta_\chi$ 处的[小场幂界](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/circle.md#结论)控制。

## 两个推论

* 若 $c\log(1/a)\to0$，则对任意固定物理盒内的完整角记录，(1)–(2) 给卷积角律和普通自旋律在同一局部变温后的总变差趋零。取样可在每个盒上以趋一的概率让全部角读数相同。普通磁场的任意给定同列局部分布极限因此也是该单极角场的极限，无须对所传递的有界测试另作矩展开。
* 若 $g^4/a\to0$，则[变温背景源公式 (6)](temperature.md#局部升温时可以保留原来的分母)适用于支在固定物理盒内、有正有负的任意改动，只要求改后边强非负。可以直接保留有限个 (1) 型[热插入](temperature.md#热插入在规范格上的定义)，也可同列读取任意多项式数量的边上的有界磁通测试。此处没有从有界测试的总变差控制自动推出无界项的一致可积性。若需要固定阶的流矩且边强一致有界，用复源界先截尾即可。

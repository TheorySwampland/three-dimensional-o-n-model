# 真荷能量控制一次高斯层上的相位

研究推导，待复核。三维最近邻铁磁单位球面，固定 $N\ge2$，$\beta>0$。取有限正方截面 $B$，面积 $A$，侧壁可自由或周期。用[定荷能量](../../../ising-to-o-n/work/continuity/density-energy.md#结论)的零场转移
$$
    (T\Psi)(y)=M(y)\int e^{\beta y\cdot x} M(x)\Psi(x)\,d\sigma(x).
$$
$M$ 是层内作用的一半的指数，$\sigma$ 是单层的乘积概率，$y\cdot x=\sum_{i\in B}y_i\cdot x_i$。令 $J$ 在固定平面上作直角旋转，在其余轴上为零，各点用同一方向。记 $\Psi$ 为任一单位向量，满足
$$
       \Psi(e^{rJ}x)=e^{\mathrm i q r}\Psi(x),\qquad
                         T\Psi=\lambda\Psi,\qquad q\in\mathbb Z .
$$
写 $\lambda_0=\|T\|$，$E=\log(\lambda_0/\lambda)$。取荷 $q$ 的首值就是 $E=E_B(q)$，其余谱下也能用下面的估计。

## 正积分

对 $C\in(\mathbb R^N)^B$ 作整函数
$$
      F(C)=\int e^{C\cdot x} M(x)\Psi(x)\,d\sigma(x),\qquad
      a_i(C)=\operatorname{Im}\frac{\nabla_i F(C)}{F(C)} .
$$
这里 $\nabla_i$ 只对 $C_i$ 微分，$F=0$ 处置 $a_i=0$。以 $G$ 表 $NA$ 个独立标准高斯，在 $0\le s\le\beta$ 置
$$
 \begin{aligned}
       C&=\beta y+\sqrt s\,G,\\
       U_s&=e^{-As/2}\int M(y)|\Psi(y)|\,\mathbb E_G |F(C)|\,d\sigma(y).
 \end{aligned}
$$
按此非负积分归一得到 $(y,C)$ 的律 $\nu_s$。有
$$
   \boxed{\begin{gathered}
       \lambda=U_0\le U_s\le U_\beta\le\lambda_0,
       \qquad
       \int_0^\beta \nu_s\sum_i|a_i(C)|^2\,ds\le2E ,\\
       \sum_i (JC_i)\cdot a_i(C)=q\qquad \nu_s\text{ 几乎处处}.
   \end{gathered}}                                                   \tag{1}
$$
对 $0<s<\beta$ 还有
$$
   \boxed{\quad
      \nu_s\sum_i|C_i-\beta y_i|^2
                  =sNA+s^2\big(A+2(\log U_s)'\big).
       \quad}                                                       \tag{2}
$$
这些式子不要求非零磁化或荷有限阶，对随 $A$ 增长的本征能量仍取对数预算。

**证明。** $F$ 非恒零，由 $\lambda\Psi(y)=M(y)F(\beta y)$ 且 $\lambda>0$。等式还给出 $U_0=\lambda$。在 $s=\beta$ 时，将高斯的均值移至零并记其律为 $\gamma_\beta$。则
$$
       U_\beta=e^{-A\beta}
              \int |F(C)|F_{|\Psi|}(C)\,d\gamma_\beta(C)
              \le\langle|\Psi|,T|\Psi|\rangle\le\lambda_0 ,
$$
其中 $F_{|\Psi|}$ 表示定义 $F$ 时把 $\Psi$ 换成 $|\Psi|$，用了 $|F|\le F_{|\Psi|}$。

令 $\Delta=\sum_i\Delta_i$ 为欧氏拉普拉斯算子。每点长度为一给 $\Delta_i F=F$。对 $R_\epsilon=(|F|^2+\epsilon^2)^{1/2}$ 有
$$
  \Delta R_\epsilon
    = A |F|^2/R_\epsilon
       +\sum_i \frac{|\operatorname{Im}(\bar F\nabla_i F)|^2
                                  +\epsilon^2 |\nabla_i F|^2}{R_\epsilon^3}.
$$
故分布意义下 $\Delta|F|\ge A |F|+|F|\sum_i |a_i|^2$，用非负测试及 Fatou。高斯卷积时可先截断测试再送截断无穷，因为 $F$ 及一切固定阶导数都有至多指数增长。于是 $s>0$ 上 $2(\log U_s)'\ge \nu_s\sum_i|a_i|^2$。在零处用连续性即可积分至 $s=0$。保留不等式允许零集上还有额外费用。直接对高斯密度及 $e^{-As/2}$ 求导即为 (2)。由整体转动，$F(e^{rJ}C)=e^{\mathrm i q r}F(C)$，在非零处对相位求导即得 (1) 末式。

## 一个实测量上的缺口

记 $d=E/A$，$\mathbf E$ 先在 $s\in(0,\beta)$ 均匀再按 $\nu_s$ 取期望。令 $b_i=b_i(s,C,y)$ 为任意实向量表，平方可积，则
$$
   \frac{|q|}{A}
       \le \left|\frac1A\mathbf E\sum_i(JC_i-b_i)\cdot a_i\right|
             +\left(\frac{2d}{\beta}\,
                        \frac{\mathbf E\sum_i|b_i|^2}{A}\right)^{1/2}. \tag{3}
$$
特别 (2) 给 $\mathbf E\sum_i|C_i|^2/A\le C(1+d)$，用 $b_i=JC_i$ 就得到二次型下界。对任意整数 $q_A$ 取该荷的首值，若 $q_A/A\to x$，则 $d\to e(x)$。在 $\beta$ 是[无磁化发散点](../../input/README.md#哪些温度必须分清)时，要求 $e(x)\gtrsim |x|^{3/2}$，一项充分条件是能够在这些 $\nu_s$ 上使 (3) 首项至多 $C d^{2/3}$，并有 $\mathbf E\sum_i|b_i|^2/A\le C d^{1/3}$，允许先对固定小的非零 $x$ 送横宽至无穷。此条件还未证明。即使只要求某个正幂的改进，亦须改善二次型下界。该上界若成立，将给出[临界相关体积有界](../../../ising-to-o-n/work/continuity/density-energy.md#结论)，仍需真实变温的控制才可识别磁化起点。

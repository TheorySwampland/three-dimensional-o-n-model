# 从打乱表看到的追加费用

**研究推导，待复核。** 在[指定次数的实际表](table.md#端点密度)的三维临界周期态、W 及可积二荷纪录上，追加的相对权即使趋于零，其条件均值仍有相对逼近。以下 $m$ 条旧桥保留各组打乱的起终点，至少留一根未用色轴。$D=\eta^4$，$\gamma_l$ 是主窗根参数，$\sum_l\gamma_l=1,\ \sum_l\gamma_l^2=D$。

## 两种追加

用[指定桥的余表](../largefield/remainder.md#图与记号)，给定所有旧桥后记 $a$ 为余表，$p_j^a$ 为在其上另开 $j$ 条共表桥的总质量，
$P_a(x)=\sum_{j\ge0} x^j p_j^a/j!$。$p_j,P_0$ 表示原图的量。取 $I$ 为[端点表](table.md#端点密度)，旧桥按 $\mathcal P_m$ 取概率。置
$$
      C(m,y)=\prod_l
       \frac{1+(m+y)\gamma_l}
            {(1+m\gamma_l)(1+y\gamma_l)} .
$$
有 $c>0$，当 $m+j+x\le\eta^{-2-c}$，$x\ge0$，$m,j$ 非负整数时，下列两式按旧表概率的一次均值一致趋于一。
$$
    \boxed{\qquad
       \frac{\mathbb E[p_j^a\mid I]}{p_j\, C(m,j)}\longrightarrow1,
           \qquad
       \frac{\mathbb E[P_a(x)\mid I]}{P_0(x)\, C(m,x)}
                                \longrightarrow1 .
             \qquad}                                                \tag{1}
$$
实场或确定次数均可。特别取 $j=x=m$，$m\sqrt D\to\infty$，则 $C(m,m)\to0$。若同时 $m\max_l\gamma_l\to0$，
$$
                  -\log C(m,m)=(1+o(1))m^2 D .
$$
前者用
$C(m,m)^{-1}\ge 1+m^2D/(1+2m\sqrt D)$，
后者逐根取对数。这两种行为分别允许有可见根及最近根不可见。

## 证明

由[余表的指定追加公式 (4)](../harmonic/erase.md#从实场改回指定条数)，将旧表律按 $\mathbb E[p_j^a\mid I]$ 换权归一，正是 $L_{\mathbf m;j}\,d\sigma$，归一常数为 $p_{m+j}/p_m$。它与原表律总变差趋零，由[平方密度](table.md#端点密度)两次应用。故条件均值除以其均值在一次均值下趋一。再按[径向因子 (3)](integer.md#单层的径向因子)，
$$
         \frac{p_{m+j}}{p_m p_j}
             =(1+o(1))\frac{l(2m+2j)}{l(2m)l(2j)}
             =(1+o(1)) C(m,j).
$$
同理按 $\mathbb E[P_a(x)\mid I]$ 换权即得[加场后的端点边缘](carry.md#结论)，在一根未用轴上取 $|h|=\sqrt{2x}$。该边缘与原表律总变差也趋零，而均值是 $Z_{\mathbf m}(h)/p_m$。用该文首式及 $P_0(x)=e^x l(2x)$ 即得 (1)。只须先缩小次数幂来容纳固定倍数。

还有一个同样的条件比较。在[联合概率](table.md#还能同时读一份有噪声的整表)中取 $j=0$，留轴 $b$ 并对其余未用轴作该处的小精度报告 $O$。在 (1) 两个分子中，分别用真实读数 $(M^b)^{2j}/(2j-1)!!$ 和 $e^{\sqrt{2x}M^b}$ 代替余表权，且条件改成 $(I,O)$，结论不变。前者由[报告的平方密度 (3)](table.md#还能同时读一份有噪声的整表)，后者由[加场的平方密度 (1)](carry.md#结论)投去场轴，仍只用归一换权后总变差趋零。这里没有把给定整条旧桥的配分比值也断言为集中。

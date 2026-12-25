# 全振幅选窗、条件零点与符号簇

**研究推导，待复核。一般有限分量的临界非高斯性仍未闭合。** 在可积二荷纪录和物理四点 Wick 的反设下，本组证明了一个新的必要条件。即使事先看过每个格点的振幅，仍不能在一个固定体窗内选出既保留正方差、又让条件四阶亏损趋零的非负子窗。更强地说，条件 Lee–Yang 乘积中的小权重不能合起来留下一份额外的高斯方差。证明用到原仓关于磁场和二荷场联合极限的研究推导，尚无独立形式化核验。

## 模型与假设

固定整数 $3\le N<\infty$，三维最近邻零场单位球面模型。点先验是均匀球面概率，每条无向边在指数中给 $\beta s_i\cdot s_j$。取[偶周期磁化率阈值](../../../continuity/endpoint.md#定理)和[该点的周期极限](../../../continuity/sphere.md)，
$$
 \begin{aligned}
 \beta_*&=\inf\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}
             \sum_{y\in(\mathbb Z/L\mathbb Z)^3}
                \langle s_0\cdot s_y\rangle_{L,\beta}=\infty\},\\
 \nu&=\lim_{L\to\infty,\ L\ {\rm even}}\langle\cdot\rangle_{L,\beta_*}.
 \end{aligned}
$$
不预设该阈值与自发磁化起点相等。记
$$
 \begin{gathered}
 z=s^1+\mathrm i s^2,\qquad G_{\rm lat}(y)=\nu(z_0\bar z_y),\quad
 X_R=\sum_{|y|_\infty\le R} G_{\rm lat}(y),\quad
 g_R=G_{\rm lat}(R e_1),\qquad b_R^2=\nu(z_0^2\bar z_{R e_1}^2),\\
 \Phi_R(f)=\frac{\sum_i f(i/R)s_i}{\sqrt{R^3(N/2)X_R}},\qquad
 d_R(f)=1-\frac{\nu(\Phi_R^1(f)^4)}{3\nu(\Phi_R^1(f)^2)^2},\\
 x=\limsup_{R\to\infty}\log_R X_R,\qquad
 p=\limsup_{R\to\infty}\log_R(R^3b_R).
 \end{gathered}
$$
W 表示所有标度子列极限的四点都是 Wick。由[单窗检验](../decay/one.md#一个预先固定的体窗即可)及[重构时保留截断四点](../README.md#必须再证什么)，对一个固定非负非零光滑紧支体窗证明 $\limsup_R d_R(f)>0$ 就够了。下文未证明这个下界。

本组主结果假设 W 及无穷多个二进 $R$ 满足
$$
            b_l\le C b_R (R/l)^\rho\quad(1\le l\le R),\qquad
                                 1<\rho<3/2 .
$$
称之为可积二荷纪录。$p>3/2$ 时取 $\rho>3-p$ 后可取 $R^\rho b_R$ 的纪录。一般情形尚缺这种增长。沿进一步共同子列用单实色磁场 $\sqrt2\,s^1$ 和格点窗 $v_R(i)=v(i/R)/(R^3\sqrt{g_R})$，由[普通增长](../../twoplane/regular.md#结论)用稍大于 $3/2$ 的指数，有 $X_R\asymp R^3 g_R$。该读数与 $\Phi_R^1(v)$ 差一个有界且有正下界的因子。条件图均先在充分大的偶周期图上读，再沿纪录子列送 $R$。

## 按全表选择

任选 $1\le k<N$，给定 $a_i=\sum_{j\le k}(s_i^j)^2$。令 $C_a(U)$ 是 $\sqrt2\sum_i U_i s_i^1$ 的条件二阶矩，$D_a(U)$ 是 $C_a(U)^2$ 减去条件四阶矩的三分之一。$C_0$ 是物理协方差型。

1. [重现磁窗](recover.md)用 $O(r^{-3})$ 个小格的振幅平均，作一枚带号随机窗 $A$。它使 $\mathbb E[C_a(v_R-A)+C_0(A)]$ 的上极限至多 $C r^{4-2\rho}$。第二项在计算磁方差时用一份与窗独立的图。这来自二荷场乘上同格磁场后的一次高斯缩并。
2. [全表选择](window.md)允许每张图自行选择非负窗，给出与固定体窗的条件协方差上界。特别对 $0\le U\le v_R$，若 $\mathbb E D_a(U)\to0$，则 $\mathbb E C_a(U)\to0$。文中还对同时存在任一违规子窗的概率给出了幂界。在物理 W 下，这解除[上批查询估计](../budget/query.md)中对查询次数的限制。
3. [全部条件零点](spectrum.md)进一步证明
   $$
    \lim_{m\to\infty}\limsup_R\limsup_{\rm vol}
       \mathbb E\sup_{0\le U\le v_R}\sum_{j>m}\lambda_j^U=0,
      \qquad
      \langle\exp(t\sqrt2\sum_i U_i s_i^1)\rangle_a
                     =\prod_j(1+\lambda_j^U t^2/2)
   $$
   其中权重递减排列。对固定体窗实场 $T\to\infty$，若 $T^2d_R(v)\to0$，零场表相对于带场表的相对熵除以 $T^2$ 趋于物理极限方差的一半。
4. [FK 簇](clusters.md)在 $k=1$ 时从独立翻号得到类似的尾平方和幂界。极限场在每个非零体窗内可表示成随机正测度乘独立公平符号的均方和，不需另加一个高斯场。簇质量 $p_j$ 满足 $\sum_jp_j^{6/5}=\infty$ 几乎必然，而 $\mathbb E\sum_j p_j^q<\infty$ 对 $2-4(2-\rho)/(7-2\rho)<q\le2$ 成立。

## 另三项估计

这些结果与上面的条件定理分别成文。有限图估计不使用 W 或可积二荷纪录。

* [逐层首达](growth.md)在慢增长反设 $x=1$ 下将终窗平方和上界改进到 $O_\epsilon(R^{22/15+\epsilon})$。首个公共点到终点距离与 $R$ 同阶时，两个实际扣量表上的响应必须同时超过 $R^{-2-1/15-\epsilon}$，其中一个超过 $R^{-2+\tau}$，任取 $0<\tau<4/15$。这里的量词为该文 (4) 的首达抽样，尚未消去共同选点的偏差。
* [逐带反号](xy.md)从 XY 的两端符号比较得到对原模型四阶亏损的检验。$N=3,4$ 时，对相关系数 $c>0$ 的两窗及归一和窗亏损 $d$，分隔带内两边界反向与同向固定的配分比 $Q_j$ 满足 $1-\prod_j(1-Q_j)\le e^{-c^2/(Cd)}$。一般 $N$ 有单边和简单回路构成的较弱比较，及对零场振幅下扭角尾概率的要求。仍缺相应的临界配分比下界。
* [随机割两侧的桥](cut.md)把跨割二点小转化为两组共用余量的角桥整条迹相距远。给定同一实振幅后独立抽取的两条符号桥也有相交上界。仅给定平面振幅后独立抽取时还缺对交换实轴不变的那部分依赖的控制。

## 对物理亏损还差什么

对确定性体窗，
$$
        C_0(v_R)^2-\mathbb E M(v_R)^4/3
           =\mathbb E D_a(v_R)-\operatorname{Var} C_a(v_R),
       \qquad M(u)=\sqrt2\sum_i u_i s_i^1 .
$$
新结论排除了有正方差而条件亏损趋零的子窗，尚未排除等式右侧两项都有正底且恰好抵消。还存在一个具体的换测度问题。按零场表平均时，条件对数配分除以场强平方趋零，可是物理对数配分仍有二次主项。要用[已有的似然判据](../trace/score.md#对数似然的自适应误差)，需要控制被实场提高权重后的表，零场表上的收敛没有给出这种控制。慢增长时还需另外解决可积纪录的存在问题。因此本组没有得出非高斯子列或重构后非零截断四点。

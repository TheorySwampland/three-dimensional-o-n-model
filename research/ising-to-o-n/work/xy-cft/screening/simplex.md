# 六张高斯表的单纯形和余微分

**S53，固定共形聚点上的恒等式，待复核。** 接[一张高斯表](hodge.md)与[六字补全](../weakform/six.md)。在六张同一信号的独立高斯表上，只取私有差的最高交错项，补全正好是加权余微分再做一步热平滑。这是一般六字补全的一个子类。

## 四个差向量

固定 $N$，高斯表仍取整盒 $B_{10N}$。若需直接使用六字补全，可将其半径参数取为 $N/2$ 并取偶数 $N$。设
$$
  m=aX,\qquad x_j=m+G_j,\qquad
  y_j=\frac1j\sum_{i=1}^j x_i,\qquad
  \mu_j=\mathcal L(x_1,\ldots,x_j),\qquad
  \rho_j=\text{密度}(y_j).
$$
$G_j$ 独立标准高斯，$\rho_j$ 是信号加方差 $1/j$ 的高斯密度。记
$$
   W_j(y)=E[\mathcal Z_N (\wedge^4 dm)(\xi)\mid y_j=y],
   \quad
   V_k(x)=(x_1-x_{k+1})\wedge\cdots\wedge(x_k-x_{k+1}) .
$$
与上一页的 $W$ 相比，$W_j$ 包括了信号振幅的四次幂。以下 $a\ge a_0$ 固定。可用无穷远点或[固定空隙的极点](../modulus/finitepole.md)。

将[五字密度 (1)](../weakform/six.md#五份资料上的交错密度)先取在高斯整表上，记为 $a_5$。有
$$
   \boxed{\qquad
      a_5(x_1,\ldots,x_5)
          =\tfrac15\langle V_4(x),W_5(y_5)\rangle .
          \qquad}                                                   \tag{1}
$$
字母表上的相应密度是再逐字、逐格按 $K_a$ 抽样后，给定五张字母表对 (1) 取条件平均。这由后处理不依赖物理参数及求导换序得到。

事实上给定真场，各字的高斯对数导数为 $\langle x_i-m,dm\rangle$。按五字交错性，可以将未微分的一字移到任意位置并取带号平均。于是所配的四向量从前四个 $x_i-m$ 的外积变为五个删一外积的带号和除以五，恰是 $V_4/5$。给定前五字后，对 $(\Phi,\mathcal Z_N)$ 的条件期望只需其均值 $y_5$。故得 (1)。

## 添一份报告

取六字上的交错函数
$$
      b(x)=\langle V_5(x),B(y_6)\rangle,\qquad B\in L^t(\rho_6;\wedge^5),
               \qquad 1<t<\infty .
$$
$P$ 表示与方差 $1/30$ 的中心高斯密度卷积，$d^*$ 是 Lebesgue 测度的余微分。则
$$
 \boxed{\quad
   E[b\mid x_1,\ldots,x_5]-a_5
        =\tfrac15\left\langle V_4(x),
              \frac{P\{d^*(\rho_6 B)-\rho_6 W_6\}}{\rho_5}(y_5)
                      \right\rangle .
       \quad}                                                       \tag{2}
$$
允许按分布先微分再卷积。为证，$y_5-y_6$ 是与 $y_6$ 和真场独立的方差 $1/30$ 的高斯，且 $x_1,\ldots,x_5$ 的中心差与以上各项独立。于是
$$
    \rho_5=P\rho_6,\qquad \rho_5 W_5=P(\rho_6 W_6).
$$
把 $V_5$ 前四个因子各减去最后因子得
$$
    V_5=V_4\wedge(x_5-x_6)
         =V_4\wedge(y_5-x_6)=6 V_4\wedge(y_5-y_6).
$$
第二个等号用 $x_5-y_5$ 属于 $V_4$ 的因子张成的空间。最后一个向量移到首位符号为正。给定前五字，$y_6=u$ 的条件密度为
$\rho_6(u)P(y_5-u)/\rho_5(y_5)$，此处 $P$ 兼指卷积核。
对每个坐标 $i$，
$6(y_5-u)_iP(y_5-u)=-\tfrac15\partial_i P(y_5-u)$。
逐坐标相加恰给
$d^*=-\sum_i\iota_{e_i}\partial_i$，合 (1) 即得 (2)。

这里 $V_k$ 与 $y_{k+1}$ 独立。对 $k=4,5$、任意固定的 $1<u<\infty$，有不依赖维数的双向比较
$$
      \|\langle V_k,B_0(y_{k+1})\rangle\|_{u,\mu_{k+1}}
                   \asymp_{k,u}
                          \|B_0\|_{u,\rho_{k+1}} .                  \tag{3}
$$
确实 $k$ 个差的协方差矩阵在样本指标上为 $I+\mathbf1\mathbf1^\top$，行列式 $k+1$。把它们换成 $k$ 个独立标准高斯的外积，只多因子 $\sqrt{k+1}$。给定均值后，配对的二阶平方为 $(k+1)!\,|B_0|^2$。在 $u\ge2$ 时依次积分各独立高斯，线性组合的高斯矩公式和 $L^{u/2}$ 的三角不等式给上界。$u<2$ 的下界可在 $u,4$ 之间内插到二阶。

特别若在均值为 $y_6$ 的空间解出
$$
      d^*(\rho_6 B)=\rho_6(W_6+e),
$$
则 (2) 的右端是 $\frac15\langle V_4,E[e(y_6)\mid y_5]\rangle$。设 $p_*=s/(s-1)$，$s$ 取[有限盒的五次差](../comparison/star.md#量词和结论)所用的阶数或更小的固定数。若 $t>p_*$、$\|B\|_{t,\rho_6}\le e^{o(N)}$ 且 $\|e\|_{p_*,\rho_6}$ 任意负幂小，则 (3) 和条件收缩给高斯六字补全。逐字经 $K_a$ 后仍是所需的补全。这一步不要求高斯整表本身有额外的分隔估计。

## 从任意六字密度返回一张高斯表

下面去掉对 $b$ 的形状限制。若 $b$ 是任意六字交错函数，记
$$
       e_5=E[b\mid x_1,\dots,x_5]-a_5 .
$$
则在单份表的空间存在五形式 $\mathcal B$ 及四形式 $\mathcal E$，满足
$$
 \boxed{\begin{aligned}
    d^*(\rho_1\mathcal B)&=\rho_1(W_1+\mathcal E),\\
    \|\mathcal B\|_{t,\rho_1}&\le C_t\|b\|_{t,\mu_6},\qquad
    \|\mathcal E\|_{p_*,\rho_1}\le C_{p_*}\|e_5\|_{p_*,\mu_5}.
 \end{aligned}}                                                     \tag{4}
$$
比较常数与信号、振幅和维数无关。方程按分布解释。

对 $k=4,5$ 在标准单纯形上以 $u_1,\ldots,u_k$ 取定向，其中 $u_{k+1}=1-\sum_{i\le k}u_i$，所有 $u_i\ge0$。取一份另加的独立标准高斯 $G_0$，令
$$
  \sigma=\sqrt{1-\sum_{i\le k+1}u_i^2},\qquad
  F(u)=\sum_{i\le k+1}u_i x_i+\sigma G_0,\qquad
  L_k\omega=E_{G_0}\int F^*\omega .
$$
积分不除单纯形体积。$L_k$ 输出在 $k+1$ 字上交错。对各固定 $1<q<\infty$，
$$
               \|L_k\omega\|_{q,\mu_{k+1}}
                              \le C_{k,q}\|\omega\|_{q,\rho_1}.    \tag{5}
$$
这是因为每处 $F$ 都与一份报告同律。内部各导向量
$$
      U_i=x_i-x_{k+1}-\frac{u_i-u_{k+1}}{\sigma}G_0
$$
联合独立于 $(\Phi,\mathcal Z_N,F)$，对高斯噪声只需核对同 $F-m$ 的协方差为零。它们在指标上的协方差矩阵为
$$
    I+\mathbf1\mathbf1^\top+vv^\top/\sigma^2,
                         \qquad v_i=u_i-u_{k+1}.
$$
其行列式至多 $C_k/\sigma^2$。如同 (3) 对给定 $F$ 的外积求矩，损失至多 $C_{k,q}/\sigma$。该函数在单纯形上可积，因为 $1-\sum u_i^2\ge1-\max_i u_i$。用积分三角不等式得 (5)。

对光滑紧支四形式 $\omega$，有
$$
 \begin{aligned}
         L_5 d\omega(x)&=\sum_{i=1}^6(-1)^i
                                      L_4\omega(x_{\widehat i}),\\
              E[a_5 L_4\omega]&=\int\langle W_1,\omega\rangle\rho_1 .
 \end{aligned}                                                      \tag{6}
$$
首式为 Stokes 公式，删第六字的面取正号。可先将 $\sigma$ 改为 $\sqrt{\sigma^2+\epsilon^2}$，各面沿用同一改法。固定顶点及噪声时，外积中只有一项能带 $G_0$，故在单纯形及各面上至多损失一次 $\sigma^{-1}$，再送 $\epsilon\downarrow0$。

核对次式时，在 (1) 中恢复 $\mathcal Z_N(\wedge^4dm)(\xi)$ 的条件期望。固定 $(\Phi,\mathcal Z_N,F)$，用高斯积矩公式对 $V_4$ 与 $U_1\wedge\cdots\wedge U_4$ 求二阶交叉矩。两个 $U_i$ 若彼此收缩，该项由空间指标交错而消去；$U_i$ 的条件均值均为零。故只留下每个 $U_i$ 分别收缩一条 $x_j-x_5$ 的项。其交叉协方差为 $(\delta_{ij}+1)I$，条件化没有改变它，因为 $U_i$ 与 $F$ 独立。于是按正交外积基，交叉矩是
$4!\det(I+\mathbf1\mathbf1^\top)=5!$ 倍恒等矩阵。乘上单纯形体积 $1/4!$ 及 (1) 的 $1/5$，总系数为一。

以相应实际律定义对偶映射 $L_k^*$。取
$$
      \mathcal B=L_5^* b/6,\qquad \mathcal E=L_4^* e_5 .
$$
由交错性，(6) 第一式乘 $b$ 取期望后六项相同。配合次式得到 (4) 的分布等式，范数界来自 (5)。

## 所需精度上的比较

设 $J(H)\ne0$，可把 $s$ 取到同时适用于[单表的四形式 (1)](hodge.md#一次高斯提升)。用该页的 $\omega_{N,a}$ 检验 (4)，$W_1=a^4 W_{N,a}$。按该页的记号，$\rho_1=\rho_{N,a}$。固定 $a$ 后取充分大 $N$，有
$$
        |J(H)|\le C_a\left(
          \|e_5\|_{p_*,\mu_5}+ e^{-cN}\|b\|_{p_*,\mu_6}\right).
                                                                    \tag{7}
$$
此处不要求 $t>p_*$，在 (4) 里直接用 $t=p_*$ 即可。测试的紧支截断沿用[单表的上界](hodge.md#物理四向量和上界)。这给**任意**交错高斯六字补全的代价下界。

反过来，在一份表的空间有 (4) 型近似解时，先把单份信号振幅取成 $\sqrt6\,a$。将观测值除以 $\sqrt6$，在 $\rho_6$ 上取 $B(y)=6^{-5/2}\mathcal B(\sqrt6\,y)$，因 $W_1(\sqrt6\,y)$ 对该大振幅等于 $6^2 W_6(y)$，得到上文所需的近似解，残差为 $6^{-2}\mathcal E(\sqrt6\,y)$。这样允许固定倍振幅变化，两种补全在所需的误差和费用范围相通。没有证明 (7) 左侧为零。只经字母后处理的任意补全也未在此提升回高斯表。

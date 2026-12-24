# 不变块的变温代价与实源下的频带估计

沿用[有序横向谱](spectrum.md)的记号。在三维最近邻单位球面铁磁上固定 $2\le N<\infty$，$J$ 是有序集中的紧区间，温度参数为 $\beta\in J$。本页为依赖原单元的研究推导，待复核。结果适用于任一有序分支的内部，不能把常数直接延至磁化消失的端点。

取齐次场 $hT$，$R=h^{-1/2}$，$m=M(0+)$，$A=m^2/\rho$。本页将[原谱估计 (1)](spectrum.md#结论)的幂次从 $1/7$ 改进到 $1/3$，允许频率权减弱。对任意 $0<b<1/3$，一致有

$$
 \boxed{\qquad
  |\rho(h)-\rho|\le C R^{-b},\qquad
  |Q_h(k)-Q^*_h(k)|\le C R^{2-b}(1+R|k|)^{-4/3},
       \qquad Q_h^*(k)=\frac{m^2}{mh+\rho|k|^2}.
 \qquad}                                                            \tag{1}
$$

这里 $k\in[-\pi,\pi]^3$。只把 (1) 平方积分尚不足以得到同阶的纵向系数余项。下一页从[频带随场的变化](bias.md)直接求零场不变块的偏差，给出变温连续模。

## 不变块

仍用[周期盒](spectrum.md#有限图输入与块平方)，边长 $L$ 为二次幂，体积 $V=L^3$。本节只需 $hV\ge L$，场充分小，盒充分大。记 $s_i=(T_i,z_i)$，$Y$ 为一个横向分量，$[U]=U-\mu U$。取任意二次幂 $1\le n\le L$，令

$$
 \mathcal A_n=\tfrac12\mathrm{Av}\sum_{B\in\mathcal B_n}
                        |B|\,|\overline s_B|^2,
 \qquad
 \mathcal H_n=\tfrac12\mathrm{Av}\sum_{B\in\mathcal B_n}
                        |B|\,|\overline s_B-M_L e_T|^2 .
$$

$\mathcal B_n$ 是 $n$ 立方体的不交铺砌，$\mathrm{Av}$ 为所有平移的平均。对 $T_\Sigma=\sum T_i$ 有

$$
 \mathcal A_n= M_L T_\Sigma+\mathcal H_n-\tfrac12 V M_L^2,
 \qquad
 \boxed{\qquad \|[\mathcal A_n]\|_2\le C\sqrt{Vn}.\qquad}           \tag{2}
$$

与[扣除横向平方 (4)](spectrum.md#有限图输入与块平方)的区别在于把纵向中心化平方也保留，因而 (2) 对最小尺度没有限制。

证明先去掉平移平均，铺砌嵌入二进铺砌族，写 $U=\tfrac12\sum_B |B|\,|\overline s_B|^2$。采用[不变量分部 (2)–(6)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)的条件量 $F=\mu(U\mid z)$、$a_i=\operatorname{Cov}(U,T_i\mid z)$、$m_i=\mu(T_i\mid z)$、$b_i=m_i\partial_i F$ 和 $r_i=|T_i|$。有

$$
   \mu\operatorname{Var}(U\mid z)\le CV,\qquad
   \|a_i/r_i\|_q+\|\partial_i F\|_q\le C_q
$$

于任一所需固定阶 $q$。说明这里不变读数的支撑可以增长。给定 $z$，$U$ 在每个符号上的振荡至多常数。给函数加减足够大的符号和后用条件符号正关联，协方差由振荡常数乘各对所读符号的协方差之和控制。故前两项都由[符号尾 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/force.md#一在一个点先求和)得到，包括每对取 $L^q$ 时的可和性。对 $\partial_i F$，按[同点求和](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#一隐去纵向符号后的源)先积掉 $\sigma_i$。涉及 $T_i$ 的显式项为 $r_i^2/(2|B|)$ 和 $r_i\tanh(r_i U_i)\sum_{j\in B\setminus\{i\}}T_j/|B|$，其中 $U_i=h+\beta\sum_{j\sim i}T_j$。对 $r_i^2$ 的导数有界，横向显式项的一阶导数也有界。分布导数项只需将一个邻点函数与已求和的 $U$ 作协方差，后者每点振荡仍有界。这给出所称常数。

对测试 $w_i=\partial_i\psi$，移到不读本点的代表 $u_i=w_{p_i}$。由[不变量分部第二节](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#二移动分部中的测试)，起点差和 $\mu\sum_i a_i g_i(u)$ 的总费用至多 $C\sqrt V\|\mathcal L\psi\|_2$，所用的正是上段两个逐点矩界。余下的是

$$
 \mu\sum_i u_i\cdot H_i,\qquad
 H_i=\mu\left(T_i\overline z_B-\overline T_B z_i\mid z\right),
                       \qquad i\in B .
$$

每个 $n$ 块内 $\sum_B H_i=0$ 逐构形成立。每个边长 $l\le n$ 的子块 $C\subset B$ 有 $\|\sum_C H_i\|_q\le C_q(l^3 n^{-1/2}+l^{5/2})\le C'_q l^{5/2}$。这是条件 Jensen 和横向块和的周期红外估计，参见[任意源的块和 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)。用[代表上的分级费用 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#二分部测试的乘子)的逐级分散部分，每级至多

$$
             C l^{-1/2}(V/l^3)^{1/2}l^{5/2}
                      \|\mathcal L\psi\|_2
               =C\sqrt{Vl}\,\|\mathcal L\psi\|_2.
$$

这里测试已在代表上，没有起点除以 $m_i$ 的项。求到 $n$ 即可。由像稠密性和条件方差界得 (2)，再平均铺砌。

以后用 $L\asymp R^{1+\delta}$，$\delta>0$ 可任意小。令 $n_1$ 为不超过 $R$ 的最大二次幂，$n<n_1$ 时记 $D_n=\mathcal H_n-\mathcal H_{2n}=\mathcal A_n-\mathcal A_{2n}$，末级 $D_{n_1}=\mathcal H_{n_1}$。则

$$
             \|[D_n]\|_2\le C\sqrt{Vn}
$$

由 (2) 及[纵向方差](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md)。沿用[频率权](temperature.md#纵向响应的平方积分) $w_n=W_n-W_{2n}$，末级 $w_{n_1}=W_{n_1}$。以 $S^a(k)$ 表示任一自旋分量中心化后的 Fourier 和，有

$$
 D_n=\frac1{2V}\sum_k w_n(k)\sum_{a=1}^N |S^a(k)|^2 .
$$

## 带有频率的四阶界

记 $P(k)=R^2(1+R|k|)^{-2}$，$k$ 在周期对偶格中。对至多四个频率 $k_i$ 以及任意分量，带重复的四阶累积量满足

$$
     |\kappa_4(S^{a_1}(k_1),\ldots,S^{a_4}(k_4))|
                        \le C V R^4\sum_i P(k_i).                    \tag{3}
$$

事实上在[锥管圆盘](spectrum.md#有限图输入与块平方)内给上述读数加场 $h t_i$。对数矩母函数的实部由加场指数实部的对数矩母函数控制。对每个 $|k_i|\ge1/R$ 用[周期高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)，其余用有界性，合用 Hölder 给出 $C V h^2\sum P(k_i)$。对数分支在零点为零，故在略小的圆盘上也有同阶模长界。Cauchy 估计即得 (3)。这里并不要求各频率非零。

记 $Q=Q_{h,L}$。按交叉配对，定义余项 $E_n(k)$ 为

$$
   \frac{h^2}V\operatorname{Cov}(|Y(k)|^2,D_n)
                         = h^2 w_n(k) Q(k)^2+E_n(k).
$$

纵横协方差为零。后文还用相同定义的纵向误差 $E_n^\parallel(k)$，把 $Y(k)$ 换成中心化的 $T(k)$，$Q$ 换成该分量的中心化谱。由 $\sum w_n\le V/n^3$ 和 $V^{-1}\sum w_n(k)P(k)\le C/n$，有以下两界

$$
 \begin{aligned}
 |E_n(k)|&\le C\big[P(k)/n^3+1/n\big],\\
 |E_n(k)|&\le C R^{3\delta/2}\sqrt{n/R}\,(1+R|k|)^{-2}.             \tag{4}
 \end{aligned}
$$

首行用 (3)，其中频率和的界由 $1/n$ 分频直接得到。首行同样适用于 $E_n^\parallel$。第二行对协方差用 (2) 之后的 $D_n$ 方差界和[单频二阶矩 (2)](spectrum.md#有限图输入与块平方)。交叉配对项对 $n<n_1$ 用 $w_n(k)\le Cn^2|k|^2$，末级直接用 $Q\le CP$。

## 在真实倾斜下读一个频带

若 $n<n_1$，还有对每个 $\epsilon>0$ 的估计

$$
   \boxed{\qquad
        |E_n(k)|\le C_\epsilon R^\epsilon
                     \big[n^{-1}+n^2 h^2 P(k)\big].
        \qquad}                                                      \tag{5}
$$

固定 $f$ 为该频率的余弦或正弦，令 $d\mu_t\propto e^{thY(f)}d\mu$，$t$ 为绝对值至多一个小常数的实数。从 (3) 证明中对数矩母函数及其导数的界得

$$
              H(\mu_t\mid\mu)\le C V h^2 P(k).
$$

另一方面 $D_n$ 非负，$w_n(0)=0$。由周期高斯支配和[移动平均差的高斯积分](../../../ising-to-o-n/work/continuity/weak-profile.md#二紧支扰动后仍取最大长度)，

$$
                 \log\mu e^{cD_n/n^2}\le C V/n^3.
$$

具体地，对各分量在线性空间上用实 Fourier 乘子 $w_n^{1/2}$，乘后向量的次高斯矩阵的算子范数至多 $C\max_{q\ne0} w_n(q)/|q|^2\le C'n^2$，迹至多 $CV/n$。后一式低频直接用 $n^2$ 乘格点数，高频用 $\sum w_n\le V/n^3$。以独立实高斯线性化平方，取 $c$ 充分小，对数行列式由迹乘 $C/n^2$ 控制。故熵不等式给

$$
    0\le F_n(t):=V^{-1}\mu_t D_n
                  \le C\big[n^{-1}+n^2h^2 P(k)\big].
$$

在固定小复圆盘上 $F_n(t)$ 解析且模长至多 $C(V+R^2)$。确实把每项二阶矩拆成均值积和二阶累积量，每个 Fourier 和的均值可用同一圆盘对数配分在额外源上的导数界 $CV$，二阶累积量至多 $CVR^2$。再用 $\sum w_n\le V$ 并计入 $V^{-2}$ 归一化即得。只须这一多项式界。对实轴作 $j$ 点插值，步长 $R^{-\epsilon/4}$，取 $j$ 充分大，则二阶导数的误差由固定 $j$ 阶导数界支付，主项损失 $R^{\epsilon/2}$。从 $n^{-1}\ge R^{-1}$ 得

$$
          |F_n''(0)|\le C_\epsilon R^\epsilon
                         [n^{-1}+n^2 h^2 P(k)] .
$$

左侧未取绝对值时即 $h^2\operatorname{Cov}(Y(f)^2,D_n)/V$。合并正弦、余弦再扣除至多 $C n^2 h^2 P(k)$ 的交叉配对项，得 (5)。作纵向倾斜时将被测和减去均值，二阶导数仍是相应协方差。其中心化谱也由 $CP(k)$ 控制，低频用锥管圆盘的二阶导数，高频用红外界。因此 (5) 也对 $E_n^\parallel$ 成立。

## 场微分与低频

注意 $\mathcal A_1=V/2$ 是常数。由 (2) 的恒等式和 $\mathcal H_1=\sum_{n\le n_1}D_n$，精确地有

$$
  h^2\left(\partial_h Q+Q^2/M_L\right)
                  =-M_L^{-1}\sum_{n\le n_1} E_n(k).
$$

令 $p=R|k|$。上一节的估计其实给出对每个 $n\le n_1$ 的

$$
    |E_n(k)|\le C_\epsilon R^{\epsilon+3\delta/2}
                                  R^{-1/3}(1+p)^{-4/3}.
$$

验证如下。先按 (4) 第一行和 (5) 取小，得到不计 $CR^\epsilon$ 时的上界

$$
          n^{-1}+(1+p)^{-2}\min(n^2/R^2,R^2/n^3).
$$

末级可只用 (4) 第一行。括号至多 $R^{-2/5}$。对 $n^{-1}$ 再与 (4) 第二行取小，以权重 $1/3,2/3$ 几何平均即得。求和只多付对数。故[先前的场微分 (5)](spectrum.md#场微分)右边如今可以换成 $C_a R^{4-a}(1+R|k|)^{-4/3}$，其中 $a<1/3$ 任取，$\delta,\epsilon$ 足够小。

照[有限周期转体谱](spectrum.md#从有限周期传到体谱)及其后两节的证明，取 $b<a<1/3$。频率插值仍只需到 $R|k|=\sqrt R$，更高频用红外界，因为 $(1/2)(2-4/3)=1/3$。低频倒数的二阶和四阶导数估计不变，向小场反向比较的级数用 $2-b>4/3$。这就得到 (1)，且

$$
     \int_{[-\pi,\pi]^3}
        |Q_h(k)^2-Q_h^*(k)^2|\,\frac{d^3 k}{(2\pi)^3}
                                    \le C_b R^{1-b}.                 \tag{6}
$$

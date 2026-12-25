# 用真实创新减去一条随终点改变的鞅

**研究推导，待复核。** 本页给出全程检验，只用各行普通桥预测和协方差，以及一访密度。被减去的鞅自身在 W 下可以有发散的末值方差，因而避开[固定费用减项的障碍 (8)](../beyond/mixed.md#对半剂量创新的反向检验)。在公共时钟的固定档以前，差的全部二次变差在均值下消失。后面还需要一致估计。

## 显式的被减项

用[跨行式](evolution.md)的记号，取 $\Lambda=1$，对任意 $T>0$ 令
$$
  L_s=(1+s\Gamma)R_T,\qquad
  C^i_s=\operatorname{Cov}_{\pi_i}(y\mid\mathcal F_s),\qquad
  dB^i_s=dO(s)-\widehat y^{\,i}(s)ds .
$$
$B^i$ 是桥律下的创新布朗运动，与初始四点矩阵 $B$ 区分。用 $e_i$ 表第 $i$ 个单位向量。定义
$$
 P_i^T(s)=\frac{\sqrt{ng}}{a_i}
    \int_0^{s\wedge T}e_i^\top
       \left[\Gamma_v+(1-L_v^2)(C^i_v-\Gamma_v)\right]dB^i_v .
                                                                    \tag{1}
$$
这正是 $\sqrt{ng}\, F_i^{1}(T)/a_i$ 的条件均值鞅。事实上写 $d^i_s=\widehat y^{\,i}(s)-m(s)$，则
$$
  dm=\Gamma_s(dB^i_s+d^i_s ds),\qquad
  dd^i_s=(C^i_s-\Gamma_s)dB^i_s-\Gamma_s d^i_s ds .
$$
所以 $s\le T$ 时
$$
  P_i^T(s)=\frac{\sqrt{ng}}{a_i}
    \left[m(s)+(1-L_s^2)d^i_s+
                 \int_0^s L_v\Gamma_T d^i_v\,dv\right]_i .           \tag{2}
$$
这里用 $L_s'=L_s\Gamma_s=\Gamma_T$，漂移逐项抵消。取 $s=T$ 得所称末值。等价地，可直接用[连续旋转 (5)](../beyond/joint.md#混合协方差的约束)和确定测试 $K(s)=1-L_s^2$ 于 $[0,T]$，以后取零。

设
$$
  U_i^T=Z_i^*-P_i^T,\qquad
  h_i(s)=\frac{2u_i r_i(s)}{2u_i r_i(s)+s\iota_i(s)/(ng)},\qquad
  J_i(U)=\int_0^\infty
       \mathbb E_{\pi_i}\big[h_i(s)|U(s)-U(s/2)|^2\big]\frac{ds}{s}.
$$
这里 $Z_i^*(s)=\sqrt{ng}\,\widehat y^{\,i}_i(s)/d_i$ 是根处的预测，$d_i=I_i^0/a_i$。这同上面向量 $d^i_s$ 无关。有限图上有
$$
 \boxed{\quad
 \left|\frac1N\sum_{i\in D}\frac{a_i^2}{ng}
               +\frac12\operatorname{tr}(B-R_T B R_T)\right|^2
 \ \le\ 2\delta \sum_{i\in D}\frac{a_i^3}{(ng)^2 u_i}\,J_i(U_i^T).
 \quad}                                                            \tag{3}
$$
证明如下。由[联合稿 (4)](../beyond/joint.md#混合协方差的约束)在无穷端的等式和 $H_{ii}=-2a_i d_i/N$，
$\mathbb E_{\pi_i}[p_i(\infty) Z_i^*(\infty)]=-1/N$。
减去[跨行式 (5)](evolution.md#只用报告的一次式即可闭合矩阵递推)的一半，(3) 左侧即
$$
 \left|\sum_i\frac{a_i^2}{ng}\,
             \mathbb E_{\pi_i}[p_i(\infty)U_i^T(\infty)]\right|^2 .
$$
对任意从零开始的二阶有界桥鞅 $U$，有
$$
 \mathbb E_{\pi_i}[p_i(\infty)U(\infty)]
  =2\int_0^\infty
       \mathbb E_{\pi_i}\big[\sigma_i(s)(U(s)-U(s/2))\big]\frac{ds}{s}.
$$
确实 $\sigma_i(s)=s^{-1}\int_0^s v\,dp_i(v)$，交换积分时对 $s\in[v,2v]$ 有 $\int v\,ds/s^2=1/2$，两鞅的互变差绝对值可积。用[联合费用 (11)](../beyond/joint.md#直接取得同档的创新形式)，即
$\sum_i2u_i a_i\int\mathbb E_{\pi_i}[\sigma_i^2/h_i]ds/s\le\delta$，作 Cauchy 即证 (3)。有限 $T$ 和固定 $R$ 时，式 (2) 与[周期极限论证](evolution.md#周期极限的含义)给读数的极限。$s>2T$ 的增量回到未修正的 $Z_i^*$，两端可分别用[原有的尾界](../beyond/joint.md#三维的直接形式)及近零有界布朗系数。故 (3) 同样适用于全格。

## 大精度可检验的范围

用[初始矩阵的空间假设](screen.md#任意精度不要求二荷比的正底)和 $a_i\asymp\sqrt g,\ u_i\asymp1/(n\sqrt g)$，$|D|\asymp n$。在 $0<\delta\le1$ 下有
$$
   c\le C T\delta^{1-\kappa/3}+
               C\sqrt{\delta}\left(\frac1n\sum_i J_i(U_i^T)\right)^{1/2}.
                                                                    \tag{4}
$$
从而对 $0<T\le c_0\delta^{-(1-\kappa/3)}$，$c_0$ 足够小，均有
$$
          \frac1n\sum_i J_i(U_i^T)\ge c_1/\delta .                  \tag{5}
$$
若在无穷多个半径上找到任意满足此范围的 $T$ 令该平均有界，就得到严格正的亏损下界。允许取多个 $T$ 的凸组合，即在 $P_i^T$ 和迹项上同时按同一概率测度平均；对有限支撑的测度直接用线性，(4) 第一项只需用平均 $T$。特别地，选取 $T$ 的范围不依赖 $g/b$ 的上界。式 (5) 是下界，不能用来证明所需的一致上界。


## 固定档内连二次变差也消失

采用[跨行稿 (8)](evolution.md#w-下各行取绝对值仍趋零)的全部假设，尤其假定 W。对固定 $T$ 有
$$
 \frac1n\sum_i\mathbb E_{\pi_i}
       [U_i^T]_{v(T)}\longrightarrow0,\qquad
 \frac1n\sum_i J_i\big(U_i^T(\,\cdot\wedge v(T))\big)\longrightarrow0 .
                                                                    \tag{6}
$$
首个方括号表二次变差，$v(T)$ 是[公共时钟](../further/clock.md#公共时钟和普通腿的负矩)的逆。证明只须注意
$$
  \frac1n\sum_i\mathbb E_{\pi_i}|P_i^T(T)-c_i(T)|^2
        \le C\|\Gamma_T\|_{\rm HS}^2
                          \left(\int_0^T\varepsilon(s)ds\right)^2 .
$$
用 (2) 和各行的确定方向界即得。$Z_i^*(v(T))$ 与 $c_i(T)$ 的均方差平均也趋零，故可将前者与 $P_i^T(T)$ 直接作差。按 $\mathcal F_{v(T)}$ 投影再用鞅等距，得 (6) 首式。对任何从零开始二阶有界的桥鞅，$J_i$ 至多为末值二阶矩乘 $\log 2$，这是先舍掉 $h_i$ 再积增量方差得到的，故次式也成立。明确地说，首式内部的变差为
$$
 \frac{ng}{a_i^2}\int_0^{v(T)}
 \left\|e_i^\top\left[
   \frac{a_i}{d_i} C^i_s-\Gamma_s-(1-L_s^2)(C^i_s-\Gamma_s)
                      \right]\right\|_2^2 ds .
$$
因此结论曾经涉及的逐根小分母 $d_i$ 已经放在二次变差之内。

另一方面由[线性下界](../beyond/selection.md#小盒上不可省去的线性成分)和上一段的末值比较，
$$
       \liminf_R\frac1n\sum_i\mathbb E_{\pi_i}|P_i^T(T)|^2
                             \ge c\sqrt T
$$
对每个充分大的固定 $T$ 成立。若线性下界只对内部小盒使用，保留其固定正比例的行即可。固定 $T$ 下 $c_i(T)$ 的二阶矩换律无损由报告总变差及高矩得到。故按先选档再送格距的对角法，可以同时使 $T_R\to\infty$、(6) 成立、被减鞅的平均末值二阶矩发散及 (4) 首项消失。这里没有声称任意增长精度都可以套用 (6)。

最后可以直接比较费用所在的时间。令 $\tau=v(T)$，把 $U_i^T$ 分成停住与停后两段。停后段中 $P_i^T(\,\cdot)-P_i^T(\,\cdot\wedge\tau)$ 的 $J_i$ 平均也趋零。事实上
$P_i^T(T)-P_i^T(\tau)$ 的二阶矩等于 $P_i^T(T)$ 对 $\mathcal F_\tau$ 的投影误差，用 $c_i(\tau)$ 作候选，按[跨行稿 (8)](evolution.md#w-下各行取绝对值仍趋零)的证明即可。因此对固定 $T$，在 (3) 中将 $J_i(U_i^T)$ 换成 $J_i(Z_i^*(\,\cdot)-Z_i^*(\,\cdot\wedge\tau))$，平均后取平方根的差为 $o_T(1)$。这也说明为何不能仅用各固定档上的消去推出结论。真正需要估计的是 (3) 中含终点 $T$ 的整个积分，尤其是 $s>2T$ 以后和公共时钟提前停止的路径。

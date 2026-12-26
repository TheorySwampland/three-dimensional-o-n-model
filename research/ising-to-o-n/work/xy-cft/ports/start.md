# 高阶消矩根的两级更新

**原格推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设 W、H，采用[消矩表的窗与中心](ratio.md#消矩表和一次条件比较)。以下以 $h$ 格为距离单位，报告为 $Y_j=\sqrt{t_j}U_j+Z_j$，$0\le t_j\le\lambda$，允许任意有限子表。$T$ 是距指定根 $i$ 至少 $D$ 个单位的全部真角或其私有资料。记 $\mathfrak d F=E[F\mid T,Y]-E[F\mid Y]$。

## 尺度

取 $1/2<\delta<\Delta$，$\beta=3-2\delta$，$\rho=\lambda^{-1/\beta}$。令 $\gamma>1/2$ 充分近 $1/2$，严格小于 $\delta$ 及[局部报告 (2)](collar.md#同一局部函数可随报告改变)、[完整外部高矩 (1)](../winding/translate.md#结论)可用的上限。因 $\beta<2$，可选 $\theta<2/3$ 使
$$
       \theta>\max\left\{\gamma,\ 1-2\gamma/3,\
           \frac{\gamma}{1/2+\gamma/\beta},\ \frac65(1-\gamma)\right\}.
$$
事实上在 $\gamma=1/2$，第三项严格小于 $2/3$，第二项稍增 $\gamma$ 后也严格小于 $2/3$。置 $L=\lambda^{-1/\theta}$，取 $\epsilon>0$ 充分小使
$$
 \lambda L^\gamma+\lambda^{3/2} L^{3/2-\gamma}
     +\sqrt\lambda(L/\rho)^\gamma+\lambda^{5/2}L^{3-3\gamma}
                  \le 4\lambda^{40\epsilon}.                       \tag{1}
$$
目标是在 $1\le D\le L$ 上取得
$$
 \boxed{\quad
 \|\mathfrak d U_i\|_2\le C\left[D^{-A}
       +\lambda^{-2\epsilon}\left(\sqrt\lambda D^{-2\gamma}
                                   +\lambda D^{-\gamma}\right)\right]
 \quad}                                                             \tag{2}
$$
其中 $A$ 充分大，消矩阶数随后取得充分大。$\lambda$ 充分小。在 $D=L$，由[终端信息积分](../winding/erase.md#积分精度)，对 $n\le C L^3$ 枚报告及距整张表至少 $L$ 的真端，(2) 即给
$$
     I(T:Y)\le C n\big(\lambda L^{-2A}+
                  \lambda^{2-4\epsilon}L^{-4\gamma}
                  +\lambda^{3-4\epsilon} L^{-2\gamma}\big)
                               \le C L^{-c}.                       \tag{3}
$$
中间一项用 $2\theta+4\gamma>3$，最后一项用 (1)。这里消矩不可省。

## 暂去小表

置 $s=\lambda^{-\eta}$，$w=s^{1/3}$，$\eta$ 取得充分小，使下文所有固定次的位置费用 $s^C$ 可用 $\lambda^{-\epsilon/2}$ 支付。常数幂只用至多四枚标签的计数。记 $Y_>$ 为拿走距根至多 $s$ 的报告后的余表，$\mathfrak d_>$ 表使用余表。对拿走的报告 $y$，令 $u_j=\sqrt{t_j/\lambda}U_j$，用 $P$ 表给或不给 $T$ 的旧预测，设
$$
      N_k=\langle P[U_i u^{\otimes k}],H_k(y)\rangle/k!,
           \qquad D_k=\langle P[u^{\otimes k}],H_k(y)\rangle/k!,
$$
$H_k$ 是标准高斯 Hermite 张量。给出 $y$ 的预测是这两套系数按 $\sqrt\lambda$ 展开的比。截到三次，真实律下任意固定阶的余项至多 $C_p\lambda^2s^C$。的确 Taylor 展开似然 $\exp(\sqrt\lambda\,u\cdot y-\lambda |u|^2/2)$，各阶导数在纯噪声下只需固定次数的矩和 $E e^{C_p\lambda|u|^2}$，由单窗次高斯及 $\lambda s^3=o(1)$ 得到。分母正负矩同样由 Jensen 得到，可换回真实律。当 $D\ge s^2$ 时，全部含 $N_0$ 的项由[单根孤立 (1)](ratio.md#消矩表和一次条件比较)小于 $\lambda^3$，所需消矩阶在 $\eta$ 后选择。余下三次多项式是
$$
       \sqrt\lambda N_1+\lambda(N_2-N_1D_1)
             +\lambda^{3/2}(N_3-N_2D_1+N_1(D_1^2-D_2)).
                                                                    \tag{4}
$$

当 $D\le\rho$，(2) 可在任意所需固定矩阶成立，并将 $2\epsilon$ 改为 $\epsilon$。确实信号算子平方范数至多 $C\lambda/\chi_h\le C'/\chi_{\lfloor Dh\rfloor}$，由窗支撑重数及[双尺度界](basis.md#尺度和线性表)。若 $D\ge s^2$，可先逐点给足白报告再降级。由[扣除无场二点 (1)](../witten/posterior.md#真实条件矩)，$P(U_iU_j)-E U_iU_j$ 在每个固定阶至多 $C_p D^{-2\delta}$。逐根误差按绝对权和计算即可。单根和三根乘积用[有号磁腿 (1)](../witten/wick.md#结论)得 $C_p D^{-\delta}$，因为至少有一枚未配对腿，其余至多一对用真实二点盒和。代入 (4) 后确定二点在两份预测中抵消，三次项只须 $\lambda^{3/2}\le\lambda D^{-\gamma}$。当 $D<s^2$，暂去半径 $D/4$ 的表，旧预测至多 $C D^{-A}$，其余直接用 $\sqrt\lambda(D+1)^C$。选小 $\eta$ 即可，有界 $D$ 用平凡界。

对 $D>\rho$，令 $B_2,B_3$ 分别为 $U_iU_j$ 与 $U_iU_jU_k$ 在 $\mathfrak d_>$ 下的二阶范数上确界，标签均距根至多 $4w$。有
$$
 \|\mathfrak d U_i\|_2\le \lambda^{-\epsilon}
 \big[\sqrt\lambda B_2+\lambda B_3+
                         \lambda^{3/2}\rho^{-\gamma}+\lambda^2\big].
                                                                    \tag{5}
$$
三次项的每个条件矩差用[跨壁估计 (2)](collar.md#同一局部函数可随报告改变)于半径 $C s$ 小盒、外半径 $\rho$ 的固定小倍，得 $q>2$ 阶至多 $C s^C\rho^{-\gamma}$。另有因子时用高矩。对 $N_1,N_2$，若其它标签都距根超过 $w$，根孤立，仍可略去。若全在 $4w$ 内用 $B_2,B_3$，乘实际 $y$ 时可先截在 $\lambda^{-\eta}$，余下用次高斯尾。

若 $j$ 在 $w$ 内，$k$ 超过 $4w$，在 $k$ 周围半径 $w/4$ 取真壁 $W_k$，厚度大于报告行直径的两倍。在两次旧预测中都可把 $U_k$ 换成 $M_k=E[U_k\mid W_k,Y_>]$，因为没有报告同时读到壁两侧的未给区域。$M_k$ 的固定阶范数至多 $C_p s^C\sqrt\lambda$，只须再暂去距 $k$ 至多 $w/8$ 的报告，旧预测由消矩界，补回用上述 Taylor 估计。将跨壁估计用于 $U_i U_j M_k$ 即取得 (5) 的第三项。对 $N_1D_1$ 同样处理 $D_1$ 的远根标签，近根标签单独用孤立估计。若差落在 $N_1$ 上，用跨壁估计及 $M_k$ 本身的界。这证明了 (5)。

## 由远到近更新

以 $D$ 作二进归纳，假设小于 $D/2$ 的距离已有 (2)。对 $B_2$ 先将乘积扣掉无条件均值，记所得局部读数为 $F_2$，三根原积记作 $F_3$。给或不给 $T$，先读距根至少 $D/8$ 的表，再按二进圈从远到近读到 $s$ 为止。初始 $F_2,F_3$ 预测由[完整外部高矩](../winding/translate.md)分别至多 $Cs^C D^{-2\gamma},Cs^C D^{-\gamma}$。

在半径 $d$ 的一圈同时揭露，$s\lesssim d\lesssim D/8$。对其中一枚 $U_j$，取根和 $j$ 各自半径 $d/16$ 的互离厚真壁 $W_i,W_j$，仍按上述厚度取。当前报告记作 $\mathcal F$，不含 $T$。置
$$
           P_k=E[F_k\mid W_i],\qquad
           Q_j=E[U_j\mid W_j,\mathcal F]-E[U_j\mid\mathcal F].
$$
在当前给或不给 $T$ 的协方差 $\operatorname{Cov}(F_k,U_j)$ 中都可把两个输入换成 $P_k,Q_j$。根壁内尚无观测，另一壁也保留了全部跨壁支撑所需的真角。于是 $\|P_k\|_p\le C_p s^C d^{-b_k}$，$b_2=2\gamma,b_3=\gamma$。令
$$
                  H_d=\sqrt\lambda d^{-2\gamma}+\lambda d^{-\gamma}.
$$
归纳给 $\|Q_j\|_2+\|\mathfrak d_{\mathcal F}U_j\|_2\le C\lambda^{-2\epsilon}H_d$。这里分别把 $W_j$ 或 $T$ 当作远端，半径取 $d/32$，$A$ 事先取得充分大使 $d^{-A}$ 可略。该式在略高于二阶也可用，多付 $\lambda^{-\epsilon}$，由固定高矩插值及 $d\le L$。当 $d\le\rho$，前述自然半径估计直接给全部所需阶。

因此两份协方差本身的略高于二阶范数至多 $Cs^C\lambda^{-3\epsilon}d^{-b_k}H_d$。对 $k=2$，协方差之差的二阶范数还可乘
$$
                          \min(1,(d/\rho)^\gamma).
$$
确实 $d$ 小于 $\rho$ 固定小倍时，将两壁一起装入半径 $C d$ 的盒，对 $P_2 Q_j,P_2,Q_j$ 用跨壁估计 (2)，允许这些函数含全部当前报告，$Q_j$ 此时有按 $H_d$ 计的高矩。对 $d$ 较大时直接用两项和。

按[真实条件均值创新](derivative.md#留一个孔时的差分)，每圈鞅项在二阶至多付相应协方差上界乘 $C\sqrt\lambda d^{3/2}$。对三根用两次独立计算各自的预测增量即可。对两根取差时，在给出 $T$ 的创新下另有漂移，由没给 $T$ 的协方差乘预测差 $\mathfrak d_{\mathcal F}U_j$ 再乘 $t_j$。

## 漂移另用一次三次预测

漂移的两个因子中只对协方差用归纳所得的略高于二阶估计，另一因子取足够高的固定阶。$d\le\rho$ 时该因子至多 $C\lambda^{-\epsilon}H_d$。$\rho<d<\lambda^{-1}$ 时用半径 $\rho$ 的固定小倍作初值，至多 $C\lambda^{1-\epsilon}$，因为 $2\gamma/\beta>1/2$。当 $d\ge\lambda^{-1}$ 时用[三次预测的固定高矩](quartic.md#三次预测的固定高矩)，在给与不给 $T$ 之间消去相同的确定项，得 $C_p\lambda^{3/2}$。该处所需真端距离仅为 $4\lambda^{-b_0}$，$b_0<1$，且只对当前根要求。各报告的相对振幅可并入窗。若目标本身的振幅小，不能除以它。用[三次预测的系数计算 (5)](cubic.md#低阶系数和确定三次项)，把目标作为子表以外的额外根。此时原线性行改为 $\sqrt t C_{i,D}\Sigma_t^{-1}$，右侧根行改为原根减去 $t C_{i,D}\Sigma_t^{-1}$ 倍的各表内根，其余估计及确定项的消去均不变。

去掉共同费用 $C s^C\lambda^{-6\epsilon}$，各圈漂移的二阶范数之和至多
$$
 \begin{aligned}
 &\lambda\sum_{d\le\rho} d^{3-2\gamma}H_d^2
 +\lambda^2\sum_{\rho<d<\lambda^{-1}}d^{3-2\gamma}H_d
 +\lambda^{5/2}\sum_{\lambda^{-1}\le d\le D}d^{3-2\gamma}H_d\\
 &\hspace{15mm}\le C\big(\lambda^2+\lambda^3 D^{3-4\gamma}
               +\lambda^{3/2}+\lambda^{7/2}D^{3-3\gamma}\big).
 \end{aligned}
$$
均为二进和，使用 $\gamma>1/2$，末段 $H_d\le2\lambda d^{-\gamma}$。各项除以 $\sqrt\lambda D^{-\gamma}$ 后由 (1) 有至少 $40\epsilon$ 次的节省，末项用 $(\lambda^{3/2}L^{3/2-\gamma})^2$。

去掉同样的共同费用，$F_2$ 的鞅差合计至多
$$
    C\sqrt\lambda\sum_{d\le D}d^{3/2-2\gamma}
                      H_d\min(1,(d/\rho)^\gamma)
              \le C(\lambda\rho^{-\gamma}+\lambda^{3/2}).
$$
$F_3$ 两次鞅的合计至多
$$
         C\sqrt\lambda\sum_{d\le D} d^{3/2-\gamma}H_d
              \le C(\lambda+\lambda^{3/2}D^{3/2-2\gamma}).
$$
用 (1)，这两行分别比 $\sqrt\lambda D^{-\gamma}$、$D^{-\gamma}$ 至少省 $40\epsilon$ 次。加回初值，故
$$
     B_2\le C s^C(D^{-2\gamma}+\sqrt\lambda D^{-\gamma}),
      \qquad B_3\le C s^C D^{-\gamma}.
$$
代入 (5)，余下 $\lambda^{3/2}\rho^{-\gamma}$ 及 $\lambda^2$ 也由 (1) 吸收。取 $\eta$ 充分小，$\lambda$ 充分小，则 (2) 在大于自然半径的归纳步成立。严格说，先固定初值式中 $D^{-A}$ 的常数，大半径归纳只需在 $\lambda^{-2\epsilon}H_D$ 前取系数一。所有初值常数均由预留的小幂吸收，归纳没有逐档累积常数。

以上是三维消矩报告的远端估计，尚未扩到普通磁窗的同剂量。特别需要复核各圈中真实壁的放置与末段漂移所用的额外根高矩版。

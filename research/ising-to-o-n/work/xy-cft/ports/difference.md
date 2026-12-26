# 重叠磁片上的闭线性投影

**有限表推导，待复核。** 对一张已经读过的表 $Y$，再给每个胞一份独立高斯噪声下的报告 $Z$。所有局部测试共用**同一张** $Z$，两个测试的支撑可以相交。以下把终端到局部函数之和的最优预测，压到各小片分别增读时的密度差。局部负矩只作用在差分所见的几个胞上。

## 后验试验

以下先逐份固定 $Y$，用 $P$ 表已有后验。原变量 $X$ 包括终端 $T$ 及所有信号。有限指标集 $I$ 的胞各自有任意有限个实坐标。令
$$
    Z_i=U_i(X)+\xi_i,\qquad B_i=2U_i(X)+\eta_i,\qquad i\in I,
$$
噪声为标准高斯，独立于 $X$，不同胞独立。两套报告只指定各自的边缘实验，稍后将作耦合。以 $\gamma_D$ 表 $D\subset I$ 的纯噪声乘积律，定义
$$
     p_D(t,z)=\frac{dP(Z_D\in dz\mid T=t)}{d\gamma_D(z)},
     \qquad p_D(z)=\int p_D(t,z)dP_T(t),\qquad
     h_D=\frac{dP(B_D\in dz)}{d\gamma_D(z)}.
$$
在 $L^2(P)$ 中令 $\mathcal V$ 为常数和所有 $g_A(Z_A)$ 的闭线性张成，$A$ 取一族支撑 $\mathcal A$，$|A|\le d$。可先用有界函数。$\Pi$ 为到 $\mathcal V$ 的正交投影。置
$$
    \mathcal S=\{S\ne\varnothing:\exists A\in\mathcal A,\ S\subset A\},
      \qquad D(S)=\bigcup_{A\in\mathcal A,\ A\supset S} A .
$$
记 $1<s<2$，$p=s/(s-1)$，并写
$$
   K_S=\left(\int h_{D(S)}^{-s/(2-s)}d\gamma_{D(S)}\right)^{(2-s)/s},
   \qquad
   J_S=\int \|p_S(t,\cdot)-p_S\|_{L^p(\gamma_S)}^2dP_T(t).
$$

令 $\Pi_T$ 为 $\Pi$ 限制到终端的中心化二阶空间。则
$$
 \boxed{\qquad
       \|\Pi_T\|_{\rm HS}^2
         \le C_{s,d}\sum_{S\in\mathcal S}K_S J_S .
       \qquad}                                                     \tag{1}
$$
特别是两个终端读数的投影配对可以在看过 $Y$ 后自选这两个读数。所有常数独立于胞内的实坐标数。通常 $d$ 有界且每个 $D(S)$ 也只有有界个胞。

## 共同噪声和局部差分

令 $\rho=1/2$。先产生 $B$，再取两份
$$
       Z=\rho B+\sqrt{1-\rho^2}\,\xi,
       \qquad \widetilde Z=\rho B+\sqrt{1-\rho^2}\,\widetilde\xi,
$$
其中独立噪声重取。这给 $Z$ 所需的边缘。取有界局部函数的有限和 $g(Z)$。定义 $\delta_S g$ 为将 $S$ 内各胞从 $Z_i$ 换为 $\widetilde Z_i$ 的混合差，未换项的系数取一。未同时使用 $S$ 全体的项消失，所以只用到 $D(S)$。给定 $B$ 后按各胞独立的 $Z_i$ 律作正交分解
$$
                 g=\sum_{R\subset I}g_R^B.
$$
每一项只用 $Z_R$ 且在 $R$ 内逐胞中心化。此分解由对每个胞取平均及减平均的乘积得到。于是 $|R|>d$ 时项为零，并且
$$
    E[|\delta_S g|^2\mid B]
                   =2^{|S|}\sum_{R\supset S} E[|g_R^B|^2\mid B].
$$
事实上不同 $R$ 可用对称差中的胞积分，固定 $R$ 下不同换值选择也正交。对所有 $S\in\mathcal S$ 相加，得
$$
       \sum_{S\in\mathcal S} E|\delta_S g|^2
                   \le (3^d-1) E\operatorname{Var}(g\mid B)
                   \le (3^d-1)\operatorname{Var}(g).                \tag{2}
$$
这一步允许全部局部项彼此抵消。

现在将 $B$ 的分布改成独立标准高斯，记为 $P_0$。只需对 $D(S)$ 换律。由 Hölder，
$$
            \|\delta_S g\|_{L^s(P_0)}^2
                          \le K_S E|\delta_S g|^2 .                 \tag{3}
$$
在 $\gamma_I$ 下另将 $g$ 分解为 $\sum_R g_R$。此时给定 $Z_S$ 后，
$$
       E_0[\delta_S g\mid Z_S]
                   =\prod_{i\in S}(I-T_{\rho^2,i})\,g_S(Z_S),       \tag{4}
$$
$T_{a,i}$ 是第 $i$ 胞的高斯 Ornstein–Uhlenbeck 平均，相关系数为 $a$。因为 $(Z_i,\widetilde Z_i)$ 的相关系数为 $\rho^2$，$S$ 外全部胞独立积分，仅保留 $R=S$。

在单胞中心化的 $L^s$ 中，$I-T_{\rho^2}$ 有一致有界逆。具体用 $\sum_{j\ge0}T_{\rho^{2j}}$，前几项收缩，待 $\rho^{2j_0}\le\sqrt{s-1}$ 后用[高斯超收缩](../isolation/channel.md#从一份表再加噪)从 $s$ 到二阶，余项由二阶中心化收缩 $\rho^{2(j-j_0)}$ 求和。逐个固定其它坐标应用，(3)、(4) 给
$$
                  \|g_S\|_{L^s(\gamma_S)}^2
                      \le C_{s,d} K_S E|\delta_S g|^2 .             \tag{5}
$$

## 终端配对

在纯噪声下将 $g$ 分解后，对任一终端行有
$$
       E[g\mid T=t]-Eg=\sum_{S\in\mathcal S}
         \int g_S(z)\,[p_S(t,z)-p_S(z)]\,d\gamma_S(z).
$$
对 $z$ 用 Hölder，再对 $S$ 用带权 Cauchy，由 (2)、(5) 得
$$
    |E[g\mid T=t]-Eg|^2
       \le C_{s,d}\operatorname{Var}(g)
          \sum_{S\in\mathcal S}K_S \|p_S(t,\cdot)-p_S\|_{L^p(\gamma_S)}^2 .       \tag{6}
$$
对任意有限个正交归一的有界局部和，在它们的张成上逐行用 (6) 估计线性泛函的范数平方，再对 $t$ 积分。由可分性和有界局部和的稠密性，取上确界即得 $g\mapsto E[g\mid T]-Eg$ 在 $\mathcal V$ 上的 Hilbert–Schmidt 范数平方界。它的伴随就是 $\Pi_T$。这里从有界局部和取闭包仅用 $L^2(P)$ 下配对的连续性，不要求极限在纯噪声下收敛。

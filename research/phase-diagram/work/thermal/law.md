# 横向块和在冻结记录后的六次方尾

沿用[冻结临界场指数](frozen.md)的有序点和 $k$ 维横向空间 $E$。本页不另外改变方向图上的场。令 $D=[0,1)^3$，取原纵场 $H_R\ge0$ 满足 $\lambda H_R R^2\to b\in[0,\infty)$。$H_R=0$ 时仍取原纵向纯态。记 $D_R=R D\cap\mathbb Z^3$，$X$ 为 $E$ 内一个单位分量，
$$
            Z_R=\frac1{\sqrt A R^{5/2}}\sum_{i\in D_R} X_i .
$$
一份记录 $\mathcal R_R$ 可以是整张横向半径表 $r_i=|P_E s_i|$，也可以是原自旋在 $E^\perp$ 的整个投影表。更一般地只要求
$$
       \sigma(r_i:i\in D_R)\subset\mathcal R_R
                 \subset\sigma(P_{X^\perp}s_i:i\in\mathbb Z^3).
$$
令 $\Pi_R$ 为 $Z_R$ 给定 $\mathcal R_R$ 后的条件概率测度，当作以概率测度为值的随机变量。以下为研究推导，待复核。

## 结论

$\Pi_R$ 的分布紧。任一依律子列极限 $\Pi$ 几乎处处为对称概率，且对充分大的 $x$，
$$
     \boxed{\qquad
         e^{-C x^6}\le \Pi([x,\infty))\le e^{-c x^6}.
       \qquad}                                                       \tag{1}
$$
常数 $c,C>0$ 可只依赖 $b,k$，起始阈值允许随机。等价的双侧阶是
$$
              \log\int e^{t z}\,\Pi(dz)\asymp_{b,k} t^{6/5}
                                     \qquad (t\to\infty).             \tag{2}
$$
特别每个极限随机测度几乎处处非退化且非高斯。另一方面，先对记录平均的极限是普通高斯。这里考虑的是随机条件律的**分布**，没有在单份全格记录上断言所有尺度的条件律收敛。

## 保留可见的 Wick 平方

取横向场的归一化使协方差算子为 $(-\Delta+b)^{-1}$，以 $\Phi_1,\ldots,\Phi_k$ 表示 $E$ 中各根轴的独立极限，$\Phi_1$ 对应 $X$。置
$$
       a=\nu_0(T_0^2-X_0^2)>0,\qquad
       W_R=\frac{m^2}{A a R^2}\sum_{i\in D_R}
                       (r_i^2-\nu_{H_R}r_i^2).
$$
正性可用 $a\ge m^4$。由[二阶长波联合极限 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/hessian.md#结论)，
$$
       (Z_R,W_R)\Longrightarrow
           \left(Z=\Phi_1(\mathbf1_D),\quad
                   W=\sum_{i=1}^k :\!\Phi_i^2\!:(\mathbf1_D)\right).
                                                                    \tag{3}
$$
事实上单点 $r^2$ 在方向 $n$ 选向态的均值为常数加 $a|P_E n|^2$，在 $T$ 处一阶为零，球面 Hessian 为 $2aP_E$。可同时加入 $D$ 的所有二进小立方体 $C$ 上的同样一次和。归一化仍用整个盒的 $R^{5/2}$，记极限为 $Z_C$。

将这些一次和的整个可数表记为 $\mathbf Z_R$，包含 $Z_R$。取其给定记录的条件联合律 $\mathcal P_R$。由于单个坐标在原律下紧，联合表紧。在每个坐标上先取紧区间使其外概率可求和且总和任意小，乘积就是所需的紧集。再对这些紧集的补集用条件概率的 Markov 界，可使随机条件测度以任意高概率落在同一紧测度族中。故可取进一步子列使
$$
      (\mathbf Z_R,W_R,\mathcal P_R)\Longrightarrow(\mathbf Z,W,\mathcal P).
$$
$W_R$ 对记录可测。对有限个坐标的有界连续函数和 $W_R,\mathcal P_R$ 的有界连续函数乘积取极限，由塔性质得到
$$
                 \mathcal L(\mathbf Z\mid W,\mathcal P)=\mathcal P.
                                                                    \tag{4}
$$
$\mathcal P$ 在 $D$ 的边缘即 $\Pi$。有限尺度给定 $X^\perp$ 有无场符号反射，故条件对称性也成立。

## 上尾

证明对 $u\ge1$ 有
$$
               \log\mathbb E e^{u(Z^2-W)}\le C_{b,k} u^{3/2}.        \tag{5}
$$
令 $G$ 是 $(-\Delta+b)^{-1}$ 限制在 $D$ 两端的核，作为 $L^2(D)$ 上的算子。它正半定、Hilbert–Schmidt，按降序的特征值满足 $\lambda_j(G)\le C j^{-2/3}$。为见这一点，用 $l^3$ 个等大小子立方体的指标张成空间，在其正交补上，任意 $f$ 对每个小块的积分均为零。对全空间的光滑紧支测试 $v$，各块扣平均后由 Poincaré 得
$$
          |(f,v)|\le C l^{-1}\|f\|_2\|\nabla v\|_2 .
$$
按逆算子的变分式 $(f,Gf)\le C l^{-2}\|f\|_2^2$。取 $l$ 并合用极小极大即可，首项直接用核的可积性。

令 $P$ 为 $L^2(D)$ 中常数的正交投影，$|D|=1$。$W-Z^2+\mathbb E Z^2$ 是正半定算子的中心化高斯二次型，第一块算子为 $G^{1/2}(I-P)G^{1/2}$，其它 $k-1$ 块均为 $G$。这是 Wick 平方的二阶高斯积分表示，也可先在有限秩上相减再按 Hilbert–Schmidt 范数取极限。所有特征值 $\gamma_j$ 非负，按降序仍有 $\gamma_j\le C_k j^{-2/3}$。于是对有限截断，
$$
    \log\mathbb E e^{u(Z^2-W)}
       \le u\mathbb E Z^2+
                 \tfrac12\sum_j[2u\gamma_j-\log(1+2u\gamma_j)] .
$$
严格地说左侧先用同一中心化二次型截断，再由几乎处处收敛子列和 Fatou 传给极限。括号按 $\min(u\gamma_j,u^2\gamma_j^2)$ 计常数，分界 $j\asymp u^{3/2}$ 即得 (5)。

由 (4)、(5) 和 Markov 界，几乎必然对所有充分大的整数 $u$，
$$
             \log\int e^{u z^2}\,d\Pi(z)
                  \le u W+(C_{b,k}+1)u^{3/2}.
$$
例外概率由 $e^{-u^{3/2}}$ 求和。取 $u$ 为充分小常数乘 $x^4$ 的整数部分，用指数 Markov 就得 (1) 上界。积分上尾亦得 (2) 上界。

## 下尾所需的条件增压

对 $D$ 的 $K^3$ 等分块 $C$，$K$ 为二次幂，取 $t>0$。有
$$
        \log\int e^{t z}\,d\Pi(z)
             \ge\int\sum_C\log\cosh(t z_C)\,d\mathcal P(\mathbf z).
                                                                    \tag{6}
$$
事实上先在有限尺度上给定整张 $X^\perp$ 投影，用[只需一根符号的证明](frozen.md#下界只需一根符号)，对条件指数矩用 Griffiths，再对各子块取对数 Jensen。然后再条件于 $\mathcal R_R$，对总指数矩再用对数 Jensen，得有限尺度的 (6)。传极限时可先截断各项。对固定 $K,t$，全律下格点的一次和具有一致次高斯尾，由[遍历高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md)和[正场周期支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)即可。故条件积分截断的误差依概率一致趋零，对数内的指数矩由对称性至少为一。于是 (6) 对所需的可数列 $K,t=K^{5/2}$ 同时成立。

在未条件化的高斯极限上令
$$
             J_K=K^{-3}\sum_C\log\cosh(K^{5/2}Z_C).
$$
每个 $K^{5/2}Z_C$ 的方差为[块积分](frozen.md#下界只需一根符号) $c(b/K^2)$，故 $\mathbb E J_K$ 趋于正数。方差为 $O(1/K)$。确实用高斯 Poincaré 及 $|(\log\cosh)'|\le1$，所有块协方差非负，得到
$$
             \operatorname{Var} J_K
                \le K^{-6}K^5\sum_{C,C'} \mathbb E Z_C Z_{C'}
                =K^{-1}\mathbb E Z^2.
$$
由 (4) 对 $J_K$ 用条件 Jensen，同一界控制 $\int J_K\,d\mathcal P$ 相对原均值的均方差。沿二次幂可求和，故几乎处处对充分大的这些 $K$，该条件积分至少为正的确定常数。代入 (6)，再用场为正时的单调性补足两次幂之间的间隔，得 (2) 下界。

最后在 $\Pi$ 下对 $e^{t z}$ 用 Paley–Zygmund，不低于其均值一半的概率至少为 $\exp(-C't^{6/5})$，此事件上 $z\ge c' t^{1/5}$。取 $t=(x/c')^5$ 得 (1) 下界。

## 有限尺度的含义

由紧性与以上任一子列极限的性质，对任一趋零的确定数列 $\epsilon_R>0$，
$$
      \Pr\left(\inf_{v\ge0}d_{\rm BL}(\Pi_R,\mathcal N(0,v))
                                         \le\epsilon_R\right)\longrightarrow0 ,
$$
其中 $d_{\rm BL}$ 是有界 Lipschitz 距离。因为所有中心高斯律加上退化点质量在弱拓扑中组成闭集。若要求在一条确定的稀疏子列上有几乎处处的相应结论，可以再选子列使上述事件概率可求和。

这里的非高斯性由额外的真实平方记录和相应的条件符号律共同给出。没有用这一性质推断原模型无序相界上未冻结的临界场极限。

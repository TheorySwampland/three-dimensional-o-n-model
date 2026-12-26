# 高荷最低态与一张正磁球壳的重叠

**条件定理，研究推导待复核。** 取[正纵场的径向反号奇收缩](odd.md)的全部假设及记号。$O_k$ 是复二点为 $|x-y|^{-2L_k}$ 的真荷 $k$ 最低标量，按与同号词正配对定相位。在 $0<d\le1$ 时令
$$
            M_d=\int \chi(t/d)\,Z_c(t,\omega)\,dt\,d\omega,\qquad
            b_{k,d}=\langle O_k(0)\bar M_d^k\rangle .
$$
这是单位球面附近一层**普通磁场**的 $k$ 次方。给任意固定 $p>0$，有
$$
     \boxed{\quad
             |\log b_{k,d}|\le
                    C_p\big(k\log(2+k)+d L_k\big),
                   \qquad k^{-p}\le d\le1,\quad k\ge2.
          \quad}                                                   \tag{1}
$$
因此可先取 $d=k^{-4}$ 再将 $M_d$ 改为归一平均，代价的对数仍为 $O(k\log(2+k))$。不需要逐个 $k$ 给出统一的荷谱隙。所有点荷、磁窗与其幂均先在固定 $k,d$ 上取连续极限。

## 正磁场中两类配对

写 $W=H(M_d+\bar M_d)$。用无场磁律取期望，对以下两项均除以 $E e^W$，
$$
    A=\frac{\langle O_k(0)\bar O_k(\infty)e^W\rangle}{E e^W},
                 \qquad
    B=\frac{\langle O_k(0)O_k(\infty)e^W\rangle}{E e^W}.
$$
按径向转移定义，两式是 $T$ 在单位底层的同荷和反荷矩阵元各乘 $e^{dL_k}$。这正将 $H=0$ 时的 $A$ 置为一。由内部共轭，$e^{-dL_k}(A-B)$ 是 $T$ 在单位向量 $(\Omega_k-\bar\Omega_k)/\sqrt2$ 上的二次型。因而
$$
             0\le A-B\le
                \exp(dL_k+C d^{-2}-c d H^{1/(3-\Delta)}).          \tag{2}
$$

另有两条相反方向的界，
$$
       A\ge(1+H^2 V_d)^{-k},\qquad
                0\le B\le\frac{H^{2k}}{(k!)^2} b_{k,d}^2,\qquad
       V_d=E|M_d|^2\le C .                                         \tag{3}
$$
给出具体的传递。按[纯正磁词的投影](../../../ising-to-o-n/work/xy-cft/surface/positive.md#非零的纯磁测试)，取 $k$ 枚同号非负磁窗的乘积 $P$，窗互离，支在 $e^{-2}<|x|<e^{-1}$，与 $\Omega_k$ 的径向配对 $c_P$ 为正。保持全部柱坐标权，将 $P$ 再向内平移距离 $l$，乘 $e^{l L_k}/c_P$，记为 $P_l$。其关于单位球的径向向量趋于 $\Omega_k$，在固定的内切面也趋于相应的点态向量，因为可先从 $l$ 扣去固定宽度。两外端分别用其球反演后的共轭词和未共轭词。

对固定 $l$ 在原格使用[两侧交错 (4)](../../../ising-to-o-n/work/large-charge/uniformtilt.md#保留两侧的交错)。逐位置看有 $k$ 正 $k$ 负的外腿。有限稳定逼近中，无场归一后的纵源多项式为 $\prod_i(1+\lambda_i H^2)$，外腿插入后的对应归一式为 $\prod_i(1+\mu_i H^2)$。各自除以零纵源处本身。按降序 $\mu_i\ge\lambda_{i+k}$，故两个多项式之比至少为
$$
                  \prod_{i\le k}(1+\lambda_i H^2)^{-1}
                                     \ge(1+H^2\sum_i\lambda_i)^{-k}.
$$
$\sum_i\lambda_i$ 趋于原格 $V_d$。若所有外腿均正，次数为 $2k$，则剥去 $H^{2k}$ 后按首项归一，得到 $\mu_i\le\lambda_i$。故有外腿的加权均值除以无外腿的场配分至多为
$$
       \frac{H^{2k}}{(2k)!}
                 \langle P_l P_l^{I}\bar M_d^{2k}\rangle ,
$$
这里 $I$ 为柱反射，不带共轭。把此式中负腿按与内、外端的实际配偶分两组，由[真实配对分组上界](../../../ising-to-o-n/work/xy-cft/stress/ring.md#保留真实配对)，最多为
$$
         \frac{H^{2k}}{(k!)^2}
            \langle P_l\bar M_d^k\rangle
            \langle P_l^I\bar M_d^k\rangle .
$$

所有外点的正权及固定单位都可逐位置乘回。固定 $l$ 先传到连续极限，所用的普通磁窗全指数矩有界。反演后上式两个因子相同。再令 $l\to\infty$，左端的两种实场读数用[有界转移 (1)](odd.md)，无场磁词配对用球反射 Cauchy 及相应半径处的向量收敛。$V_d$ 的一致上界由磁二点可积。至此得 (3)。这一步也说明 $A,B$ 可以直接以普通磁词逼近定义，未要求有任意荷的欧氏体积分布。

## 两个大参数

由[大荷主项](stereo.md)，$L_k\lesssim k^{3/2}$。令 $H=C_p(2+k)^a$，其中
$$
                a/(3-\Delta)>p+\max(2p,3/2).
$$
在 $d\ge k^{-p}$ 时，增大 $C_p$ 使 (2) 上界低于 $(1+C H^2)^{-k}/2$。由 (3)
$$
                b_{k,d}\ge \frac{k!}{\sqrt2\,H^k}(1+C H^2)^{-k/2}.
$$
得到 (1) 所需下界。上界在 $t=-d/2$ 作球反射。原点端只付 $e^{dL_k/2}$。另一端的反射平方是两张不同号普通磁表的配对，两侧相距至少 $d/2$，由 Wick 至多为 $k!(C d^{-2\Delta})^k$。这就给出 (1)。

## 严格球面

令 $\sigma$ 为单位球面的概率面积测度，置
$$
    B_k=\int\langle O_k(0)\prod_{i=1}^k\bar Z(u_i)\rangle
                                                    \prod_i d\sigma(u_i).
$$
球反演表明也可用 $\bar O_k(\infty)$ 配同号正腿。取 $d=k^{-4}$，在 (1) 先反演，再把径向权 $e^{\Delta t}$ 及体积吸入单腿概率，所除的每腿总权与 $d$ 可比。所得各半径都在 $[1-d,1+d]$。由[同号点向外反射及角片负相关 (1)](../shell/thin.md)，
$$
                  \boxed{\quad |\log B_k|\le C k\log(2+k).\quad}     \tag{4}
$$
用到 $d L_k=O(1)$。上界也直接由球面反射及 $2\Delta<2$ 得到。真正高荷只在零与无穷远，$B_k$ 并非把 $O_k$ 沿球面涂抹。

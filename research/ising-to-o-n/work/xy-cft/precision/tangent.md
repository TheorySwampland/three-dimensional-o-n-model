# 从整盒配对返回原来的概率距离

**研究推导，待复核。** 沿[共同距离 (1)](input.md#共同上盖)及[相对精度](ratio.md)。先在固定第零步比较 $p=p_0$ 和 $q$，令 $1<\rho<2$。对半宽 $n$ 表 $B=B_n$ 记
$$
    g_B=(p_B-q_B)/(p_B+q_B),\quad \mu_B=(p_B+q_B)/2,\qquad
            Z_B=\frac{d(D_z|_B)}{dq_B},\quad z=J_3 V_0 ,
$$
$D_z$ 是[同一磁参照的三次响应](../equator/reverse.md#结论)，$V_0=F_{p_0}^\sharp-F_0^*$。有 $\|z\|\le C d$，$E_3^B$ 可任意秩，这里的对称上标 $B$ 和字母盒不同。

## 在每个对数盒内取回原矩

有固定 $c>0$，对 $n\le C_0\mathscr L$ 有
$$
  \boxed{\qquad
       \left\|p_B^{1/\rho}-q_B^{1/\rho}
               -\rho^{-1}q_B^{1/\rho}Z_B\right\|_{\ell^\rho}
                                \le C_{C_0} d^{1+c}.
       \qquad}                                                       \tag{1}
$$
这里对原子取开根，不对测试自身求导。由[响应的连续性](../equator/reverse.md#将反向测试的和式还给真实磁方向)，取其所需的固定 $p_0>\rho'$ 时先得到共轭阶。为取得高于 $\rho$ 的阶，改用以下估计。

对有界柱 $f$ 由[反向望远镜](../equator/reverse.md#将反向测试的和式还给真实磁方向)
$$
         D_z f=\sum_{l\ge0}\mathcal B_q(\mathcal L^l f,U_3 z).
$$
[固定有限矩的谱尾](../relative/variation.md#整格势在所有有限矩的谱尾)给 $U_3 z$ 的任意固定矩及多项式层权上界 $C\|z\|$。故对任意 $w>1$，在[条件协方差 (4)](../equator/columnpair.md#取一份连续的局部泛函)对第一端用 $w'=w/(w-1)$，第二端用严格大于 $w$ 的阶。按[各阶反向收缩 (4)](../relative/graded.md#反向指数收敛保留)求和得
$$
                 \|Z_B\|_{w,q}\le C_w(1+n)^{C_w}\|z\|.            \tag{2}
$$

取 $0<\eta<\min(1/2,\sigma/2)$，$\sigma$ 如[增长盒对数式 (2)](ratio.md#增长盒上除任意小质量外的双向相对误差)。在 $|\log(p_B/q_B)|\le d^\eta$ 上 $|p_B/q_B-1|\le 2d^\eta$，其余两律概率和为 $O(d^A)$，$A$ 可预定任意大。令 $H$ 为该好集上 $p_B/q_B-1$，其余取零。由[整盒对偶 (1)](../equator/reverse.md#结论)
$$
            \|H-Z_B\|_{1,q}\le C(1+n)^C d^\gamma+O(d^A)
$$
对任意预定 $\gamma<\rho$ 充分靠近 $\rho$ 成立。坏集上的去尾只用两边概率。

再用 (2) 将 $Z_B$ 截幅于 $d^\eta$，在一阶和 $\rho$ 阶上的损失均可小于 $d^A$，只须 $w$ 充分大，$n\le C_0\mathscr L$。这时差有共同上确界 $3d^\eta$，从而
$$
               \|H-Z_B\|_{\rho,q}^\rho
                 \le C(1+n)^C d^{\gamma+\eta(\rho-1)}+O(d^A).
$$
选 $\gamma+\eta(\rho-1)>\rho$。在好集上开根的二次余项由 $C d^\eta |H|$ 控制，$\|H\|_{\rho,q}\le C d(1+n)^a$。坏集上两份概率根的 $\ell^\rho$ 费由概率和开根控制，$Z_B$ 项用 (2)。略减正幂吸收对数即得 (1)。

## 由有限柱检出同参距离

若在 (1) 的访问中另有 $d_0\ge c_0 d$，则
$$
  \boxed{\qquad
       d\le C\|z\|\le C'\max_{1\le i\le r}|(p-q)f_i| ,
       \qquad}                                                       \tag{3}
$$
其中 $f_1,\ldots,f_r$ 是预选的 $r=\dim E_3^B$ 枚实柱，使 $(D_z f_i)_i$ 单射。若 $r=0$，这样的非零 $d$ 列不存在。

先由[覆盖数 (2)](../equator/sparse.md#结论)和[峰盒宽度](../rarity/peak.md#只留下很小的事件)得半径 $n\le C_0\mathscr L$，满足 $\|g_B\|_{\rho,\mu}\ge c d(1+n)^a$。此处取到上确界的固定比例即可，不用原来的单柱配准或速度下界。若 $n$ 有界，(1) 和 (2) 已够。

对增长的 $n$，(2) 在 $w=\rho$ 实际可取
$$
                  \|Z_B\|_{\rho,q}\le C (1+n)^3\|z\| .              \tag{4}
$$
取 $\|f\|_{\rho',q}\le1$ 的 $B$ 上柱，$\rho'>2$。把 $U_3z$ 按[逐层去低](../modulus/packet.md#全部层权与右特征映射)作二阶层分解 $\sum_l U_l$，每层的三以下读数均为零（严格低于三，含真空），各层范数有任意多项式层权上界 $C_m\|z\|$。具体可从条件增量逐层扣除一组固定半宽的柱右逆，相关系数只付 $(1+l)^3$，所扣的总和为零。对 $|x|\le C(1+n+l)$，$|\langle f,\tau_x U_l\rangle|\le\|U_l\|_2$。对更远的 $x$，两端在给定磁场后的私有数独立，故只配各自的磁条件平均。$U_l$ 一侧向距离 $|x|/8$ 的球面传播得 $C((1+l)/|x|)^3$，另一侧先居中再传播得 $C((1+n)/|x|)^\omega$，$\omega>0$ 取磁非真空隙以下。由[球面芽投影](../multiplication/weak.md#固定带以上的预测)及两球分隔，远和至多 $C(1+l)^3\|U_l\|_2$。对 $l$ 求和证得 (4)。

概率根距离与混合距离有固定倍比较，故 (1)、(4) 与 $a\ge4$ 给 $d\lesssim\|z\|$，且半峰的半宽实际有界。最后在固定各柱上用一次配对及有限维左逆，吸收 $o(d)$ 即得 (3)。

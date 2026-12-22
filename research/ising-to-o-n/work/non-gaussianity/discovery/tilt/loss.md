# 二荷纪录上的四次对数下界

**研究推导，待复核。** 取[同侧两端](../front.md)的三维临界态，三、四分量或自由 XY。对任意固定 $1<\rho<3$、$C_0<\infty$，在
$$
          b_l\le C_0(R/l)^\rho b_R\quad(1\le l\le R)
$$
的二进半径上，任意固定非零非负光滑紧支实磁窗及有内点的固定盒指标，在按单实色方差一归一后满足
$$
      \boxed{\qquad
          1-\mathbb E X_f^4/3\ \gtrsim\
                       (R b_R)^3/\log^4(2R) .
              \qquad}                                                \tag{1}
$$
不用 W。常数允许依赖原文参数与磁窗。以下用[两个有界磁读数](bounded.md)和[三维权范数](point.md)，把原来的 $11/2$ 次对数改为四次。

## 只读一侧

设非负归一磁窗支在 $x_1\le0$，$I\subset [1,R]\times[-R,R]^2$，$|I|\asymp R^3$，且零场 $h_i\ge a>0$，$a\le 1/R$，记 $\Lambda=\log(2/a)$。在[平衡双曲余弦倾斜](bounded.md)的 $\nu$ 下运行[逐面读取](../plane.md)的布朗报告，每面时长 $T$。对两份有界读数 $P,Q$，写
$$
      c_i^P(s)=\operatorname{Cov}_s(P,q_i),\qquad
           C_{ij}(s)=\operatorname{Cov}_s(q_i,q_j) .
$$
令 $d_i^P=c_i^P(0)$，$d_i^Q=c_i^Q(0)$，在本页一侧试验中要求
$
     \sum_{i\in I}(d_i^P+d_i^Q)\le C_1 R^3 a .
$
第 $k$ 面 $J$ 用同一份速率
$$
          \lambda_j=\left(1+\sum_{v\in J} C_{jv}+(c_j^P+c_j^Q)/a\right)^{-1}
                         \quad(j\in J).
$$
对尚在当前或未来的 $i$，后验协方差的鞅部分二次矩至读完 $i$ 面为止，至多为
$$
                      C T\,c_i^P(0)\Lambda^3 .                       \tag{2}
$$
事实上[整面 Bessel 界 (8)](../plane.md#同时控制当前面的线性读数)仍成立。正密度 $Z_i^P$ 的一次均值至多 $c_i^P(0)$，由非正漂移。取 $m=3+\Lambda$，用[有界化后的预测 (2)](bounded.md#一侧预测)及 $c_i^P(0)\ge c a$，得
$$
    \mathbb E (Z_i^P)^2\le
        c_i^P(0)^{1-1/(m-1)}
          \big(Cm^2/(1+i_1-k)\big)^{1+1/(m-1)}
             \lesssim c_i^P(0)\Lambda^2/(1+i_1-k).
$$
对 $k$ 求和即得 (2)。

## 漂移的平均费用

倾斜后不必逐点证明 $C_{ij}(0)$ 的上界。只需
$$
      \sum_k\sum_{i,j\in I_k} C_{ij}(0)\le CR^3\log(2R).
                                                                    \tag{3}
$$
这由每面求和的原图四阶范数及倾斜的二阶范数直接得到，具体用[二次场矩 (1)](../../../large-charge/tensorpressure.md)与普通二点平方在面上的 $O(\log(2R))$ 行和。因 $\mathbb E C_{ij}(s)\le C_{ij}(0)$ 且 $\mathbb E c_j^P(s)\le d_j^P$，$Q$ 同理，故
$$
        \mathbb E\int\sum_{j\in J_s}\lambda_j^{-1}\,ds
                                 \le C T R^3\log(2R).
                                                                    \tag{4}
$$

再由 $\lambda_j c_j^P\le a$，写 $H=\sum_I q_i$，漂移满足
$$
    \sum_i \mathbb E\int\sum_{j\in J_s}C_{ij}\lambda_j c_j^P\,ds
               \le T a\operatorname{Var}_\nu H
               \lesssim T a R^4 .                                    \tag{5}
$$
最后一步仍用零场二次场四阶范数，三维普通二点平方行和至多 $CR$。$Q$ 相同。

## 合并

取 $T=c a/\Lambda^3$，常数充分小。每个 $i\in I$ 在自己面内独立均匀选时。用 (2) 和漂移平均上界，平均到 $i$ 后，$c_i^P,c_i^Q$ 同时至少为 $c' a$ 的概率至少一半。于是由创新协变差与 (4) 的 Cauchy 估计，
$$
       D\gtrsim\operatorname{Cov}_\nu(P,Q)
        \ge \mathbb E\int\sum_{j\in J_s}\lambda_j c_j^P c_j^Q\,ds
        \gtrsim \frac{T R^3 a^2}{\log(2R)}
        \gtrsim \frac{R^3 a^3}{\Lambda^3\log(2R)} .                  \tag{6}
$$
首步用[原图亏损比较 (1)](bounded.md#有界的两份删场读数)。

在[同侧两端的盒窗](../front.md#逐面测量)上 $a=c b_R$，构造可取 $I$ 和磁窗有固定比例坐标间隙。二荷纪录若只有 $1<\rho<3$，两份初始响应的上界也不需要 $\rho<3/2$。确实在该间隙中取一张整面，$q_i$ 给定磁窗一侧的预测二范数是镜像振幅二点的平方根，由整面条件独立及反射。这至多为 $C b_R$，由[轴值固定倍率比较](../../twoplane/envelope.md#二荷纪录处的普通轴值)。故[两份删场的一点公式](bounded.md#有界的两份删场读数)中的 $-\mathbb E_\mu[B q_i]/Z$ 与 $\mathbb E_\mu[A q_i]/Z$ 都至多 $C b_R$，因为 $A,B$ 的二阶范数有界。这给所需的初始响应和上界。此时 $\Lambda\lesssim\log(2R)$，得到 (1) 在盒窗上的结论。最后沿[受控子窗步骤](../front.md#逐面测量)原样转到所给任意测试。

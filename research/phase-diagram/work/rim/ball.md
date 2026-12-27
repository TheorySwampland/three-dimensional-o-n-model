# 将指定开路的实际削弱自旋直接送入高斯切口

**研究推导，待复核。** 接[固定柱的切口](side.md)和原单元[带削弱参数的路](../../../ising-to-o-n/work/continuity/noisy-path.md#一条带削弱参数的路)。这里把[原单元在零场 XY 上的正测度分部](../../../ising-to-o-n/work/non-gaussianity/transport/identity.md#读数的导数)写到一般维数同轴有场图，并使用在有场时增加的同向非负项。对任意一根不与场垂直的轴，丢掉该轴的读数后，正权测度在各点都有统一的密度上界。完整记录时能见到的差异来自删去这一轴的效应。

## 球内的正测度

在任意有限铁磁图上取 $N\ge2$，点积相互作用 $J_{ij}$ 和共同单位轴 $T$ 上的实场 $h_i\ge0$。写
$$
     U(b)=\sum_{\{i,j\}}J_{ij} b_i\cdot b_j+\sum_i h_i T\cdot b_i
$$
用于单位球内的向量表。记 $\mu$ 为单位球面 Gibbs 律，配分为 $\mathcal Z$。沿用[真实散度 (3)](radial.md#指定源的散度)的径向乘积测度 $B_k$，其中参数此次取**全部 $N$ 维**。定义非负测度
$$
 \nu_{ij}(F)=\mathcal Z^{-1}
       \sum_{\pi:i\to j}\prod_{e\in\pi}J_e
         \int F(r s)e^{U(r s)}\,dB_{k(\pi)}(r)d\sigma(s) .
                                                                    \tag{1}
$$
$s$ 用独立单位球面先验。$\pi$ 是任一游走，含零步，$k$ 是到访次数。$\nu_{ij}=\nu_{ji}$。它在有访问的位置确实用球内自旋 $b_v=r_v s_v$，一般不绝对连续于 $\mu$。若 $Y\perp T$ 是单位轴，记 $K_{ij}=\mu[(Y\cdot s_i)(Y\cdot s_j)]$，则 $\nu_{ij}(1)=K_{ij}$。

对每个球乘积邻域内的光滑实函数 $F$，有
$$
    \boxed{\qquad
       \mu[s_i F]=\sum_j \nu_{ij}\big[h_j T F+\partial_j F\big] .
           \qquad}                                                   \tag{2}
$$
$\partial_j$ 是普通的全分量梯度。只需右侧使用的延拓，左侧在球面上积。特别地，若延拓在球面乘积上为零，右端之和也必为零。

可由逐点径向分部直接得到。给在 $i$ 处已有 $p$ 次访问的球内先验 $B_p(dr)d\sigma(s)$，有
$$
 \int r s\,G(rs)\,dB_p(r)d\sigma(s)
       =\int (\nabla G)(rs)\,dB_{p+1}(r)d\sigma(s).
$$
$p=0$ 用散度定理，$p\ge1$ 用 $(1-|b|^2)^p/(2^p p!)$ 对球内体积分部。应用于 $e^{U}F$，导数若命中普通边 $ij$ 就带 $J_{ij}$ 移往 $j$，其余两类给 (2) 的终项。迭代尾因某一点的访问阶乘而消失，和[单路绝对收敛](radial.md#指定源的散度)相同。取 $F(s)=Y\cdot s_j$ 并在 (2) 取 $Y$ 分量给质量等式。

给 $0\le\ell\le h$，写
$$
                 \nu_i^\ell=\sum_j\ell_j \nu_{ij}.
$$
对于任意单位轴 $a$ 满足 $a\cdot T>0$，有
$$
 \boxed{\qquad
         (a\cdot T)\,\nu_i^\ell(F)
            \le \mu[(a\cdot s_i)F]\le \mu F
       \quad\text{若 } F\ge0,\quad
                       a\cdot\partial_j F\ge0\ \ (\forall j).
        \qquad}                                                       \tag{3}
$$
这是 (2) 中所有被删项的正性。特别取 $F$ 任意只读 $a^\perp$ 上投影的非负测试，按连续逼近得到相应的测度支配。也允许在这些投影之后取任意随机核。给定其余读数后，沿着 $a$ 的每处非减事件同样适用 (3)，不要求 $\mu$ 对全部坐标有格条件。

## 线性报告

给出报告 $O=C s+\xi$，$C=(C_{bi})$ 是实标量矩阵，$\xi$ 是独立非退化高斯，先取各方向独立同律。由 $\mu$ 生成时报告密度记为 $p$，由 $\nu_{ij}$ 按**相同通道**输入削弱自旋生成时，未归一密度记作 $p D_{ij}$。取 $C$ 非负，记
$$
        B_b^\ell=\sum_{i,j} C_{bi} D_{ij}\ell_j,\qquad
        H^\ell(O)=\mathbb E_\mu[\ell\cdot Y\mid O].
$$
$\ell\cdot Y$ 表 $\sum_i \ell_i Y\cdot s_i$。以下 $\mathbb E$ 仍按真实报告。用 $Y$ 方向的 (2) 及链式法则得到
$$
   \boxed{\quad
       \mathbb E[H^\ell \varphi(O)]
                =\mathbb E\sum_b B_b^\ell\,\partial_{O_b^Y}\varphi(O),
        \qquad
       \mathbb E B_b^\ell=(CK\ell)_b .
       \quad}                                                         \tag{4}
$$
特别同一份 $B^\ell$ 能用于 $T^\perp$ 内**每一个**方向。这里不用把 $D_{ij}$ 当作半正定阵。有限图上密度都是紧集内均值的高斯混合，所有似然比都至多指数线性增长。按 (3)，若 $\sum_i C_{bi}\le1$，则任意 $a\cdot T>0$，
$$
 \boxed{\quad
       \mathbb E[B_b^\ell\mid \Pi_{a^\perp} O]
                        \le 1/(a\cdot T).
       \quad}                                                         \tag{5}
$$
还可把 $B_b^\ell$ 乘上一个关于报告的非负测试，若它在各 $O_j^a$ 上不减，(5) 右侧相应乘上该测试的条件均值。给定报告的 $a^\perp$ 部分时，先在 (3) 中乘任意该部分非负函数，再把噪声平均即可。

如取逐点独立标准噪声且 $C_{bi}=\sqrt{t_i}\mathbf1_{b=i}$，$D_{ij}$ 的表达式和[有场带权路 (1)](../../../ising-to-o-n/work/longitudinal-zero/score.md#标记路)略有差别。对每条已给的路，那里相对于后验原场按 $r_v$ 缩放，报告保留常数 $-t_v/2$。此处用 $-t_v r_v^2/2$，故正好把该文的路径衰减因子补回。这里的 $D_{ij}$ 不能直接使用该文衰减的平均上界。

## 在实际柱上

用[同轴场的选样 (1)](side.md#实际柱与强场的截断)及同一页 $\Xi_\tau$ 的高斯切口。此时 $C$ 在同一柱线上相邻两层的系数为 $1-u,u$，每行和为一。把 (4) 的 $B_b^\ell$ 记为 $B^\ell_{\tau,b}$。这是本页独立定义的似然，不是[径向速度的切口投影](side.md#只读一道高斯切口)中那个条件均值。留住相同的两侧 $\ell=L,R$ 和任意相同的固定比例内带，都有
$$
 \boxed{\quad
    \int\sum_b\mathbb E B^\ell_{\tau,b}\,d\tau
              \le C n^3 (\log(2n)/n)^{2\theta},\qquad
    \int\sum_b\mathbb E[(B^\ell_{\tau,b})^2]\,d\tau
              \ge c n^3/\log^2(2n).
    \quad}                                                           \tag{6}
$$
第一式直接用 $K\ell\le Kh$ 及磁化上盖。第二式在 $\ell=L$ 时，把[右端预测及其梯度](side.md#只读一道高斯切口) $Q_\tau$ 直接代入 (4)，得
$$
             \Gamma\le \int\sum_b\mathbb E
                   [B^\ell_{\tau,b}\,\partial_{\Xi_{\tau,b}^Y} Q_\tau]\,
                          \frac{d\tau}{|I_*|},
               \qquad
             \int\mathbb E|\nabla Q_\tau|^2 d\tau\le Cn ,
$$
其中 $I_*$ 是所取切口时间的并，长度 $\asymp n$。由 Cauchy 即得，右端同理。式 (6) 第二项仍可只计 $B^\ell_{\tau,b}>n^\eta$ 的部分，任取固定 $0<\eta<2\theta$。由 (5)，只要预先删去任何一根与端场夹角余弦有正下界的共同轴，这种大的后验值就全部消失。

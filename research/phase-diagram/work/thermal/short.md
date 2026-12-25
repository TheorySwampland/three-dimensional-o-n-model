# 慢变场对较短尺度频带的响应

沿用[平滑频带](packet.md)的三维模型，$N\ge2$，有序紧区间 $J$，$R=h^{-1/2}$，各 $X_n$ 对当前均值中心化，$n\le R$ 是二次幂。设 $E_n=\mu_H X_n/V$，实际场微分用[场波的约定](motion.md#单位长度给出的微分)。以下推导待复核。

## 结论

在 $R|q_i|$ 有任一固定上界时，任取 $j\ge1,\epsilon>0$，
$$
                 |(E_n)_j|\le C_{j,\epsilon}\sqrt n\,R^{-2+\epsilon}.
                                                                    \tag{1}
$$
因此在估计均值长度平方对场的变化时，较短频带的总费用为
$$
       \left|\sum_{n<l}\sqrt n\,(E_n)_j\right|
                   \le C_{j,\epsilon} l R^{-2+\epsilon}.             \tag{2}
$$
$E_n$ 的任意固定阶温度导数也有同样的界，常数可再依赖阶数。

## 指定首枚频带

暂不作温度微分。在[变场累积量](velocity.md)中把 $U$ 换成 $X_n$。设表 $\mathcal I$ 包含指定的一份 $X_n$，其余任意 $X_m$，记 $F_{\mathcal I}=V^{-1}\kappa(\mathcal I)$，$C_{\mathcal I}$ 为 $V^{-r/2}$ 归一，$d_r=3(r-2)/2$，其余记号不动。固定小的 $\delta>0$，允许 $R|q_i|\le c R^\delta$。对任一固定阶数只在
$$
                    R\ge R_n=C_* n^{1/(1-\delta)}                    \tag{3}
$$
应用以下递推。$C_*$ 足够大，可依赖固定场波及累积量阶数。此时在所有场导数中，指定的 $X_n$ 里显式中心的导数均为零，确实其乘子 $A_n$ 只读距零至少 $1/(2n)$ 的频率，任何固定数目的已用动量之和都严格落在其内。在取一枚大块 $H_l^\circ$ 时只增加两枚至多 $2/l$ 的频率，$l\ge R^{1-\delta}/2$，同样如此。

未加单腿时 $C_{\mathcal I}$ 的各阶场导数至多 $C_\epsilon R^\epsilon$，表长一时仅对 $j\ge1$ 使用，由[第一轮均值 (1)](packet.md#光滑截断与主要估计)和[频带矩 (3)](packet.md#频带的矩)。按[第一轮单腿递推 (3)](velocity.md#加一枚或两枚自旋)增加一枚或两枚单腿时，分别至多付 $C_\epsilon R^{1/2+\epsilon},C_\epsilon R^{1+\epsilon}$。正如所引证明，递推中微分显式中心只需删去非指定的 $X$，因此两枚单腿的估计不会遇到删去最后一枚的情形。分拆成两组时，另一组的单腿用纯 $X$ 的界。故[大块及场微分 (4) 至 (7)](velocity.md#取出一份大块)的第一轮完全保留，(5) 现要求**非指定**的位置上有一份 $m\ge R^{1-\delta}$。

## 保留起点的大小

取 $\tfrac12<b<1-7\delta/2$。对 $R\ge R_n$，$r\ge3,\ j\ge0$ 或 $r=2,\ j\ge1$，
$$
             R^{-d_r}|(F_{\mathcal I})_j|\le C_\epsilon R^\epsilon(R_n/R)^b.            \tag{4}
$$
给出起点有变化时的论证。在非指定位置上有大块可取出时，[大块界 (5)](velocity.md#取出一份大块)直接足够。否则对 $r\ge3$ 仍从阶数加一的和提高指数。若该处已有 $(R_n/R)^{b_0}$，则和项乘 $O(R^{-\delta/2})$ 后可取到 $(R_n/R)^{b_1}$，其中 $b_1\le b$ 且 $b_1\le b_0+\delta/3$。按[微分方程 (1)](motion.md#单位长度给出的微分)在不改变 $R_n$ 下积分，右侧增长指数对应 $d_r>b_1$。初值在 $R_n$ 时只要求任意小幂的界，若从最大的非指定块长所对应的更大 $R_0$ 起步，则有大块估计。由此得到同阶的界。这里及下文可先允许 $R^\epsilon$ 损失；为在 $R=R_n$ 处也不丢失，可保留这个损失到最后，实际用的是
$$
         R^{-d_r}|(F_{\mathcal I})_j|
                      \le C_\epsilon R^\epsilon (R_n/R)^b .
                                                                    \tag{5}
$$
从 $b_0=0$ 经过有限次得到 (5)，损失不要求吸收到 $(R_n/R)^b$ 中。

$r=2$ 时同一场微分界已由 $r=3$ 得到，按[频率小的时候减去零频](motion.md#频率小的时候减去零频)传到 $j\ge1$。$j=0$ 时单独按 $h$ 积分。对于 $m<R_n$，直接用均匀的矩界；对于 $m\ge R_n$，从 $R=m$ 的大块估计积分，得到
$$
       |F_{X_n,X_m}|\le C_\epsilon R^\epsilon
                                      \min(1,(R_n/m)^b).
                                                                    \tag{6}
$$
以上 $R_n$ 的常数只在有限次递推所需的阶数和频率中取大。若所引用的量要求更大的频率范围，只需从一开始对所有有限个选择共同放大 $C_*$。

## 回到单个指定读数

取 $l$ 为不超过 $R^{1-\delta}$ 的最大二次幂。按[单枚能量的场微分](velocity.md#第二轮所需的能量起始界)用 (5)、(6)，得到
$$
 \begin{aligned}
       |(\mathcal V E_n)_j|
            &\le C_\epsilon h R^\epsilon\left[
                 R^{5/2} l^{-3}
                 +\sum_{m<l}\sqrt m\,\min(1,(R_n/m)^b)\right]\\
            &\le C'_\epsilon h R^\epsilon\sqrt{R_n}.
 \end{aligned}                                                      \tag{7}
$$
第一项取 $\delta<1/6$，第二项用 $b>1/2$。在 $R=R_n$ 处，由[第一轮均值](packet.md#光滑截断与主要估计)，$j\ge1$ 的 $(E_n)_j$ 至多 $C_\epsilon R_n^{-3/2+\epsilon}$，正好足以使用目标指数任意接近二的[场微分传递](motion.md#频率小的时候减去零频)，将固定乘子 $\sqrt{R_n}$ 一路保留即可。若 $n\le R\le R_n$，第一轮均值本身已足够。给定 (1) 的允许损失后，把 $\delta$ 选小使 $\sqrt{R_n/n}\le C_\delta R^\epsilon$，各处预先缩小损失，便得 (1)。

对任意 $k\ge1$，$D=\partial_\beta$，因当前均值的显式微分只留下中心化单腿，
$$
                       D^k E_n=D^{k-1}F_{U,X_n}.
$$
因此由[任意阶变温 (4)](smoothness.md#为什么保留当前中心)，$|(D^k E_n)_j|\le C_{k,j,\epsilon}R^{-3/2+\epsilon}$，$j\ge1$。用 (1) 及这份任意高阶的粗界在温度上作高阶插值，即得 (1) 带任意固定温度微分的版本。

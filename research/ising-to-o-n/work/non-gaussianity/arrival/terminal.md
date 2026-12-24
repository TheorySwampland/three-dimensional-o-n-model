# 在最后一批法向距离上合并两份报告

**研究推导，待复核。** 在[开关两端的额外报告](../positive/endpoint.md)里，若法向距离 $X=hR$ 介于一和 $h^{-1/1000}$ 之间，未来窗**不用再缩小一个正幂**。将原实际历史切去靠近目标的一段，把这段内的所有逐点满剂量报告和未来窗的额外报告放在同一次[二次变差估计](bracket.md)里。使用真实反射的过去于是能退后一个正幂。低频平均只在最终样本上整体去掉，不对稀疏表付一次费用。

## 设定与结论

使用三维最近邻零场球面 $N=3,4$、周期磁化率端点 $\beta_*$ 的[开关先验](../cascade/switch.md#两个相反方向的开关)，开关 $H=P$ 或 $Q$。先送热力学极限。取二荷纪录及实际报告参数
$$
 \begin{gathered}
   b=b_R,\quad b_s\lesssim b(R/s)^\rho\quad (1\le s\le R),
   \quad \rho=1+\eta,\quad 0<\eta<10^{-6},\quad
                    Y=R^3 b^2,\\
       h=1/n,\qquad X=hR,\qquad
                        1\le X\le n^{1/1000}.
 \end{gathered}
$$

实际报告逐面向前，各点累计精度不超过 $1/Y$。给出至任一目标面以前的历史 $\mathcal Y$，可以包括目标面。取目标面上至多 $C n^2$ 个中心，切向彼此相距至少 $cX$，位置在[实际测量盒的加厚](../cascade/response.md#设置)内。以 $0\le\delta<1/20$ 置
$$
     r=X n^{-\delta},\qquad B=b n^{(1+\delta)\rho},\qquad
              A_i=q_{p_i}/B .
$$
$p_i$ 是支在各中心半径 $c' r$ 内的格点窗，$c'$ 为足够小的固定数，总绝对权至多一，高度至多 $C(1\vee r)^{-3}$，符号不限。给出 $V=\sqrt t A+G$，$G$ 为独立标准高斯向量，$0<t\le n^{-1+10^{-5}}$。则
$$
   \boxed{\quad
        \mathbb E_\nu\left[
         \big(\mathbb E[H\mid\mathcal Y,V]-\mathbb E[H\mid\mathcal Y]\big)^2
                            \right]\lesssim n^{-0.00008}.
        \quad}                                                     \tag{1}
$$
本页的 $n$ 只表法向距离比例的倒数，$R=nX$。证明对 $n$ 充分大进行。

## 退回较早的整面

记 $D=\lceil X n^{0.001}\rceil$，取在目标面以前 $D$ 层的整面 $\Pi$，$\mathcal P$ 为这张面及其后方全部真自旋。过去指第一坐标较小的一侧。历史截在 $\Pi$ 及以前，记为 $\mathcal Y_0$。即使实际历史已经停在更早处，也使用 $\Pi$。磁窗与 $\Pi$ 相距正比 $R$，故给定 $\mathcal P$ 后前方读数的条件律仍是零场的，$(\mathcal Y_0,H)$ 不再提供额外信息。

设 $U_i$ 是 $A_i$ 截到 $[-n^{0.00001},n^{0.00001}]$ 的结果。取切向坐标 $z$ 为第二或第三坐标，分别作分解
$$
    U_i=T_i+W_i,\qquad
    W_i=\sum_{j=-l}^l\psi_l(j)\tau_{jd e_z}U_i,\qquad
      l=\lfloor n^{0.0005}\rfloor,\quad d=2\lceil 4X\rceil.
$$
使用[一维消矩平均](../positive/overlap.md#确定方向)，保持低于固定 $k$ 次多项式，权总绝对量有界、高度至多 $C_k/l$。$k$ 可按所需固定概率误差选择。注意 $dl/D\lesssim n^{-0.0005}$。

按[平面稀疏子表的初始尾界](../positive/endpoint.md#给定早期报告以后的初始尾界)，以下给出所用参数和一处区别。称 $I$ 可用，若在选定的 $z$ 方向上任意两中心的坐标差的绝对值至少 $5D$，且
$$
                   |I|=K=\lceil n^{0.2}\rceil .
$$
两种坐标下的全部候选至多 $2(C n^2)^K$。对于每个非空子表 $J\subset I$，
$$
      \mathbb E_\nu\left|
             \mathbb E_\nu\left[\prod_{i\in J} T_i
                                 \ \middle|\ \mathcal Y_0,H\right]\right|
              \le C\left(C_k n^{0.00001}(dl/D)^k\right)^{|J|}.
$$
确实在零场给出 $\mathcal P$ 作反射平方，上下两侧各枚投影到 $x_1+z$ 以后相互至少隔 $2D$，每枚都可[独自消矩](../positive/highpass.md#对分离的插入同时消矩)。再用开关先验密度的二阶界及条件 Jensen。对同大小的互异 $J$ 只付 $2(Cn^2)^{|J|}$，取 $k$ 充分大后，除去概率 $O_P(n^{-P})$ 的 $(\mathcal Y_0,H)$，所有这些绝对条件矩之和至多一。这里及下文 $P$ 是任意预定的大常数，不指开关。

在保留的历史上，对 $|s|\le c_k n^{-0.00001}$ 逐项使用
$e^{sT_i}\le e^{C_k s^2 n^{0.00002}}(1+s T_i)$，展开括号即得
$$
      \mathbb E_\nu\left[e^{s\sum_{i\in I}T_i}
                                  \mid\mathcal Y_0,H\right]
                             \le 2e^{C_k K s^2 n^{0.00002}} .
$$
取 $u=n^{-0.0001}$，$s=\pm c'_k u n^{-0.00002}$。对
$$
        E_I=\left\{\left|\sum_{i\in I} T_i\right|>K u\right\}
$$
同时有 $\Pr(E_I\mid\mathcal Y_0,H)\le4e^{-c_k K n^{-0.00022}}$。这里**只检验 $T_i$**，没有加入同一位置的 $W_i$。

## 短段全部格点与额外报告

将 $\Pi$ 以后的实际数据放大为固定精度 $1/Y$ 的逐点高斯报告，覆盖所读过的整段薄层 $D_*$。这个放大在 $\mathcal Y_0$ 已经给定时仍可按[确定剂量模拟](../cascade/leakage.md#用确定报告控制可预测时钟)实现。记满剂量报告为 $U^*$，使用的额外种子与其它资料独立。它和 $V$ 构成一次合并报告。

用[共同二次变差 (3)](bracket.md#结论)取参数
$$
       n'=n^{1.004},\quad a'=0.005,\quad b'=0.17,\qquad
             t'=(n')^{-1+a'}=n^{-0.99898}.
$$
取该处的初始历史为 $(\mathcal Y_0,H)$，取信号为
$$
           (q_j/\sqrt{Yt'}:j\in D_*)\ \oplus\,
                        (\sqrt{t/t'} A_i:i\text{ 为目标中心}).
$$
核对条件如下。

* $R\le n^{1.001}$，$|D_*|\lesssim R^2 D\lesssim n^{2.004}$，坐标数至多 $C(n')^2$。由 $b R^\rho\gtrsim1$，$Y\gtrsim R^{1-2\eta}$，故 $Y t'\gtrsim1$。又 $t\le t'$。每个坐标均有一致的固定高矩界。
* 对薄层绝对权总量，按[正权的高矩](../positive/distant.md#未投影的加权和)及薄层内逐行求和，有
$$
       \left\|\sum_{D_*}q_j/\sqrt{Yt'}\right\|_p
          \lesssim_{p,\epsilon} (t')^{-1/2} R^{3/2}
                                   (D/R)^{1-\eta-\epsilon}
          \lesssim_p n'.
$$
具体将区域放大为厚度 $D$ 的整段，每一行的二荷和至多 $C_\epsilon Y(D/R)^{1-2\eta-2\epsilon}$，乘点数 $O(R^2D)$ 后开方。可取 $\epsilon=10^{-5}$，因为 $D/R\lesssim n^{-0.999}$。目标各窗的绝对权总量按[整面估计 (2)](../reconnect/array.md#窗口总量)亦有 $O_{p,\zeta}((n')^{1+\zeta})$ 高矩范数。
* 既给定开关又只给定早期实际报告时，逐点正倾斜后的振幅仍正关联。远处和近处的信号允许使用相同的振幅点。
* 全族大小至多 $\exp((n')^{1.22 b'})$，每一份保留的初始概率小于 $\exp(-(n')^{b'})$。这是因为 $1.004\cdot 0.17<0.19978$ 且 $1.004\cdot1.22\cdot0.17>0.2$。在不保留的初始历史上取空表。

于是，给定 $(\mathcal Y_0,H,U^*,V)$ 以后，最大条件概率的期望为 $O_P(n^{-P})$，这个结论在初始去除的历史上用上界一即可。由模拟和条件 Jensen，同样的上界成立于只给 $(\mathcal Y,H,V)$ 时。这里对每个所需的 $P$ 先固定相应的消矩阶。

## 端点的选择

原图上的 $A_i$ 具有一致的任意固定阶矩。由[截幅窗的平移平均](../positive/endpoint.md#给定早期报告以后的初始尾界)中的正关联包络，对任意固定 $p\ge2$，
$$
       \max_{i,z}\|W_i\|_{p,\nu}\lesssim_{p,k} l^{-1/2}.
$$
这里相邻平移的间隔用 $d\ge 4X$，对不同平移的两份绝对权线性量有 $C(1+|j-j'|)^{-2\rho}$ 的协方差上界，原点均值的截幅误差为任意负幂。于是先选足够高的矩阶，对至多 $2 C n^2$ 项求最大，再用条件 Jensen。除去概率 $O_P(n^{-P})$，给定 $(\mathcal Y,H,V)$ 后 $\max_{i,z}(|W_i|+|A_i-U_i|)$ 的预测至多 $u$。因为 $l^{-1/2}\lesssim n^{-0.00025}$，这里不必为 $W_i$ 作指数尾估计。

同时令所有 $E_I$ 的后验概率都不超过 $n^{-10}$，由上节提高 $P$ 后仍只损失 $O_P(n^{-P})$。此时任一可用 $I$ 都满足
$$
       \left|K^{-1}\sum_{i\in I}
                  \mathbb E[A_i\mid\mathcal Y,H,V]\right|\le 3u .
$$
若有超过 $n^{1/2}$ 枚坐标的后验均值绝对值大于 $4u$，先取同号的一半。由间距条件，在某一切向坐标上至少占据 $c n^{1/4}$ 个长度 $X$ 的区间。每次选一个中心，删去该坐标距离在 $6D$ 以内的全部区间，只损失 $O(n^{0.001})$ 个区间，故必能取出 $K$ 枚，矛盾。

应用[两端凸性 (2)](../positive/endpoint.md#一份端点估计)。由实际后验正关联及预测鞅的协变差非负，
$$
    \mathbb E_\nu\operatorname{Cov}\left(H,\sum_i\bar A_i
                               \ \middle|\ \mathcal Y\right)
                    \le C n^2 b/B\le Cn
$$
其中 $\bar A_i=q_{|p_i|}/B$，用了[开关初值](../cascade/switch.md#两个相反方向的开关)。而 $\|\max_i(|A_i|+|\bar A_i|)\|_4\lesssim n^{0.00001}$。所以 (1) 左侧至多
$$
      C t u n + C t n^{0.00002}
                  \left(n^{1/2}+n^2 O_P(n^{-P/2})\right).
$$
取 $P$ 足够大即证 (1)。

这里用满剂量只为去掉最后一小段的历史，当 $X$ 大到不能满足合并报告的点数、单点量和总量三个条件时，没有得出相同估计。

# 用趋零精度的厚壳构造低观测方差的读数

沿用[有限镜面窗口](../mirror/window.md)的三维临界 XY 自由态。$U=Z_R(w)$ 为固定非负光滑正时间窗，$P$ 为给定全部过去真自旋的条件期望。下文以**原始自旋**为信号，$b$ 是每个实分量的精度。无需高斯极限或单尺度增长假设。

固定 $\delta,\eta>0$，取 $0<b=b_R\le1$ 且 $bR/\log R\to\infty$。有固定 $B,M,C<\infty$，存在有界的真自旋函数 $V=V_R$，支在
$$
      D=\{-\delta R\le x_1\le0,\ |x'|_\infty\le M R\},\qquad
      |V|\le B,\qquad \|V-PU\|_2\le\eta .
$$
令 $S=(s_x)_{x\in D}$，$Y_b=\sqrt b\,S+Z$，其中 $Z$ 是独立标准实高斯。则
$$
 \boxed{\quad
    \mathbb E\big|V-\mathbb E[V\mid Y_b]\big|^2
                  \le C\left(\frac{\log R}{bR}\right)^2 .
         \quad}                                                     \tag{1}
$$
这个小量是对同一个真自旋函数 $V$ 的恢复误差。$\eta$ 可固定得任意小，未计入 (1) 的右端。允许 $V$ 随目标精度 $b$ 而变。若 $b$ 为固定充分大的常数，则直接用[界面高斯平滑](../mirror/gradient.md)还可去掉对数。此处的用途是 $b$ 随 $R$ 趋零。

## 多个互不相交的壳

取小的 $a<\min(1,\delta)/10$，$k=\lfloor 3aR\rfloor$，$L=\lfloor aR\rfloor$。$D_i$ 以 $(-k,0,0)$ 为中心，时间半径 $i$，横向半径 $\lfloor M_0 R\rfloor+i$，$0\le i\le L$。记 $\mathcal F_i=\sigma(s_x:x\in D_i)$，$M_i=\mathbb E[U\mid\mathcal F_i]$。由[窗口估计 (1)](../mirror/window.md)，可先选 $a$ 小、$M_0$ 大，使
$$
                   \|PU-M_i\|_2\le\eta/4
                \quad(0\le i\le L).                                 \tag{2}
$$

令 $h=\lceil K\log R/b\rceil$，$n=\lfloor L/h\rfloor$，$K$ 为固定大常数。取 $i=0,h,\dots,(n-1)h$，在 $D_{i+h}\setminus D_i$ 中使用 $Y_b$ 相应的坐标 $Y^{(i)}$，写
$$
       T_i=\mathbb E[U\mid Y^{(i)}],\qquad
       T_i'=\mathbb E[U\mid Y^{(i)},\mathcal F_i].
$$
由[带噪路径的互信息上界 (1)](../../continuity/noisy-path.md)，
$$
       I(s_{\operatorname{supp}w_R};s_{D_i}\mid Y^{(i)})
                          \le C R^6 e^{-c b h}.
$$
从内盒到源的每条路必穿过壳中至少 $h$ 个内部格点。可先在包含这些集合的充分大自由盒应用，再按该文有限窗的极限步骤传到自由态。因 $\|U\|_\infty\le C R^{3/2}$，对条件分布用 Pinsker 并取平均，得到 $\|T_i'-T_i\|_2\le R^{-10}$，只须选 $K$ 足够大。

给定 $\mathcal F_{i+h}$ 后记录不再提供额外信息，所以 $\|T_i\|_2\le\|M_{i+h}\|_2$。又 $\mathbb E[T_i'\mid\mathcal F_i]=M_i$。用 $\|U\|_2\le C_w$ 得
$$
    \|T_i-M_i\|_2^2
       \le\|M_{i+h}\|_2^2-\|M_i\|_2^2+C_w R^{-10},
       \qquad\sum_i\|T_i-M_i\|_2^2\le C_w'.                          \tag{3}
$$

## 消去独立观测噪声

写 $\pi_B$ 为到半径 $B$ 闭圆盘的最近点投影，令
$$
        W=\frac1n\sum_i\pi_B T_i,\qquad V=\mathbb E[W\mid S].
$$
$W$ 是 $Y_b$ 的函数。由[复 Wick 界](../../sector/matching.md)得 $\|U\|_4\le C_w$，从而 $\|T_i-\pi_B T_i\|_2\le C_w^2/B$。由 (2)、(3) 和 Cauchy–Schwarz，
$$
      \|W-PU\|_2\le \eta/4+C_w^2/B+C_w''/\sqrt n .
$$
取 $B$ 固定充分大，因 $n\to\infty$，右侧至多 $\eta$。给定所有格点自旋再平均独立噪声，所得正是 $V$，故也有 $\|V-PU\|_2\le\eta$。

各壳所用的噪声给定 $S$ 后独立。每一项的条件方差可用与 $\pi_B M_i$ 的均方差控制。因此
$$
 \mathbb E|W-V|^2
       = n^{-2}\sum_i\mathbb E\operatorname{Var}(\pi_B T_i\mid S)
       \le n^{-2}\sum_i\|T_i-M_i\|_2^2
       \le C_w' n^{-2}.
$$
以 $W$ 作为给定报告后对 $V$ 的一个预测，得到 (1)。同一构造在全欧氏空间给出光滑延拓。对 $V(s)=\mathbb E_Z W(\sqrt b\,s+Z)$ 用[高斯平移的 Hermite 不等式](../mirror/gradient.md#高斯平滑与各阶导数)，还得到
$$
         \mathbb E\|D^m V(S)\|_{\rm HS}^2
             \le C m!\, b^m \left(\frac{\log R}{bR}\right)^2
                    \qquad(m\ge1).
$$

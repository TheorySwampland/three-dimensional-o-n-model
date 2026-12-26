# 逐点停报给出无平方和代价的反平均值界

**研究推导，待复核。** 对任意固定有限 $N\ge2$ 的零场铁磁球面图，允许不齐半径与边强。给一条实轴 $X$，保留实际半径，记 $G(u,v)=\langle X_u X_v\rangle$。$w,y$ 为非负磁窗，$E$ 为顶点集，可与两窗相交。给任意权 $d_i\ge0$，写
$$
     r_i=G(w,i),\quad l_i=G(y,i),\quad A_{ij}=G(i,j)\quad(i,j\in E),
      \qquad D=\operatorname{diag}(d_i).
$$
有绝对常数 $c>0$ 使
$$
 \boxed{\quad
   G(w,y)\ \ge\ c\sum_i d_i r_i l_i
      \min\left\{\frac{r_i}{(ADr)_i},\frac{l_i}{(ADl)_i}\right\}
   \ \ge\ \frac c2\,\frac{(r^\top D l)^2}{r^\top D A D l}.
       \quad}                                                        \tag{1}
$$
只在 $d_i r_i l_i>0$ 的地方求和。没有这种点时右侧取零。这是[圆周双副本开迹的用途](../interior/trial.md#一条相反方向的平均值不等式)在一般分量的替代。相较于[两层增边](average.md)，即使 $\|A\|_{\rm HS}$ 远大于磁化率也保留原量级。

例如 $l_i>0$ 时，取 $d_i=1/l_i$，即得
$$
      G(w,y)\ \ge\ \frac c2\,
         \frac{(\sum_i r_i)^2}{\sum_i (r_i/l_i)\sum_j A_{ij}} .
                                                                    \tag{2}
$$
所以只需 $l_i\ge a$ 及 $\sum_j A_{ij}\le C |E|a$ 于 $E$，就有 $G(w,y)\gtrsim_C |E|^{-1}\sum_i G(w,i)$。这里不要求 $l_i$ 有上界，$w$ 处的响应可以任意小。

## 三阶界

取正交的另一轴 $Y$，允许 $X$ 轴有任意实场 $h_i$ 和权 $\exp(-a_i X_i^2/2)$，$a_i\ge0$。写
$$
     C(u,v)=\operatorname{Cov}(X_u,X_v),\qquad
     K(u,v)=\langle Y_uY_v\rangle .
$$
此段及下段均在实际加权后的律中计算。对非负窗 $u,v$ 有
$$
    |C(u,v)|\le K(u,v),\qquad
    |\partial_{h_j} C(u,v)|^2\le32 K(u,v)K(u,j)K(v,j).
                                                                    \tag{3}
$$
第一条是[空轴比较](../../continuity/last-axis.md#锥方向的实-rayleigh-比较)。同一实锥逼近允许在三个方向 $-\mathrm i Y_u+\sigma X_u$、$-\mathrm i Y_v+\tau X_v$、$-\mathrm i Y_j+\delta X_j$ 上用[三阶判别式 (4)](../slow/array.md#实稳定多项式的一项微分界)，各符号独立取 $\pm1$。任意两方向的负二阶对数导数是 $K(u,v)-\sigma\tau C(u,v)$ 或轮换式，因 $Y$ 奇次项为零。逐对用 $2K$ 作上界，对三阶对数导数乘 $\sigma\tau\delta$ 平均即得第二条。这对重复点也成立。

## 两端的预测内积

从零场出发，以标准独立实布朗噪声为底，给每个 $i\in E$ 读
$$
              dL_i(t)=\sqrt{\lambda_i(t)} X_i\,dt+dB_i(t).
$$
每点从速率 $d_i$ 开始，下述停时 $\tau_i$ 到达后永久关闭。零贡献点开始即关闭。记已读数为 $\mathcal F_t$。这可按每次关闭前的常速率逐段构造，每次删掉所有同时触线的点。给定记录的自旋后验恰多了实场 $h_i=\int\sqrt{\lambda_i}\,dL_i$ 和负平方项 $a_i=\int\lambda_i\,dt$。从[逐点高斯观测](../../continuity/last-axis.md#同时记录所有正交坐标)，对后验中的 $m_t(u)=\mathbb E[X_u\mid\mathcal F_t]$、$C_t,K_t$，用新息 $dW_j=dL_j-\sqrt{\lambda_j}m_t(j)dt$，有
$$
 \begin{aligned}
 dm_t(u)&=\sum_j\sqrt{\lambda_j} C_t(u,j)dW_j,\\
 d C_t(u,i)&=\sum_j\sqrt{\lambda_j}
          \partial_{h_j} C_t(u,i)dW_j
               -\sum_j\lambda_j C_t(u,j) C_t(i,j)dt .
 \end{aligned}                                                      \tag{4}
$$
$K_t$ 的每个元素都是非负鞅，初值为 $G$。初始 $C_0=G$。

令 $M=16$。在 $d_i r_i l_i>0$ 的位置，取
$$
       T_i=\eta\min\left\{\frac{r_i}{(ADr)_i},
                                    \frac{l_i}{(ADl)_i}\right\}
$$
其中绝对常数 $\eta>0$ 稍后取小。$\tau_i$ 是 $T_i$ 和下列任一条件首次出现时刻的最小值，
$$
       K_t(u,i)\ge M G(u,i)
         \quad\text{或}\quad C_t(u,i)\le G(u,i)/2,
                          \qquad u\in\{w,y\}.
$$
由于自旋有界，有限图中上述鞅在所用的有界时间上都可直接取期望。

先证每个点有概率至少一半能读到 $T_i$。两个 $K$ 上穿事件合计概率至多 $2/M$。将 $C_t(w,i)$ 停在 $\tau_i$，用 (4) 与 (3)，其有限变差部分的全变差均值和鞅部分的终值二阶矩分别至多为
$$
 \begin{aligned}
    M \int_0^{T_i}\sum_j d_j r_j\,\mathbb E K_t(i,j)\,dt
                      &= M T_i(ADr)_i\le M\eta r_i,\\
    32 M^2 r_i\int_0^{T_i}\sum_j d_j r_j\,\mathbb E K_t(i,j)\,dt
                      &\le 32M^2\eta r_i^2 .
 \end{aligned}                                                      \tag{5}
$$
第一行只要 $j$ 仍在报告就有 $|C_t(w,j)|\le Mr_j$。第二行同时用 $i,j$ 尚在报告，故两个 $K$ 因子都能截住。最后一个 $K_t(i,j)$ 非负，去掉全部停时指示后取期望恰为 $A_{ij}$，无需对整个核的涨落付费。将 $w,r$ 换成 $y,l$ 仍成立。若 $C$ 触线，至少一项的绝对值达到初值的四分之一。用 Markov 和二阶矩界，连同两个 $K$ 合计至多 $2/M+2(4M+512 M^2)\eta$，取 $\eta=10^{-6}$ 即小于一半。

取 $T=\max_i T_i$。由 (4) 及停报规则，两端的预测内积满足
$$
  \begin{aligned}
    2G(w,y)&\ge G(w,y)-\mathbb E C_T(w,y)
        =\mathbb E[m_T(w)m_T(y)]\\
       &=\sum_i d_i\,\mathbb E\int_0^{\tau_i} C_t(w,i)C_t(y,i)\,dt
         \ \ge\ \tfrac18\sum_i d_i r_i l_i T_i .
  \end{aligned}                                                      \tag{6}
$$
首步用 $C_T\ge-K_T$。以上证明 (1) 第一条。第二条先以两倒数之和的倒数替代最小值，再用 Cauchy 和 $A$ 的对称性。

## 在所有宽纪录上传递到格点

采用[点对恢复 (2)](pixel.md#量级)的三维零场端点、真实前缀和多项式批量。在任意宽纪录 $d$ 上，$E$ 为边长 $d$ 的盒，$y$ 距 $E$ 介于 $d$ 与 $C d$，两者距旧半空间至少 $C' d\log^{15}(2+R)$。$C'$ 取得充分大。则除该文的小概率外，有
$$
      \boxed{\qquad
           G_q(w,y)\ \gtrsim\ \frac1{|E|}\sum_{i\in E}G_q(w,i)
                              \qquad(w\ge0).
             \qquad}                                                \tag{7}
$$
$w$ 可事后任取，特别允许取实际活动端。由该文和[纪录增长 (1)](../twoplane/regular.md#结论)，$G_q(y,i)\gtrsim a_d$，$A_{ij}\lesssim a_d(d/(1+|i-j|_\infty))^\rho$，其中 $3/2<\rho<2$，$a_d$ 是原盒和除以 $d^3$。分壳得 $\sum_j A_{ij}\lesssim d^3a_d$，代入 (2) 即得。先在有限环面应用，再依所引次序取极限。不用 W，也不要求可积纪录。

(7) 已去掉[两层比较 (8)](average.md#内部格点盒)的幂损失。它要求被恢复的格点 $y$ 有一批能通到 $E$ 的腿。若 $y$ 正贴着旧半空间，仍须另证这点。

## 一维补块

若只剩一个实分量，即半径固定的铁磁 Ising，(1) 也成立。此时不需要停报，用同样的 $T_i$ 但取 $\eta=1/4$，只按钟期结束，即 $\lambda_i(t)=d_i\mathbf1_{t<T_i}$。后验的平方惩罚为常数，故
$$
                       0\le C_t(i,j)\le G(i,j).
$$
下界用铁磁 Ising 的正关联，上界用 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2) 在任意共同实背景下对 $j$ 点加相反的两小场，比较 $i$ 点磁化差，除以场差令它趋零。固定半径只把边强、场和腿权各乘相应的非负因子。该界对非负端窗同样成立。

于是 (4) 给 $0\le r_i-\mathbb E C_t(w,i)\le t(ADr)_i$，对 $y,l$ 同理。因 $0\le C_t(w,i)\le r_i$、$0\le C_t(y,i)\le l_i$，有
$$
   \mathbb E C_t(w,i) C_t(y,i)
       \ge r_i l_i-t[l_i(ADr)_i+r_i(ADl)_i]\ge r_i l_i/2
                                     \qquad(t\le T_i).
$$
(6) 第一项可用 $G(w,y)$，照旧积分即可。整个论证允许补块各点的半径由其它已给振幅决定。

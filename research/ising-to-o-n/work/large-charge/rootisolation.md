# 未偏置相遇的迹对数量与大重叠的唯一性

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，在自由磁化率阈值 $\beta_\chi$ 先固定几何参数作自由盒穷竭。取同一格点镜面 $x_1=0$ 的两份独立折叠真空，按[触面局部时间](../sector/residue/fold-moment.md)分配单纯形权。本文的概率和期望均不预先选根。用 $G$ 表点积二点函数，$g(n)=G(ne_1)$，$Q_r=[-r,r]^3\cap\mathbb Z^3$，记
$$
 \begin{gathered}
 X_n=\sum_{Q_n}G,\quad A_n=X_n/n^3,\quad D_n=n^3 A_n^2,\quad
 \mathcal B_n=\sum_{Q_n}G^2,\quad W_n=ne_1+Q_{\lfloor n/8\rfloor},\\
 Z_{pq}=\sum_{x\in W_n}L_p(x)\widetilde L_q(x),\qquad
 Z=\sum_{p,q} Z_{pq},\quad M=\max_{p,q}Z_{pq},\quad
 J=\#\{(p,q):Z_{pq}>0\}.
 \end{gathered}
$$
$p,q$ 分属第一、第二份触面迹，无交时最大值取零。$J$ 计在窗里有公共点的迹对，重访不重计，单纯形各坐标几乎处处为正。有限盒均关于镜面对称。假设 W 指按方差归一的磁场每一标度子列极限的四点都满足 Wick 分解。

## 计数界

在 W 下，沿**全部**尺度，
$$
 \boxed{\quad \limsup_{\rm box}\mathbb E J
      =o\left(H_n\right),\qquad H_n=\sum_{x\in W_n}g(2x_1)^2 .
       \quad}                                                       \tag{1}
$$
而 $\lim_{\rm box}\mathbb E Z=H_n$。特别地，若 $D_n$ 沿某列有界，则沿该列两份触面集合在深窗中相交的概率趋零。这里 $H_n\le C D_n$ 来自[位置比较](../infrared/scale.md)。不需假设荷二比值离零。

若还要求 $g(n)\ge\kappa A_n$，$\kappa>0$ 固定，则 $H_n\asymp_\kappa D_n$，且由[总重叠二矩 (1)](rootbubble.md)有
$$
 c_\kappa D_n/\mathcal B_n\le\liminf_{\rm box}\Pr\{J>0\}
           \le\limsup_{\rm box}\mathbb E J=o(D_n).
$$
即使只数**相交的迹对**，(1) 也比直接对每个公共点付常数的估计严格小阶。它没有给出与下界相匹配的衰减速度。

## 去掉根处的两个份额

在有限盒内，记 $b_x=G^{\rm box}(x,x')$，$x'$ 为镜像。对单份真空在 $x$ 按 $\Lambda_x$ 偏置并按份额选出 $P$，记为 $\mathbb E_{*,x}$。对任何固定 $1<s<2$，
$$
               \mathbb E_{*,x} L_P(x)^{-s}\le C_s .                \tag{2}
$$
事实上，对给定的边、方向和接合，设 $x$ 有 $k$ 个接合。先按每一个触面接合自己的坐标大小加权选择该接合，再忘掉所选接合在 $P$ 上的位置。给定选中接合及几何，所选单坐标 $U$ 的密度为 $k(k+1)t(1-t)^{k-1}$，$0<t<1$，这是 $k+1$ 个均匀单纯形坐标的大小偏置。$L_P(x)\ge U$，直接积分给 $\mathbb E U^{-s}\le C_s(k+1)^s$，对 $k\ge2$ 可用 $(1-t)^{k-1}\le e^{-(k-1)t}$。而根偏置后切开此标号接合并翻转通面段，由[标号插入及换向](../sector/residue/fold-moment.md)是物理源 $x-x'$ 的有向流。总副本数不变，$k$ 受 $x,x'$ 关联边重数之和控制。由[有源重数指数矩 (3)](shellpower.md)这些矩对所有有限自由盒、位置及距离一致有界，得到 (2)。

两份各自在 $x$ 选根后写 $\mathbb E_{**,x}$。有精确恒等式
$$
             \mathbb E J=\sum_{x\in W_n} b_x^2
                                \mathbb E_{**,x} Z_{PQ}^{-1}.      \tag{3}
$$
每个非零 $Z_{pq}$ 由它的各点贡献除以 $Z_{pq}$ 后求和恰好得到一。$Z_{PQ}\ge L_P(x)\widetilde L_Q(x)$，故由独立性和 (2)，任意 $t\ge1$ 有
$$
    \mathbb E_{**,x} Z_{PQ}^{-1}\le
       t^{-1}+C_s\Pr_{**,x}\{Z_{PQ}\le t\}^{1-1/s}.
$$
距窗边界超过 $2 n^{1/20}$ 时，[两份真实根相遇 (1)](rootpair.md)使最后的概率对每个固定 $t$ 在自由盒上极限下一致趋零。先送 $n\to\infty$ 再送 $t\to\infty$，即得内区对 (3) 的贡献为 $o(H_n)$。

边带只用 (2)。横向两坐标的边带相对代价为 $O(n^{-19/20})$。轴向上，$g(2x_1)$ 在窗内左端最大。[相对差分 (1)](relativegradient.md)给出从左端向内长 $c n/\log^2 n$ 的区间上各值均不少于最大值的固定比例。故两端宽 $2n^{1/20}$ 的层合计相对代价至多 $C n^{-19/20}\log^2 n$。这就证明 (1)，未把 $D_n$ 和 $H_n$ 预先视作等价。

## 不同迹对之间的乘积

无须 W，在所有尺度有
$$
 \boxed{\qquad
   \limsup_{\rm box}\mathbb E\!\sum_{(p,q)\ne(p',q')}
           Z_{pq} Z_{p'q'}\le C D_n^2,\qquad
   \limsup_{\rm box}\mathbb E[Z(Z-M)]\le C D_n^2 .
 \qquad}                                                          \tag{4}
$$
两对允许共用其中一条迹。这一估计把总重叠二矩中的 $D_n\mathcal B_n$ 损失全部限制在同一对上。

事实上，按[不同迹的双标号公式 (1)](../sector/residue/fold-moment.md)，对第一份中要求不同迹的两点，
$$
 \mathbb E \sum_{p\ne p'} L_p(x)L_{p'}(y)
   =\langle z_x z_y\bar z_{x'}\bar z_{y'}\rangle
   \le C A_n^2\qquad (x,y\in W_n).
$$
右侧用格点复 Wick 上界及所有跨面腿长至少 $n$。第二份不作限制，同文 (8) 给
$\mathbb E\widetilde\Lambda_x\widetilde\Lambda_y\le C(A_n^2+A_nG(x-y))$。
两式取自由盒上极限。由独立性相乘再求和，代价至多
$C n^3 A_n^2(n^3 A_n^2+A_n X_n)\le C' D_n^2$。换两份顺序即覆盖所有不同对。第二式用 $\sum Z_{pq}^2\le M Z$。

## 大重叠集中在一对迹的一个小盒中

假设 W，沿 $g(n)\ge\kappa A_n$ 且 $\rho_n=D_n/\mathcal B_n\to0$ 的列。按[最大重叠 (3)](rootbubble.md)取固定 $c_0>0$ 及事件 $E_n=\{Z\ge c_0\mathcal B_n\}$，使 $\Pr(E_n)\asymp\rho_n$ 在充分大的自由盒上成立。于是
$$
            \limsup_{\rm box}\mathbb E[Z-M\mid E_n]\le C D_n .      \tag{5}
$$
直接在 (4) 除以 $c_0\mathcal B_n\Pr(E_n)$ 即可。对任意正数 $\eta$，在 $E_n$ 上出现两对都达到 $\eta\mathcal B_n$ 的条件概率至多 $C\rho_n/\eta$，而 $M/Z\to1$ 依条件概率成立。

进一步，设 $1\le l\le n$，定义
$$
 M(l)=\max_{p,q,\ x\in W_n}
       \sum_{y\in W_n\cap(x+Q_l)} L_p(y)\widetilde L_q(y).
$$
则
$$
   \boxed{\quad
      \limsup_{\rm box}\mathbb E[Z-M(l)\mid E_n]
                              \le C D_n(n/l)^3 .
   \quad}                                                         \tag{6}
$$
写 $Z_x=\Lambda_x\widetilde\Lambda_x$。独立性及触面二点上界给
$$
 \begin{aligned}
 \limsup_{\rm box}\mathbb E
      \sum_{x,y\in W_n:\ |x-y|>l}Z_x Z_y
 &\le C D_n^2+C D_n\sum_{u\in Q_n:\ |u|>l} G(u)^2\\
 &\le C' D_n^2(n/l)^3 .
 \end{aligned}
$$
末步用 $G(u)\le g(l)\le C X_n/l^3$。逐样本按 $L_p(x)\widetilde L_q(x)$ 加权选择一个三元组 $(p,q,x)$，其小盒内同对重叠不超过 $M(l)$。未被计入的其余重叠来自不同迹对或远点。故 $Z(Z-M(l))$ 至多为 (4) 的不同对之和加上上述远点和。这证明 (6)。

例如 $l=\lceil n\rho_n^{1/6}\rceil$，在大重叠事件上仅取一对迹和一个相对边长趋零的盒，平均漏掉的量至多 $C\sqrt{\rho_n}\,\mathcal B_n$。因此 $M(l)/Z\to1$ 依条件概率成立。这与 (1) 描述不同的现象。前者定位大重叠事件的质量，后者计数所有发生接触的迹对。

## 只须对通常的第一份样本控制尾概率

再给[平方泡图判据 (4)](rootbubble.md)一个较弱的充分条件。固定该处的 $\kappa$。取固定 $0<\delta<1/3$，$t\ge1$，置
$$
        l_{n,t}=\lceil n t^{-\delta}\rceil,\qquad
        Y_{n,t}=t\,\Pr\{M(l_{n,t})\ge tD_n\mid\text{第一份真空及其全部配对、份额}\}.
$$
在 W 下，全尺度 $\mathcal B_n\lesssim D_n$ 等价于对每个固定 $\eta>0$，
$$
 \boxed{\quad
    \lim_{t\to\infty}\ \sup_{n:\ g(n)\ge\kappa A_n}
             \limsup_{\rm box}\Pr\{Y_{n,t}>\eta\}=0 .
 \quad}                                                           \tag{7}
$$
即便不控制第一份样本的例外集上的条件概率，只须例外集的概率一致趋零。第二份仍独立抽样，小盒中心允许事后选择。

正向由 $M(l_{n,t})\le Z$、总二矩及 Markov 得 $\limsup_{\rm box}\mathbb E Y_{n,t}\le C/t$。反向注意到
$$
 Y_{n,t}\le D_n^{-1}\mathbb E[Z\mid\text{第一份}]
            = D_n^{-1}\sum_{x\in W_n} b_x\Lambda_x,\qquad
 \limsup_{\rm box}\mathbb E Y_{n,t}^2\le C.
$$
二阶界将 $b_x b_y$ 用 $C A_n^2$ 代替后正是 (4) 的一次求和估计。因此 (7) 会使 $\limsup_{\rm box}\mathbb E Y_{n,t}$ 一致趋零。若比较失败，由[坏尺度选择](rootbubble.md)有上述合格列 $\rho_n\to0$。取 $t=c_0/(2\rho_n)$，则 $D_n(n/l_{n,t})^3/\mathcal B_n\lesssim\rho_n^{1-3\delta}\to0$。由 (6)，在 $E_n$ 上以条件概率趋一有 $M(l_{n,t})\ge tD_n$。从而 $\liminf_{\rm box}\mathbb E Y_{n,t}\gtrsim t\rho_n\gtrsim1$，矛盾。

(7) 尚未证明。计数的 $o(H_n)$ 没有给出 $o(1/t)$ 的尾，(5)–(6) 则表明在坏尺度上，若要排除 Markov 上界的饱和，可以只研究同一对迹在一个相对边长趋零的小盒内的集中。临界性进入 (1) 的根相遇与相对差分、以及 (5)–(7) 所用的最大重叠下界。(4) 只用有限格点折叠公式、复 Wick 上界和自由态位置比较。

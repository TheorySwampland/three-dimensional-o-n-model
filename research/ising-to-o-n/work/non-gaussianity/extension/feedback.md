# 净流的首达位置与两侧的 Bethe 系数

**研究推导，待复核。** 任意有限零场铁磁 XY 图，单位复自旋、独立 Haar 先验，边权 $\exp(2T_{xy}\operatorname{Re}(z_x\bar z_y))$，$T_{xy}\ge0$。顶点分成保留集 $D$ 与删除集 $S$。沿用[两次配对比较](../../large-charge/feedback.md)的记号，
$$
  G=\begin{pmatrix}F&C\\ C^{\mathsf T}&H\end{pmatrix},
                 \qquad B=G^D,\qquad A=G^S .
$$
$G$ 是全图点积核，$A,B$ 为两侧的自由核。本文将割边 $T_{ia}$ 换为两个端点分别归一化的系数，并在第二次配对时扣掉自由树上已有的一项。这个比较对一般图成立。若保留点之间无边，还可用一个谱半径条件给出所有实源的整体延拓，其常数达到树上的精确值。

## 结论

定义 $I_k(2t)=\int_0^{2\pi} e^{2t\cos\theta}\cos(k\theta)\,d\theta/(2\pi)$。割边 $e=ia$，$i\in D,a\in S$，单边点积为 $u_e=I_1(2T_e)/I_0(2T_e)$。在割的每个端点 $x$ 定义
$$
     b_x=1+\sum_{\substack{e\ni x\\ e\text{ 为割边}}}
                          \frac{u_e^2}{1-u_e^2},\qquad
     d_x=1-b_x^{-1}.
$$
写 $V,V'$ 为两个 $D\times S$ 矩阵，对割边取
$$
     V_{ia}=v_e=\frac{u_e}{(1-u_e^2)b_i},\qquad
     V'_{ia}=v'_e=\frac{u_e}{(1-u_e^2)b_a} ,
$$
非边处均为零。它们是只保留割边的树模型中两侧的线性预测系数，见末节。记 $\Delta=\operatorname{diag}_{i\in D}d_i$，
$$
        R_D=B+B V C^{\mathsf T}-F,\qquad R_S=B V H-C .
$$
则有以下逐项比较，
$$
 \boxed{\qquad
  B\Delta\le R_D\le B V C^{\mathsf T},\qquad
  0\le R_S\le (R_D-B\Delta)V'A .
 \qquad}                                                          \tag{1}
$$
特别地，当保留点之间无边时，
$$
 \boxed{\quad
 \rho(V' A V^{\mathsf T})\le1
 \ \Longrightarrow\
 \mathbb E|w^{\mathsf T}z_D-w^{\mathsf T}V z_S|^2
                    \le\sum_{i\in D} b_i^{-1} w_i^2
              \qquad(w\in\mathbb R^D).
 \quad}                                                          \tag{2}
$$
$\rho$ 表示谱半径。对于两部各为独立点集、$k$ 正则且各边有同一个单边点积 $u$ 的图，$k\ge2$，条件恰为 $(k-1)u\le1$，即每步不立即回头的路径增长率乘单边点积不超过一。

## 一个位点只付一次

对自由图的整电荷表 $q$ 写 $M(q)=\langle\prod_i z_i^{q_i}\rangle$，在表中以点名代单位电荷。若 $\sum q_i=1$，则
$$
             M(q-x)\le\sum_{a:q_a>0}G_{xa}M(q-a).                 \tag{3}
$$
右侧一个位置只出现一次，哪怕 $q_a$ 很大。

若 $q_x>0$，右侧本来就有左侧。否则从 $x$ 的指定负腿开始，按[指定端头的配对](../../large-charge/feedback.md#一个指定端头的配对)前进。**第一次到达 $q_a>0$ 的点就停下，不在该点抽取配对。** 停下前只见同号的额外外腿，所以可以一直沿箭头移动。固定原始箭头项时步数有限，必然停下。途中每个额外标签只多给 $\sqrt s\le1$ 的因子。到达 $a$ 后，当前负腿和一枚原有正腿的乘积为一，留下电荷 $q-a$，毋须选择其中一枚正腿再对选择求和。削弱图上的归一化 $M(q-a)$ 不超过原图值。提出此上界后，路径及配分比恰是只留 $a-x$ 时首次到达 $a$ 就停下的展开在所给路径上的权。单独展开 $M(a-x)$ 时到达 $a$ 也可直接约去互为共轭的两腿，故这些路径的权之和至多 $G_{xa}$。这证明 (3)。同时反号可处理指定正腿。

另一种证明在[认点 (1)](../coupling/identify.md)中给出，用双副本的差方向走到反号集合后反转。以下估计只需这两种证明共同给出的 (3)。

## 单边比值的两个差分

固定 $t>0$，暂记 $r_k=I_{k-1}(2t)/I_k(2t)$，$u=I_1(2t)/I_0(2t)$，
$\nabla r_k=r_{k+1}-r_k$。下文使用
$$
  \begin{split}
  r_k&\ge u+k(1/u-u) &&(k\in\mathbb Z),\\
  \tfrac12(\nabla r_k+\nabla r_{-k})&\le \nabla r_0=1/u-u
                                               &&(k\in\mathbb Z).
  \end{split}                                                     \tag{4}
$$

给出证明。整数序列 $I_k(2t)$ 是 $t^m/m!$、$m\ge0$ 与其反向列的卷积，严格对数凹性由两列 Toeplitz 矩阵二阶子式非负和 Cauchy–Binet 得到。具体地，对连续两行两列的子式，选择中间的两个相邻指标使两边的阶乘序列均在正指标区间，便有一个严格正项。故 $r_k$ 严格递增。分部积分给
$$
      r_k=k/t+1/r_{k+1},\qquad 0<\nabla r_k<1/t .
$$
这里的上界用 $1/r_{k+1}$ 严格递减。对 $t$ 求导，由 Bessel 积分和上述递推得到
$$
        \partial_t r_k=2+(2k-1)r_k/t-2r_k^2 .
$$
设 $a_k=r_{k+1}-2r_k+r_{k-1}$。对每个固定 $k$，小正 $t$ 时 $a_k>0$，这是因为
$r_k=k/t+t/(k+1)+O_k(t^3)$ 于 $k\ge0$，且 $r_{-k}=r_k-k/t$。若 $a_k$ 首次为零，则两相邻差同为 $l\in(0,1/t)$，上式给 $\partial_t a_k=4l(1/t-l)>0$，矛盾。于是严格离散凸，得到第一行。

再写 $s_k=r_k-k/(2t)$，它是偶列，二阶差仍为 $a_k$。有
$$
 \partial_t s_k=2+k^2/(2t^2)-s_k/t-2s_k^2 .
$$
对 $k\ge0$，$a_{k+1}-a_k=\nabla^3 s_{k-1}$ 在小正 $t$ 时严格负，仍用上述展开。若首次为零，对方程作三次差分。此时 $\nabla^3 (s^2)_{k-1}$ 等于
$$
        3 a_k \nabla s_{k+1} +3(\nabla s_{k-1})a_{k+1}.
$$
这由离散乘积法则即得。$\nabla s_j>0$ 于 $j\ge0$ 来自偶性和严格凸性。故上式在 $k\ge1$ 严格正，$k=0$ 时也严格正，因为 $\nabla s_{-1}=-\nabla s_0$ 且 $\nabla s_1>\nabla s_0$。所以 $\partial_t\nabla^3 s_{k-1}<0$，矛盾。由此 $a_k\le a_0$。再用 $\nabla r_k+\nabla r_{-k}=1/t+a_k$，得到 (4) 第二行。

对每条正强度割边用上标 $e$ 标明该比值，参数为 $t=T_e$。若点 $i\in D$ 的入射割边整数之和为 $p_i\ge1$，则
$$
       \sum_{e\ni i} v_e r^e_{n_e}\ge
                    d_i+p_i/b_i\ge1 .                             \tag{5}
$$
这正是 (4) 第一行，求和只遍历正强度割边。对 $a\in S$ 和 $v'_e$ 同样成立。

## 只在割上用净流

割边展开为 $\sum_{k\in\mathbb Z} I_k(2T_e)(z_a\bar z_i)^k$。对割上整数表 $n$ 写
$$
 b(n)=\prod_e I_{n_e}(2T_e),\qquad
 p_i=\sum_{e\ni i} n_e,\qquad q_a=\sum_{e\ni a} n_e,\qquad
 \sigma(n)=\sum_e n_e .
$$
全图配分除以两侧自由配分为
$$
        Z=\sum_{\sigma(n)=0} b(n) M_D(-p)M_S(q).
$$
各项除以 $Z$ 就是割上真空净流的概率。

固定 $x\in D$。在 $\sigma(n)=0$ 和 $\sigma(n)=1$ 上分别定义
$$
 \begin{aligned}
 D_y(n)={}&B_{xy}M_D(-p)
    +\sum_{e=ia} B_{xi}\,v_e r^e_{n_e}\,M_D(i-y-p)
    -M_D(x-y-p),\\
 E(n)={}&\sum_{e=ia} B_{xi}\,v_e r^e_{n_e}\,M_D(i-p)
    -M_D(x-p).
 \end{aligned}
$$
于是
$$
 \begin{aligned}
 Z R_D(x,y)&=\sum_{\sigma(n)=0} b(n) D_y(n) M_S(q),\\
 Z R_S(x,s)&=\sum_{\sigma(n)=1} b(n) E(n) M_S(q-s).
 \end{aligned}                                                     \tag{6}
$$
这两个式子由带 $v_e$ 的项中把实际净流写成 $n-\mathbf1_e$ 得到。特别 $b(n-\mathbf1_e)=b(n)r^e_{n_e}$。所有和都绝对收敛，可逐项移动指标。

对 $E$，在 $D$ 中对 $M_D(x-p)$ 使用 (3)。每个可能的终点 $i$ 都有 $p_i>0$，故 (5) 已足以支付这一位置，因此 $E\ge0$。对 $D_y$ 的末项同样使用 (3)。位置 $y$ 只需开头的 $B_{xy}M_D(-p)$ 支付，其他位置使用 (5)。故 $D_y\ge0$，而且可以留下和式中 $i=y$ 的所有项。这给出
$$
 R_D(x,y)\ge B_{xy}\sum_{a\in S}V_{ya} C_{ya}\ge B_{xy}d_y,
$$
因为 $C_{ya}\ge u_{ya}$ 由 Ginibre 单调性成立。$F\ge B$ 给出 $R_D$ 的上界。

## 同一条边上的补偿

在 (6) 的第二式对 $M_S(q-s)$ 作 (3)，再用 $S$ 侧的 (5)。对额外加入的 $q_a\le0$ 各项也有 $E(n)\ge0$，得到
$$
 Z R_S(x,s)\le
    \sum_{\sigma(n)=1}\sum_{e=ia}
         b(n) v'_e r^e_{n_e} E(n) A_{as} M_S(q-a).
$$
令 $m=n-\mathbf1_e$，则
$$
   D_i(m)-E(n)
    =B_{xi} M_D(-p(m))\big[1-v_e\nabla r^e_{m_e}\big] .
$$
事实上 $i-p(n)=-p(m)$，两式中的末项相同，只有一个割边比值变化。于是用 $b(n)r^e_{n_e}=b(m)$，恢复 (6) 中的第一式，得到
$$
        R_S\le (R_D V'-B Q)A,\qquad
        Q_{ia}=v'_e\left(1-v_e\mathbb E_{\rm vac}
                                             \nabla r^e_{m_e}\right).
                                                                    \tag{7}
$$
真空关于整体反号对称，故由 (4) 第二行
$$
       Q_{ia}\ge v'_e\big(1-v_e(1/u_e-u_e)\big)=d_i v'_e.
$$
这证明 (1)。这里保留了回到同一条割边时的差分。若在比较两侧的配分和以前分别取上界，就失去了 (7) 的扣除项。

## 由一个正权推出全部块系数

记
$$
      J=R_D-B\Delta\ge0,\qquad
      K=V' A V^{\mathsf T}B .
$$
对 $w\ge0$ 写 $v=V^{\mathsf T}Bw$。由 (1)，
$$
 \begin{aligned}
 &\mathbb E|w^{\mathsf T}z_D-v^{\mathsf T}z_S|^2-w^{\mathsf T}Bw\\
 &\qquad=w^{\mathsf T}(R_S V^{\mathsf T}B-R_D)w\\
 &\qquad\le w^{\mathsf T}J(Kw-w)-w^{\mathsf T}B\Delta w .             \tag{8}
 \end{aligned}
$$
也可以像[原来的预测比较](../../large-charge/feedback.md#正源预测与超额项)那样，将上界中的 $Kw$ 换成 $V' A h$，$h$ 为非负正交象限的最佳预测，此时左边的预测也换成 $h$。这是因为展开后多出 $(v-h)^{\mathsf T}(C^{\mathsf T}w-Hh)\le0$。

取互相没有边的保留块 $D_j$，在每块固定非零 $w_j\ge0$，视为在其他块延零。记
$$
  Y_j=w_j^{\mathsf T}z_D-(V^{\mathsf T}B w_j)^{\mathsf T}z_S,\qquad
  N_{jk}=\mathbf1_{j=k}\,w_j^{\mathsf T}B(I-\Delta) w_j
                                    -\mathbb E Y_j\bar Y_k .
$$
对不同块有 $N_{jk}\le0$。事实上把 $D_j$ 内的自旋积分，在 $S$ 的 Laurent 级数中，未归一的 $-Y_j$ 读数全部系数非负。对 $w_j$ 中的每个单点，这恰是该块的 $b(n)E(n)$ 在给定 $q$ 下的和，见 (6)。同时积分两块，再使用其余图字期望非负即可。矩阵 $N$ 实对称，且
$$
             N_{jk}=w_j^{\mathsf T}(J-R_S V^{\mathsf T}B) w_k .
$$
若存在严格正的块权 $\alpha_j$ 使 $\bar w=\sum_j\alpha_j w_j$ 满足
$$
                      J(\bar w-K\bar w)\ge0                       \tag{9}
$$
逐项成立，便有 $N\alpha\ge0$。此时 $\operatorname{diag}(\alpha) N\operatorname{diag}(\alpha)$ 非对角非正且行和非负，故半正定。因此对**所有**实块系数 $\lambda_j$，
$$
    \mathbb E\left|\sum_j\lambda_j Y_j\right|^2
         \le \sum_j\lambda_j^2 w_j^{\mathsf T}B(I-\Delta)w_j
         \le \sum_j\lambda_j^2 w_j^{\mathsf T}B w_j .               \tag{10}
$$
这里使用了 (8) 的矩阵形式，独立考察一个正源的二次型不足以推出此结论。

## 独立保留点

若保留点之间没有边，$B=I$。取每个点自身为一个块，源为一。此时 $K=V'A V^{\mathsf T}$ 的非零位置关于对角对称，因为 $V,V'$ 的非零位置相同且 $A$ 对称。若 $\rho(K)\le1$，对 $K$ 的每个不可约分块取正的 Perron 向量，零行单独取一，合起来就有 $\bar w\ge K\bar w$ 且 $\bar w>0$。于是 (9) 成立，(10) 给出 (2)。

若两部均为独立点集且 $k$ 正则，$A=I$，公共单边点积 $u$ 时，$V,V'$ 每条边均取 $u/(1+(k-1)u^2)$。$\rho(K)$ 恰为 $[ku/(1+(k-1)u^2)]^2$，得开头的条件。若仅含割边且图为森林，不论强度，(2) 的预测误差恰好取等。事实上树上沿路点积是各边 $u_e$ 的乘积，由逐叶积分得到。对点积矩阵逐行相乘可知逆矩阵对角为 $b_i$、每条边非对角为 $-u_e/(1-u_e^2)$、其余为零。因此 Schur 补的最优预测正是 $V$，残差矩阵为 $\operatorname{diag}(1/b_i)$。这也解释两个端点分别归一化的作用。

对于实心保留盒，源支撑远离边界时 $\bar w\ge K\bar w$ 通常不成立。(8) 和 (9) 还保留同一个 $J$ 的源项与割面项，但这里没有证明剩余正部在[临界正源障碍 (15)](../../large-charge/positiveobstacle.md#与随机删点的关系)的尺度上可忽略。

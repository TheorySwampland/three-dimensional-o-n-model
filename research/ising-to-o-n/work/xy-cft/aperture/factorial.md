# 一条普通桥在任意多座盒内的访问阶乘界

**研究推导，待复核。** 先在任意有限铁磁 XY 图证明。用[绝对时间的实色路](../arm/vacuum.md#记号与抽路)，不预设临界性。与[多盒访问](../report/route.md)相比，按删路中一项场配分比的下降顺序计数。可在同一尺度反复估计，无须每次放大尚未计数的盒。与[不同开放路的阶乘界](../arm/distinct.md)相比，这里统计的是同一条路。

## 记号

平方振幅 $p_i\in[0,1]$，记 $X_i+\mathrm i Y_i=\sqrt{p_i}\exp(\mathrm i\theta_i)$。键强系数 $J_{ij}\ge0$ 乘两端的读数。令 $Z_p(b)$ 为加上 $X_b=\sum_i b_i X_i$ 后的配分，$b\ge0$。置
$$
    D_p(b)=Z_p(b)/Z_p(0),\qquad m_b^p(x)=\langle X_x\rangle_{p,b},
    \qquad K_b^p(x,y)=\langle Y_xY_y\rangle_{p,b}.
$$
端点可按非负权取和。初表 $q$，$\mu^q_{xy,b}$ 是质量 $K_b^q(x,y)$ 的单分量路。特别 $\mu^q_{x b,b}$ 的端点按 $b$ 求和，质量为 $m_b^q(x)$。令
$$
    \tau_q(b,c)=K^q_{b+c}(b,c),\qquad
    t_q(b,c)=\min\{1,\tau_q(b,c)\}.
$$
这是两组场的[相对角曲率](../../lee/phase/rayleigh.md#标签相位与重定向)及其截断。$m_b^q(x),D_q(b),t_q(b,c)$ 随 $q$ 逐点增加均不减，分别用 Ginibre、Ginibre 的场强积分和两标签曲率比较。

对一条实际路，$T$ 为整路的时间表，$p=q-T$。记
$$
                     L_b=1-D_p(b)/D_q(b).
$$
$0\le L_b\le1$。给定非空集合 $B$，令 $b=\lambda\mathbf1_B$，在固定有限图上 $\lambda\to\infty$ 时，碰到 $B$ 的路上 $L_b\to1$。这是因为 $\lambda^{-1}\log D_p(b)\to\sum_{i\in B}\sqrt{p_i}$，且每次访问都消耗严格正的时间。未触及 $B$ 的路也允许有损失。

## 另一端接全场时

对任何 $b,c\ge0$ 有绝对常数 $C$ 使
$$
 \boxed{\qquad
   \int L_b\,d\mu^q_{x c,c}
      \le C\left[t_q(b,c)m_b^q(x)+t_q(b,c)^2m_c^q(x)\right].
       \qquad}                                                       \tag{1}
$$
这里 $x$ 无须完整邻域。对 $\tau_q(b,c)\ge1$，只要用 $L_b\le1$。以下记 $\tau=\tau_q(b,c)<1$。

写 $D_p(b\perp c)=\langle e^{Y_b+X_c}\rangle_{p,0}$，由[正交场负关联](../arm/orthogonal.md#角配分的切线)，$D_p(b)D_p(c)\ge D_p(b\perp c)$。于是
$$
 \begin{aligned}
 D_q(b)D_q(c)\int L_b\,d\mu^q_{x c,c}
    &=D_q(b)\langle X_x e^{X_c}\rangle_{q,0}
           -\int D_p(b)D_p(c)\,d\mu^q_{x c,0}\\
    &\le \langle X_x e^{X_c}\cosh(X_b)\rangle_{q,0}
                          -\langle X_x e^{X_c+Y_b}\rangle_{q,0}.
 \end{aligned}                                                       \tag{2}
$$
第一项用 $D_q(b)=\langle\cosh(X_b)\rangle_{q,0}$ 及 Ginibre。确实 $X_x e^{X_c}$ 和 $\cosh(X_b)$ 的 Fourier 余弦展开系数均非负。第二项在正交场中，$X_x$ 只能实际配到 $X_c$，先抽这一条路恰得到 $\int D_p(b\perp c)d\mu^q_{x c,0}$。

用全同向场 $b+c$ 的配对权读 (2) 最后一行。$\cosh$ 保留 $b$ 腿为偶数的项，正交场恰消去其中无任何 $b$ 腿接至 $c$ 或 $x$ 的项。余下两种情形如下。

* $x$ 直接接 $b$ 时还须至少一条 $b,c$ 间的场路。先抽 $x$ 的配偶，余图中上述场路的期望条数为 $\tau_p(b,c)\le\tau$。第一路撤去未用场 $c$ 后质量至多 $m_b^q(x)$。
* $x$ 直接接 $c$ 时至少还须两条不同的 $b,c$ 间场路。先抽第一路后，余下这些场路的二阶下降阶乘矩至多 $\tau^2$。可逐条抽取，因在进一步削弱的每份余图曲率都至多为 $\tau$。第一路质量至多 $m_c^q(x)$。

实际场路的计数见[实场端的标记 (2)](../report/terminal.md#保留端点处的配对自由)。因此 (2) 最后一行至多
$$
          D_q(b+c)\left[\tau m_b^q(x)+\tfrac12\tau^2m_c^q(x)\right].
$$
由[两组正场压强 (1)](../../lee/phase/angle.md#定理)，$D_q(b+c)/(D_q(b)D_q(c))\le 4^\tau$，得 (1)。

## 有序的损失

取有限个场 $b_i$，权 $w_i\ge0$。此节下标 $i,j$ 枚举场。简写
$$
         L=\sum_i w_i L_{b_i},\qquad m_i^q=m_{b_i}^q,
             \qquad t_{ij}=t_q(b_i,b_j).
$$
用列向量 $A^{(n)}$ 表示下列递推，
$$
 \begin{aligned}
     A_i^{(1)}&=w_i m_i^q(y),\\
     A_i^{(n+1)}&=C w_i\sum_j t_{ij} A_j^{(n)}
                      + C A_i^{(n)}\sum_j w_j t_{ij}^2 .
 \end{aligned}                                                       \tag{3}
$$
$C$ 取 (1) 的常数。每个分量都是 $w$ 的非负系数齐次多项式，自身的 $w_i$ 至少出现一次。则
$$
    \boxed{\qquad
         \int \frac{L^n}{n!}\,d\mu^q_{xy,0}
                    \le\sum_i m_i^q(x) A_i^{(n)}\qquad(n\ge1).
      \qquad}                                                       \tag{4}
$$
第一步是
$$
   \int L_{b_i}\,d\mu^q_{xy,0}
    =K_0^q(x,y)-K_{b_i}^q(x,y)
    \le\tfrac12 m_i^q(x)m_i^q(y),
$$
见[横向核下界 (1)](../arm/vacuum.md#记号与抽路)。

给出归纳所用的切口。以 $t$ 表从 $x$ 起算的路径时间，$p(t)=q-T(t)$ 为到时刻 $t$ 的余表。写
$$
        R_j(t)=D_{p(t)}(b_j)/D_q(b_j),\qquad
        L_i(t)=1-R_i(t),\qquad L(t)=\sum_i w_i L_i(t).
$$
这些函数连续，$L_i(t)$ 不减，在每一段停留内可微。给定到 $t$ 时的前缀，当前点为 $z$，把 $p(t)$ 写作 $p$。后段的 $L$ 增量正是用初表 $p$、权 $w'_j=w_j R_j(t)$ 计算的损失总和。对后段应用 (4) 后，按 $p\le q$ 及 (3)，有
$$
            A_j^{(n)}(p,w',y)\le R_j(t)A_j^{(n)}(q,w,y).
                                                                    \tag{5}
$$

具体地，按
$$
       \frac{L^{n+1}}{(n+1)!}
         =\sum_i w_i\int \frac{(L-L(t))^n}{n!}\,dL_i(t)
$$
在停留中途切开。前缀积分记为 $d\alpha_0$，含已用的全部显式步因子与配分比 $Z_p(0)/Z_q(0)$，$dL_i(t)$ 另计。对每个 $j$ 都有
$$
      \int d\alpha_0\, dL_i(t)\,R_j(t)m_j^p(z)
                   =\int L_{b_i}\,d\mu^q_{x b_j,b_j}.              \tag{6}
$$
这里左侧对所有到达次数、此前全部时间及当前切口积分。为核对，按[绝对时间密度 (3)](../../os/vector/suffix.md#时间密度)，每步给 $J_e/2$，每次停留有 Lebesgue 量，单实色末端给 $1/2$。将切口停留分为已用和未用两段，连同 $dt$ 的变量替换行列式为一。$dL_i(t)$ 是只依赖已用部分的导数乘 $dt$。后段仍从 $z$ 开始，尚有一次未用的停留。$R_j(t)$ 将前缀配分比改为 $Z_p(b_j)/Z_q(b_j)$。把 $m_j^p(z)$ 展为后段 $z\to b_j$ 的同场路后，两段相乘消去中间配分，积分 $dL_i$ 即得 (6)。同一切口先在无场使用时，后段测度为 $\mu^p_{zy,0}$。这也可由[停留中的拆分](../../os/vector/suffix.md#在任意时刻切开)的有限步列换元直接得到。各次切割只用一次未归一后段，无须除以可能很小的续路质量。

以无场切口、归纳假设及 (5) 依次代入，再用 (6)，所得上界为
$$
        \sum_{i,j} w_i A_j^{(n)}
                         \int L_{b_i}\,d\mu^q_{x b_j,b_j}.
$$
在此用 (1) 就是 (3) 的两项，证明了 (4)。只对有限强度作路径时间微分。$t_{ij}$ 也可用对全部余表一致的较大对称数代替。特别在 (3) 中把 $t_{ij}$ 增至 $1$ 允许场重叠。

## 多尺度目标

令 $B_i$ 是有限个非空目标，$m_i(x)$ 为初图只钉正 $B_i$ 的真实磁化。取 $t_{ij}$ 为 $1$ 与两组目标硬钉的相对角曲率之小者，相交时直接取一。令
$$
          H(\pi)=\sum_i w_i\mathbf1_{\{\pi\cap B_i\ne\varnothing\}}.
$$
在 (4) 中各场同时送硬，左侧换为 $H$ 后仍成立。实际读数振幅为零的点可以删掉，或先把相应振幅吸入钉场和各条边中，在正振幅处送硬。若
$$
       \mathscr D=\sup_i\sum_j w_j t_{ij},
$$
则 $A_i^{(n)}\le w_i(2C\mathscr D)^{n-1}\max_j m_j(y)$，故
$$
       \int H^n\,d\mu^q_{xy,0}
          \le n!\,(2C\mathscr D)^{n-1}
                       \left(\sum_i w_i m_i(x)\right)\max_j m_j(y).
                                                                    \tag{7}
$$
交换两端也成立。原始 (3) 还允许把第一项在 $w_i$ 加权的空间上作矩阵迭代，第二项保留曲率平方。

回到三维最近邻自由 XY 于 $\beta_\chi$。假设 H 的标准柱曲率界。半径 $r$ 的目标中心在直径 $O(s)$ 的区域中按步长 $r$ 排列，各中心在半径 $c s$ 内只有可能被削弱的原格键，$0<r\le s$。$x,y$ 在该邻域外。写 $N=s/r$，$M_r$ 为一条普通桥触及的目标数。由[两端串联](../../lee/series.md#串联与分片)及[小接线](../smoothing/pin.md)，
$$
       t_{ij}\le C\left(\frac r{r\vee|z_i-z_j|_\infty}\right)^{2\gamma},
       \qquad m_i(x),m_i(y)\le C N^{-\gamma},\qquad \gamma>1/2 .
$$
确实分离时两个目标各有一圈半径直至两端距离小固定倍数的原格环，利用两个角差点积和曲率的比较即可。若另假设 W，端点自身半径 $cs$ 也只用原格边且与目标分离，则该端的 $m_i$ 界可再乘 $a_s$，由[两处单臂](../report/route.md#每步只扩大还没计过的目标)。记每端所得因子为 $e_x,e_y$，其余端取一。于是 $\mathscr D\lesssim N^{3-2\gamma}$，由 (7)，
$$
        \boxed{\qquad
            \int M_r^n\,d\mu^q_{xy,0}
                \le C^n n!\,N^{(3-2\gamma)n}e_x e_y
                      \quad(n\ge1).
        \qquad}                                                    \tag{8}
$$
若不假设 W，两端均取一。这里 $C$ 与 $n,N$ 无关。与逐目标的[树积界](../report/route.md#多次访问估计)相比，此处只统计总数，保留随阶数的费用。带远处纵场而指定一对普通端时，可逐路撤场。到一组实际远场的开路也可用[共同点首次停下](../pressure/ghost.md#在共同自由点停下)，把整体桥质量单位改成复点积，只改常数。

以上各次幂也可以在 $L_b$ 的积分版本保留。比如取 $r=s/2^j$ 向下取整，只用 $2^j\le s$ 的档，定义 $M_{r}$ 时各档有各自同尺度的格网。对每个固定 $A<\infty$ 有
$$
        \int\left[\exp\left(A\sum_j 2^{-2j}M_{r}\right)-1\right]
                             d\mu^q_{xy,0}\le C_A e_xe_y .          \tag{9}
$$
令 $\xi=(2\gamma-1)/2$，在 $j\ge j_0$ 上以 $p_j=(1-2^{-\xi})2^{-\xi(j-j_0)}$ 作权用 Jensen，未用档的变量按零计。则
$$
      \frac{A 2^{-2j}}{p_j}\, 2^{(3-2\gamma)j}
                  \le C_\xi A 2^{-\xi j}
$$
于全部 $j\ge j_0$，故 $j_0$ 充分大时 (8) 对指数减一求和给出统一上界。有限个较大的尺度上，直接以 $M_r\le C 2^{3j}$ 截住指数乘子。这里若两枚端点只在固定倍 $s$ 外而未假设自身互离，$\mu^q_{xy,0}(1)$ 未必有 $e_xe_y$ 的上盖，所以对这有限档的指数减一仍单独按 (8) 的一次矩估计。分解 $e^{a+b}-1=e^a(e^b-1)+(e^a-1)$ 即得 (9)。

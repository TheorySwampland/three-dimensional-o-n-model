# 沿单条路径选稀疏磁窗的角能量判据

**条件推导，待复核。** 在[单路方差损失](../arm/path.md)的记号下，改在同一个尺度选取不同位置的磁窗。它们可以在看到整条路径及余图以后再选。由于 $2\Delta>1$，只要求沿一条链稀疏，整条链加场的跨窗二次项就可吸收。将加场后的所有角速度作一次线性插值，可把横截面的面积代价降到柱的长度比。以下仍缺沿真实贯穿的方差损失下界。

## 假设与窗口

取[固定端标准柱](../charge/soft.md)的自由侧壁图、两端场 $u,v$，$h=u+v$，长度 $2R+2$。假定三维自由 XY 在 $\beta_\chi$ 的非零全格距极限，实际只用
$$
       a_R=\sqrt{\langle X_0X_{R e_1}\rangle_0}
             \text{ 正则变化，指数 }-\Delta,\quad
       1/2<\Delta\le3/4,\quad
       m_i(h)\le C a_R T^\theta
$$
在无界曲率纪录 $T=K_h(u,v)$ 的中段，即离两端至少 $R/4$ 的点，且 $\theta<1/2$。这里 $a_R$ 在全格计算，$m,K$ 在当前柱。实际上一臂只需 $\theta<\Delta$。取
$$
        \theta/\Delta<\zeta<1,\qquad
        s=\lfloor R T^{-\zeta}\rfloor,\qquad n=R/s .
$$
由 $T\le CR$，$s\to\infty$，$n\asymp T^\zeta=o(T)$，且中段 $m_i(h)=o(a_s)$。最后一条用正则变化，取 $b<\Delta$ 且 $\zeta b>\theta$ 即可。

在中段取一族边长介于 $s$ 和 $2s$ 之间的格块 $B$，各为长方体，中心为 $z_B$，满足
$$
  \#\{B: |z_B-x|_\infty\le ds\}\le C(1+d)^3 .
$$
可用整个中段的一张格网。记 $f_B$ 为均匀概率，$G$ 为在当前柱撤去两端场的横向核，$G_p$ 为振幅按 $p$ 削弱的零场核。由全格二点上界，对某个 $1<q<2\Delta$，
$$
    \frac{G(f_B,f_{B'})}{a_s^2}
           \le C(1+|z_B-z_{B'}|_\infty/s)^{-q}.                      \tag{1}
$$
远距用轴向比较及正则变化，近距用 $2\Delta<b'<3$ 给出的可和核 $(s/(1+|x-y|))^{b'}$ 的均值上界。

固定 $\epsilon>0$。给定任一横向路径及其最终振幅 $p$，记 $N(p)$ 为满足以下条件的最长窗列 $B_1,\ldots,B_k$ 的长度，
$$
 \begin{aligned}
     G(f_{B_j},f_{B_j})-G_p(f_{B_j},f_{B_j})&\ge\epsilon a_s^2,\\
                    |z_{B_i}-z_{B_j}|_\infty&\ge |i-j|s .
 \end{aligned}                                                       \tag{2}
$$
不要求列的方向沿时间轴，甚至不要求单调。若沿一条坐标轴的许多不同条带各有一个损失窗，隔固定多个条带取一个即可。

## 一次加场

令 $w=\sum_B w_B$，$w_B=\lambda f_B/a_s$，$\lambda>0$ 为只依赖 $\epsilon$ 和 (1) 的充分小常数。以 $\mu_{ab,h}$ 表[真实横向路径测度](../arm/vacuum.md#记号与抽路)，端点可为任意非负权 $a,b$。则对充分大的纪录，逐路径有
$$
               d\mu_{ab,h+w}\le e^{-cN(p)}d\mu_{ab,h}.             \tag{3}
$$
这里 $c>0$ 一致于 $a,b$。两份测度不归一。

事实上，给定 $p$，任意 $g\ge0$ 定义
$$
 D_g(p)=\log\langle e^{X_g}\rangle_h-
                             \log\langle e^{X_g}\rangle_{p,h}.
$$
余图的场、插入均含振幅。由 [Ginibre 单调性和抽路公式](../../large-charge/loss.md#控制整段的损失)，$D_g(p)$ 随 $g$ 逐项递增，路径改权恰为 $e^{-D_g(p)}$。从 (2) 的最优列每隔 $L$ 项抽一窗，含首窗。若得到 $k$ 项，记这些窗的场之和为 $g$。有 $g\le w$，$k\ge N(p)/L$，记 $V_B=G(f_B,f_B)/a_s^2$。在原图先撤去正场，再逐窗用 Ginibre，得
$$
    \log\langle e^{X_g}\rangle_h
       \ge \sum_{B\text{ 已选}}\log(1+\lambda^2 V_B/2)
       \ge \tfrac12\lambda^2\sum V_B-C k\lambda^4 .
$$
另一方面，余图中增加纵场时纵向截断二点至多为 $G_p$。由 $G_p\le G$、(1) 及 $q>1$，
$$
 \begin{aligned}
     \log\langle e^{X_g}\rangle_{p,h}
      &\le m_g(h)+\tfrac12 G_p(g,g)\\
      &\le o(1)k\lambda+\tfrac12\lambda^2\sum(V_B-\epsilon)
                                   +C\lambda^2 k L^{-q}.
 \end{aligned}
$$
先取 $\lambda$ 小，再取 $L$ 大，最后取纪录充分大，则 $D_w(p)\ge D_g(p)\ge k\epsilon\lambda^2/4$。这证明 (3)。选择的子列无须对起点信息可测，因为它只给逐路径的确定量 $D_w(p)$ 作下界。整批场 $w$ 始终固定。

## 慢变角速度

给两端分别指定速度 $0,1$，给每个 $w_B$ 指定 $\phi_B$，它是关于 $z_B$ 时间坐标的 $C/R$-Lipschitz 函数，在距左端不超过 $R/2$ 时为零，在距右端不超过 $R/2$ 时为一，中间线性连接。记全部标签为 $a,b\in\{u,v\}\cup\{w_B\}$，相应速度为 $\phi_a$。由[标签相位的 Rayleigh 单调性](../../lee/phase/rayleigh.md#标签相位与重定向)和 (3)，
$$
   T\le\sum_{a<b}(\phi_a-\phi_b)^2 K_{h+w}(a,b)
     \le \sum_{a<b}(\phi_a-\phi_b)^2
                            \int e^{-cN(p)}d\mu_{ab,h}.              \tag{4}
$$
注意最右侧所有路径都在**仅有原端场**时抽取，新增的 $w_B$ 在此处只是端权。

下列三条同时成立就能排除无界纪录。以 $\mathbb P_{ab}$ 表 $\mu_{ab,h}$ 归一后的概率，零质量项略去。令 $d=1+|z_B-z_{B'}|_\infty/s$。常数 $p_0>5-q$，$M$ 充分大，$\kappa>0$ 固定。只测两端速度不同的项。

* $\mathbb P_{uv}(N\ge1)\ge\kappa$。
* 对 $a=u,v$，$\mathbb P_{a,w_B}(N<M\log n)\le C n^{-2}$。
* $\mathbb P_{w_B,w_{B'}}(N<M\log d)\le C d^{-p_0}$。

事实上，首项贡献至多 $(1-\kappa(1-e^{-c}))T$。次项用 $K_h(a,w_B)\le m_{w_B}(h)\le C$，故总和 $O(n)$。最后一项对于每个 $B$ 按 $d$ 的二进档求和，由 (1) 有
$$
    \sum_{B'}(\phi_B-\phi_{B'})^2
                  \int e^{-cN(p)}d\mu_{w_B,w_{B'},h}
       \le \frac C{n^2}\sum_{j\ge0} 2^{(5-q-p_0)j}\le C n^{-2}.
$$
再按 $B$ 求和为 $O(n)$。因此 $T\le(1-c')T+Cn$，与 $n=o(T)$ 矛盾。

## 只测一次混合

上述后两条可换成平均条件。取 $0<\eta<\zeta^{-1}-1$。对任意 $l\ge1$，只删去 $d\le l$ 的软标签对，硬端和其它对保留。删去部分直接用 (1)，费用至多 $C n l^{5-q}$。改取 $l=n^{\eta/(5-q)}$，有 $n l^{5-q}=o(T)$。在剩余涉及软端的项中只需
$$
 \sum_{a<b}(\phi_a-\phi_b)^2
       \mu_{ab,h}\{N<M\log n\}=o(T).                                 \tag{5}
$$
因为其余路径总计至多 $C n^6 e^{-c M\log n}$，可令 $M$ 充分大。这样只对原柱的一次混合要求尾界，且软端对可以同时偏重某些位置。常数阶的硬端损失和 (5) 均尚未得到。现有的[多层驻留](../arm/path.md)以给定均匀窗为起点，在同一中心附近取多个尺度，不能当成 (2) 中的不同位置。

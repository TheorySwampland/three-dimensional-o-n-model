# 只按外沿计费的路径接合

**研究推导，待复核。** 结合[小盒命中](landing.md)、[平移检测线](trace.md)及[带标点的删点](../arm/pin.md)，给一类容许稠密团块的路径取样结论。这里可逐条给定路径、逐份给定余振幅。控制成本的是局部外沿、体窗被遮住的份额和例外盒的覆盖代价，整条路径总长度可任意大。

## 几何条件与结论

取[体窗到确定线的命中界](landing.md#两种端点的命中界)的前提及常数，$\Delta<d<3/2-\Delta$。固定 $D=\lfloor s^\eta\rfloor$，$\eta>0$ 充分小，使[局部重抽](../arm/pin.md#线点周围的局部应用)的误差趋于零。给定一条实际横向路，支撑 $S$、余振幅 $p$，原图含它的横向 FK 簇记为 $A$。给定后如[余图补开](../arm/attach.md#路径给定后的补开)取随机表。令 $f$ 为边长 $s$ 的体窗均匀概率。在连续 $s$ 层中每层取一枚 $S$ 上的点 $z_j$，与体窗都在 $Q_{C_0s}(0)$。要求当前有限子图包含 $Q_{Ls}(0)$ 内全部原格边，其余边可任意减弱，$L$ 充分大。非负纵场 $h$ 在各 $z_j$ 的 $6D+10$ 邻域内为零，体窗和这些邻域上的 $m_i(h)$ 至多为 $\epsilon a_s$。

允许用任意有限格点集 $B$ 和格盒 $Q_{r_i}(w_i)$ 覆盖
$$
         S\cap Q_{Ls}(0)\ \subset                    B\cup\bigcup_i Q_{r_i}(w_i),\qquad 1\le r_i\le s .
$$
记 $\partial B$ 为 $B$ 中至少有一个全格邻点在 $B$ 外的点。若
$$
      \boxed{\qquad f(B)+\frac{D a_D^2}{s}|\partial B|
                              +\sum_i(r_i/s)^d\le\epsilon ,\qquad}  \tag{1}
$$
则对充分小的固定 $\epsilon$ 及充分大的 $s$，
$$
        \Pr\left\{\sum_{i\in A} f_i r_i^{\rm old}\ge c a_s
                       \ \middle|\ \text{路径},p\right\}\ge c .       \tag{2}
$$
这里 $r_i^{\rm old}$ 为原图横向绝对值，与覆盖半径无关。$c>0$ 与 $B$、路径及振幅无关。例如，对一条直轴线的半径 $R$ 邻域，若其相关段长 $O(s)$，把整个邻域段放在 $B$ 中，$|\partial B|\le C(sR+R^2)$。故 $R\le s^{\eta'}$、$0<\eta'<(2\Delta-1)\eta$ 时，哪怕这一段内每个点都被访问了，仍满足所需的小量条件。还可以额外加入位于半径 $o(s)$ 的固定多个格盒中的任意稠密部分。

## 先在原全格作测试

令 $\ell$ 为将所有 $z_j$ 在层面内平移同一向量后所得点列的均匀概率，平移均匀于最大范数半径 $D$ 的方片。先在自由耗尽图中取零场测试路，固定 $s$，以下估计可先取耗尽上极限。记 $H_{f\ell}(B)$ 为该测试路碰到 $B$ 的未归一质量，$H_{ff}$ 同理。

从 $f$ 端出发，若起点已经在 $B$ 内，费用至多 $C a_s^2 f(B)^{1/3}$。确实，$\sum_x f_x G_\infty(x,y)^{3/2}\le C a_s^3$ 对每个 $y$ 成立，由 $3\Delta<3$ 分壳，再用 Hölder。否则第一次到达必在 $\partial B$ 上。由[一访上界](potential.md#用另一路作测试)及[平移求和](trace.md#近旁平移)中取常数权的版本，
$$
 \begin{aligned}
      \mathbb E_{\rm shift} H_{f\ell}(B)
         &\le C a_s^2 f(B)^{1/3}
             +C\sum_{x\in\partial B}G_\infty(f,x)
                              \mathbb E_{\rm shift}G_\infty(x,\ell)\\
         &\le C a_s^2\left[f(B)^{1/3}
                                      +|\partial B| D a_D^2/s\right].
 \end{aligned}
$$
对 $H_{ff}(B)$，重复同一估计，最后一项中 $a_s^2\le C D a_D^2/s$，由 $2\Delta>1$。覆盖的其余格盒用[小盒命中 (1)](landing.md#两种端点的命中界)，在两种探针上总费用至多 $C a_s^2\sum_i(r_i/s)^d$。离开 $Q_{Ls}$ 的部分至多 $C a_{\lfloor Ls\rfloor}^2$。

## 把避开支撑的部分全部保留

对从头到尾留在 $Q_{Ls}$ 且未访问 $S$ 的任一路，在有限子图及振幅 $p$ 的零场图中，显式步因子不变，真空配分比只会增大，见[逐路径比较](potential.md#用另一路作测试)。用 $G_p$ 表示这个零场核。因此
$$
 \begin{aligned}
  (G_\infty-G_p)(f,f)
      +\mathbb E_{\rm shift}(G_\infty-G_p)(f,\ell)
       &\le C a_s^2\left[\epsilon^{1/3}
                          + a_{\lfloor Ls\rfloor}^2/a_s^2\right].
 \end{aligned}                                                       \tag{3}
$$
两项分别非负。所有平移都有 $G_\infty(f,\ell)\ge c_0a_s^2$。按 (3) 固定一个有利的平移，先取大 $L$、小 $\epsilon$，使 $G_p(f,\ell)\ge c_0a_s^2/2$ 且体窗损失充分小。由削弱后磁化不增及[核夹逼](../arm/vacuum.md#记号与抽路)，有 $K_{p,h}(f,\ell)\ge c_0a_s^2/3$。所选线仍只用了路径和余振幅。于是[体窗与线](../arm/attach.md#量化的余图条件)给出同一余图簇在线量和体量上同时大的事件，概率有统一正下界。每个平移点距 $S$ 至多 $D$，使用[只保护一个标点的局部重抽](../arm/pin.md#线点周围的局部应用)得到 (2)。

若 $S$ 在整个尺度 $s$ 内处处有很大的外沿，且不能由少量较小的例外盒承担，这一估计仍可能完全失效。它没有把 (1) 当作所有实际贯穿路径的先验性质。

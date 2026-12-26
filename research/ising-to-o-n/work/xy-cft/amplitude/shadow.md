# 首次出盒的普通桥前缀压低附近另一枚磁腿

**研究推导，待复核。** 采用[首达时间](first.md)的三维零场临界自由 XY 及非零全格距磁极限。记 $g_r=G(0,re_1)$，$b_r^2=C(2\cdot0-2re_1)$，$d_r=b_r/g_r$。给 $x\to u$ 的单份普通桥，读到首次到达距 $x$ 为 $s$ 的点 $z$，不读当次停留。旧起点是 $x$，新起点是 $z$，留下的余振幅为 $p$。前缀传递权记为 $d\alpha$，按完整桥归一后的前缀律为 $G_p(z,u)d\alpha/G(x,u)$。$G_p$ 包括读数的点振幅。下文所有距离均用最大范数。

## 两根活动腿

先在有限零场铁磁 XY 图上取任一只读一根起始腿的停时前缀。设该前缀从 $x$ 到 $z$，可包含自适应筛选，遗漏的前缀不计。定义
$$
 \begin{aligned}
 B &=\int G_p(z,u)G_p(y,v)\,d\alpha,\\
 F &=\int C_p(z+y-u-v)\,d\alpha,\qquad
 A=\int G_p(z,y)\,d\alpha .
 \end{aligned}
$$
则有
$$
 \boxed{\qquad B^2\le F[B+A G(u,v)],\qquad F\le C(x+y-u-v).
 \qquad}                                                           \tag{1}
$$
事实上[双份 Ginibre](../../infrared/charged.md#证明)给出
$$
       G_p(z,u)^2G_p(y,v)^2
               \le C_p(z+y-u-v) C_p(z+v-u-y).
$$
外端重合仍保留全部位置的振幅。Cauchy 后用普通 Wick 上界第二项即可。另一式在 $C(x+y-u-v)$ 中披露 $x$ 这枚正标签的前缀，未读标签的振幅全在 $C_p$ 内。若前缀是首次离开包含 $x$ 的集合，且 $u,v$ 都在外，则 $F=C(x+y-u-v)$。当 $y$ 在集合内时，$A$ 正是普通桥 $x\to y$ 离开该集合的质量。

## 三维首达应用

回到全格临界自由态。取
$$
  1\le r=1\vee|x-y|\le s/20,\qquad
  4s\le R=\min\{|x-u|,|x-v|\},\qquad
  D=\max\{|x-u|,|x-v|\},\qquad |u-v|\ge c_0 D
$$
其中 $c_0>0$ 固定。则有
$$
  \boxed{\qquad
      \mathbb E_{x\to u}\frac{G_p(y,v)}{G(y,v)}
                \le C\,\frac{d_R}{d_r}\sqrt{\frac{b_s}{b_R}} .
  \qquad}                                                          \tag{2}
$$
在 $R$ 为 $s$ 的固定倍数时，右端至多 $C_\epsilon (r/s)^\epsilon$，任取 $0<\epsilon<D_2-2\Delta$。特别第一条桥的终点 $u$ 可以任意远，只须被测试的磁腿在该尺度结束。对 $y=x$ 询问保留下来的本点响应时，不能略去 $p_x$。

对前缀使用 (1)。由[两端点裂](../pole/history.md#结论)，
$$
        F\lesssim g_D b_R/d_r,\qquad A\lesssim b_s/d_r .
$$
第二式用[两近腿的触面比较](../../embedding/association/probe-mirror.md#混合界)，取 $x+Q_{\lfloor s/2\rfloor}$ 六面，各给同号四点的平方根，两个近团宽度都为 $r$。若 $r$ 与 $s$ 仅差有界倍数，改用 $A\le G(x,y)$ 即可。故 $B\lesssim g_D\sqrt{b_R b_s}/d_r$。除以 $G(x,u)G(y,v)\asymp g_Dg_R$ 得 (2)。固定几何后的自由极限同[前缀上的两个平方](first.md#前缀上的两个平方)。

若 $y=x$，$R\asymp s$ 且 $R\le c_1D$，$c_1$ 充分小，则 (2) 的左边也至少为 $c d_s$。确实 $B$ 至少为 $C(2x-u-v)/2$，因为只计给定配偶的两条桥，先完成 $z\to u$，在进一步的削弱图读 $x\to v$，其总质量不会增大。用[原格两近腿下界](../pole/lattice.md#结论)即得。

## 两条独立普通桥

第二条普通桥 $y\to v$ 与第一条独立。用 $N_w$ 记第二桥在 $w$ 的访问次数，包含首末到达。第一条前缀的平方振幅消耗为 $1-p_w^2$。则对任意固定 $0<\delta<D_2-2\Delta$，当 $R\asymp s$ 时有
$$
    \Pr\left\{\sum_w N_w(1-p_w^2)\le\frac12\right\}
                              \le C_\delta(r/s)^\delta .               \tag{3}
$$
特别，第二条桥不碰第一条的已读部分的概率满足同一界。给定前缀，第二条桥每一带标记步列在 $p$ 图的权至少是原权乘 $\prod_w p_w^{2N_w}$。这是因为[实际路径密度](../../sector/fold.md#带参数的-simon-判据)的真空配分比只增不减。该乘积至少为 $1-\sum_w N_w(1-p_w^2)$。对低消耗事件积分后使用 (2) 即得。

还可把常数阈值改为对数。取 $\mathcal V$ 为第一桥的已读位置集，包括其出发点，不包括最后出口的当次到达。给定第一桥完整步列及全部其它标记时，对每个已读点的相邻完整步骤所用标记在零处可能有密度。以下只需给定步列，不给定标记。若两条普通桥的几何步列已给定，记 $k_w$ 为第一桥已读前缀在 $w$ 的过点次数，$m_w$ 为全桥对应次数。按[逐次删除](../../sector/fold.md#带参数的-simon-判据)的公式，给定步列后标记 $s_j$ 的联合密度为各独立 $\operatorname{Beta}(1+n_j,1)$ 的密度再乘坐标递增的真空配分，$n_j$ 为同点在本步以后的次数。独立测度正关联，故
$$
   \mathbb E\left[\prod_w p_w^{2N_w}\ \middle|\ \text{两条步列}\right]
      \ge\prod_w\prod_{h=m_w-k_w+1}^{m_w}
                   \frac{h}{h+N_w}
      \ge\prod_w\binom{k_w+N_w}{k_w}^{-1} .
$$
若某一条步列未访问 $w$，该点不收费。因而存在 $c,\eta>0$ 使
$$
 \boxed{\quad
    \Pr\left\{\sum_{w:\,k_w N_w>0}
                   (k_w+N_w)\le c\log(s/r)\right\}
                                 \le C (r/s)^\eta .
 \quad}                                                           \tag{4}
$$
这里第二条桥仍用全程，包括走得很晚时的返回。$m_w$ 计全桥的每次到达，若在终点停下也计一次，故上式的 Beta 参数与访问次序匹配。最后一步用 $\binom{k+N}k\le 2^{k+N}$，再取 $c\log2<\delta$。

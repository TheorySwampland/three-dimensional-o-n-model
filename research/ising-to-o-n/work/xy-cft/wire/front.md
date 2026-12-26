# 整层反证中每一个到达步的磁化

**研究推导，待复核。** 三维最近邻 XY，取 $\beta_\chi$ 零场自由态，假设[非零全格距磁极限 W](../normalization.md)。下文移用 [Ising I 的整层试验](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Wall/Step.lean)，在磁化高的层中把面积预算付给任一方向、任一到达步仍保留磁化的真实贯穿。

## 任一小窗

在[场路磁矩](marker.md)的有限图中取 $h=u+v$，$u,v\ge0$，令 $\pi=\mu_{uv,h}$。读路到每次到达 $z$，不读此次停留及是否终止，令 $p$ 为已经留下的实际振幅。对任一概率窗 $f$，取
$$
        J(z,p;f)=\frac{K^p(z,f)}{m_z^p}.
$$
分母在实际到达处为正。由 $u$ 向 $v$ 读路时，对 $t>0$ 有
$$
  \pi\{\text{任一到达步有 }J(z,p;f)\ge t\}\le K(u,f)/t .             \tag{1}
$$
对两种方向并计时右边改为 $m_f/t$。

事实上从 $u$ 出发，按[振幅前缀权](../axis/erase.md#精确的步权)在首次符合条件时停下，端点还未指定为 $v$。带场时同一规则由[横色路径](../arm/vacuum.md#记号与抽路)逐段积分得到。若前缀权为 $d\nu$，则 $v$ 端给 $K^p(z,v)d\nu\le m_z^p d\nu$，换为 $f$ 端给 $K^p(z,f)d\nu$。两者在该停止事件上的比较即得。事件可以再限制到任意已知条件。特别地这个估计没有对步数取并界。

给定 $w>0$ 和格块 $D$，假定 $w\le m_f\le Aw$ 且在尚未读路的图上
$$
                 M(z,f)\le b w^2\quad(z\in D),\qquad b>0 .
$$
$M$ 是同号两腿，允许 $z$ 在窗中。则
$$
 \boxed{\qquad
  \pi\{\text{任一方向有一次到达 }z\in D,\ m_z^p\ge 4b w\}
                                  \le 6A .
 \qquad}                                                            \tag{2}
$$
按[单腿的费用 (2)](marker.md#逐个标签的费用)，某时 $m_f^p<w/2$ 的路径质量至多 $2A$。这里使用整条路相同的最后振幅，联合实际时间从两头读取时可取相同的逐次停留，见[绝对时间密度](../../os/vector/suffix.md#时间密度)。在余下的记录中，由纵向协方差非负及 Ginibre，
$$
 K^p(z,f)=\langle X_zX_f\rangle_{p,h}-M^p(z,f)
               \ge m_z^p m_f^p-M(z,f).
$$
在所述到达处因此必有 $J\ge w/4$。用 (1) 得余下的 $4A$。此处只能保证 $M^p(z,f)\le b w^2$。带真实磁化的[同号界 (2)](../arm/rate.md#近邻域完整时保留一枚真实磁化)要求内区完整，尚不能直接用于这条前缀。

## 全正边界的高纪录

写 $a_l^2=G_\infty(le_1)$ 为全格零场轴向复二点，$b_l^2$ 为相同距离的真二荷二点，$d_l=b_l/a_l^2$。$W_R$ 表 $Q_R$ 外全正钉扎的中心磁化。若 $W_R/a_R$ 无界，取比值的趋于无穷的历史纪录，写
$$
      w=W_R,\qquad W^*=W_{\lfloor R/128\rfloor},\qquad
      s=\max\{l: W^*\le\epsilon_0 a_l\},\qquad J_0=R/s .
$$
这里 $\epsilon_0$ 是[同号裂腿](../amplitude/split.md#结论)中的小常数。由纪录和正规变化，
$$
   w\asymp W^*\asymp a_s,\qquad s\longrightarrow\infty,\qquad
                              J_0\longrightarrow\infty .
$$
这里还用了[全正边界的幂上界](../intersect/stiff.md#两个方向的转换)保证 $W^*\to0$。固定 $0<\alpha<D_2-2\Delta$，有 $d_s/d_l\lesssim(l/s)^\alpha$ 于 $1\le l\le s$。

在 $Q_{\lfloor R/2\rfloor}$ 中用完整最近邻作用，把外面全正固定化为内边沿的非负场 $u$。$v$ 为支在 $Q_{\lfloor R/8\rfloor}$ 的任意非负场。由全正钉扎和区域包含，
$$
         m_i(u)\ge w\quad(i\in Q_{\lfloor R/2\rfloor}),\qquad
         w\le m_i(u+v)\le W^*
                  \quad(R/5\le |i|_\infty\le R/3).
$$
首式因以 $i$ 为中心的 $Q_R(i)$ 包含原盒。对 $R/5\le |i|_\infty\le R/3$，以 $i$ 为心的半径 $2\lfloor R/128\rfloor$ 盒内部完整且无场。因此在这段内取任一最大范数直径 $l\le s$ 的集合 $D$，$l$ 下截到一，对其上任何概率 $f$ 均有
$$
                M(z,f)\le Cw^2(l/s)^\alpha\qquad (z\in D).
$$
这是整份未读图上的[同号裂腿 (2)](../amplitude/split.md#结论)，只需把 $l$ 略大的部分用 $M\le W^{*2}$ 估计。取 $l$ 个格步厚度的方环 $F$，中径在 $[.23R,.30R]$ 中，$1\le l\le s$。用 $O((R/l)^2)$ 个直径至多 $l$ 的格块覆盖。由 (2) 有
$$
 \boxed{\quad
  \pi\{\exists\,z\in F\text{ 的到达步，任一方向 }m_z^p
                      \ge C_1 w(l/s)^\alpha\}\le C_2(R/l)^2 .
 \quad}                                                             \tag{3}
$$
$C_1,C_2$ 与 $v$、纪录无关。每一条被计路径只付一次。特别地，若能证明在某个同心分隔面首次进入的活端具有 $m_z^p\ge c w$ 的路径占固定比例，只要取固定足够小的 $l/s$，就有 $\pi(1)\lesssim J_0^2$。

## 体积场只需纪录上的一侧界

记 $M_\infty(t)$ 为齐次正场的磁化，$h_s=(s^3a_s)^{-1}$。在上述纪录上，只须考察满足
$$
       M_\infty(\tau h_s)\le w/2,\qquad J_0\tau\to\infty
                                                                    \tag{4}
$$
的子列和正数 $\tau=\tau_R$。例如 $M_\infty(h_l)\lesssim a_l$ 在全部半径上成立时，取 $l=\lfloor B s\rfloor$，固定 $B$ 足够大，以 $\tau=h_l/h_s$ 即可。更一般地，沿这些 $s$ 有 $M_\infty(h_l)\le C a_l$ 于某个
$$
           B s\le l\le s J_0^{\,\theta},\qquad
                 0<\theta<1/(3-\Delta)
$$
也足够，由正规变化的两尺度比较。可以使用[齐次场的反泡条件 (7)](../antibubble/scale.md#条件时间方差)，那里采用盒平均单位，与这里可比，W 下其 $L_l$ 有界。这个输入不需要正场的二阶矩质量界。

取 $v=\tau h_s\mathbf1_{Q_{\lfloor R/8\rfloor}}$。由[正场横核随场不增](../../lee/response.md#正场与分离源)及 Ward，
$$
  K(i,u)=m_i(u+v)-K(i,v)\ge w-M_\infty(\tau h_s)\ge w/2
                   \quad(i\in\operatorname{supp}v).
$$
因此
$$
                T=\pi(1)=K(v,u)\gtrsim \tau J_0^3.                 \tag{5}
$$
在 $\pi/T$ 下取一条贯穿。令 $n=\min\{s^{1/2},(\tau J_0)^{1/10}\}$，$l=\lfloor s/n\rfloor$。对每一条**预定**中径的 $s$ 厚方环，用 $O(n)$ 个 $l$ 厚的方环覆盖，(3) 给出
$$
 \Pr\{\text{环中某步的某一方向 }m_z^p>C_1 w n^{-\alpha}\}
                     \lesssim n^3/(\tau J_0)=o(1).                  \tag{6}
$$
若预先取 $\asymp J_0$ 道互不交的这种 $s$ 厚方环，则例外环的比例依概率趋零，允许观察以后选取通过点。特别对从内盒首次到达某座同心立方体的面时，(6) 涵盖只在该平面一侧有振幅削弱的前段。

在同一固定 $s$ 厚方环内放间距 $s$ 的格网，取 $O(J_0^2)$ 座半径 $3s$ 的体窗。由[全部磁矩的费用 (3)](marker.md#用一个正窗同时控制全部磁矩)求和，按 $\pi/T$ 取样后，以概率趋于一，每座窗、两方向的任一前段、任一固定精度的带号磁窗指数测试，余图与原图的误差一致趋于零。具体地每点权上界是 $c/(s^3a_s)$，固定每个 $c$，误差和的期望为 $O_c(1/(\tau J_0))$。改用间距 $l$、半径 $3l$ 的小体窗，取每点权上界 $c/(l^3a_l)$，窗数变为 $O(n^3J_0^2)$，仍有同样的消失结论。

因而在 (4) 下还要排除一类贯穿，它的全部这些局部磁矩几乎不变，所有到达步处的正场响应却远低于对应体窗的磁化。这一步尚未证明。

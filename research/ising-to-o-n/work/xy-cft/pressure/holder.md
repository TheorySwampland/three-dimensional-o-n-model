# 外部同向场各个标签的响应在盒内同时连续

**研究推导，待复核。** 取三维最近邻自由 XY，$\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。用[单普通腿与外部全场](../amplitude/face.md)的单位 $g_l=a_l^2=G_\infty(0,le_1)$ 为全格复二点，$b_l$ 为真二荷二点平方根，$d_l=b_l/g_l$。置 $\alpha=D_2-2\Delta>0$。有限自由子图在 $Q_R=[-R,R]^3$ 内有完整的原格普通边，外面允许任意减弱。任意非负第一轴场 $h$ 支在 $Q_R$ 外，分成任意多组标签 $h=\sum_\nu h^\nu$，可重叠。用 $W_r$ 表示全格在 $Q_r$ 外全固定为零角时的中心磁化，取
$$
           W=W_{\lfloor R/2\rfloor},\qquad
          1\le s\le R/20,\qquad W\le\epsilon_0 a_s .
$$
$\epsilon_0$ 固定充分小。设 $m_x=\langle X_x\rangle_h$，$K(x,i)=\langle Y_xY_i\rangle_h$，$X=\cos\theta,\ Y=\sin\theta$。则 $m_x\le W$ 于 $Q_{\lfloor R/4\rfloor}$。

## 结论

在 $x,i\in Q_{\lfloor R/8\rfloor}$，$r=1\vee|x-i|_\infty\le s$ 时，有
$$
 \boxed{\qquad
      \sum_\nu |K(x,h^\nu)-K(i,h^\nu)|
                 \le C W (r/s)^\eta
 \qquad}                                                           \tag{1}
$$
可取任意 $0<\eta<\alpha\cdot 2\Delta/(\alpha+2\Delta)$。条件不要求 $m_x$ 及 $m_i$ 可比。这里 $K(x,h^\nu)=\sum_j K(x,j)h^\nu_j$ 是将该组外角共同旋转的横向响应，也是[实际横向路](../arm/vacuum.md#记号与抽路)从 $x$ 到该组标记的质量。由 $Kh=m$，(1) 给 $m$ 的同阶连续性。若两点磁化均至少为 $cW$，两份路径到达的归一标签分布在总变差下也有同一幂次。特别可把每个场点都作为一枚标签。

## 一个三腿行列式的角导数

先取有限铁磁 XY 图。记 $z_x=e^{\mathrm i\theta_x}$，$C(P)=\langle z^P\rangle_h$，$G(x,w)=C(x-w)$，以点名表示单位荷。让 $\nu$ 组的场角以实速度 $p_\nu\in[-1,1]$ 改变，$\partial$ 为在零角处的导数。则
$$
 \begin{split}
     |G(i,w)m_x-G(x,w)m_i|&\le C(x+i-w),\\
     |\partial[C(i-w)C(x)-C(x-w)C(i)]|&\le3 C(x+i-w).
 \end{split}                                                       \tag{2}
$$
首式就是[四腿行列式](../arm/root.md#两个有限图不等式)，视场端为共同自由点 $\star$。第二式保留对每个标签的控制。

具体地，先在两项中都乘以同一零偏移配分的平方，归一分母的导数是零。按[两份流的和、差定向](../../switch/identity.md#定向数)展开。固定无向总重数及副本编号，给场边保留标签，和方向保持两层物理箭头，差方向将第二层反转。内部各顶点按给定散度取向，场端自由。补在 $\star$ 的总散度由其余点自动决定。两种乘积的和方向净荷均为 $x+i-w-\star$，定向数记作 $N$。两种差方向净荷为 $i-w-x+\star$ 与 $x-w-i+\star$。其定向数之差的绝对值不超过 $N$，因为[三种端配对公式 (2)](../../switch/identity.md#四个外腿)中三组数各为两种配对权之和。未求导时，逐重数差至多付 $N^2$，按原来重数权求和除回配分平方即得首式。

两个物理层在同样的场角上求导，所以只须在和方向对场边的带号速度求和。固定这张重图，把和方向在内部各点补三枚外腿，逐点均匀配对入出半边，场端不配对。任何不含外腿的场到场段都可公平反向，故其平均为零。余下至多三枚场端，速度绝对值至多一。于是和方向权的导数绝对值至多 $3N$，此处按[正荷的端角分配](../arm/rate.md#逐场边的比较)的同一计数，允许内部外腿有不同符号。这证明 (2)。

还有
$$
     \partial C(x)=\mathrm i \sum_\nu p_\nu K(x,h^\nu),\qquad
     |\partial C(x-w)|\le 2m_xm_w .                                \tag{3}
$$
首式直接微分。对第二式，在单层的定向展开中先按实色配对，复腿若互配则不贡献导数，场到场段的内积也在零角导数为零。若两枚复腿分别接到场，乘积的导数模至多为零角权的两倍。标出两条接场段，先抽第一条路，第二条在余图的磁化至多为原图磁化，故其质量和至多 $m_xm_w$，见[带场的复腿抽取](../amplitude/source.md#把二荷窗的矩带入正场)。由 (2)、(3) 对所有速度取上确界给
$$
 \sum_\nu |G(i,w)K(x,h^\nu)-G(x,w)K(i,h^\nu)|
                        \le 3 C(x+i-w)+4 m_i m_x m_w .             \tag{4}
$$

## 保留一根外腿的裂腿界

若 $r\le c_0 l,\ 1\le l\le s$，$w$ 与 $x$ 的距离为 $l$，则
$$
           0\le C(x+i-w)\le C_0 W g_l\, d_l/d_r .                  \tag{5}
$$
这一式允许把原有限图内部的任意边也先减弱。逐点预给的振幅削弱可吸入边和场，外腿取相应振幅因子，结论不变。

用 Ginibre 补齐全格，原场按零延拓。以下用 $C,G$ 表补全后的读数。以共同自由点 $\star$ 代表场端，置
$$
       U(a,b)=C(w+\star-a-b),\quad
       H_{uv}(a)=C(2a-u-v).
$$
有 $G_\infty(u,v)\le G(u,v)\le G_\infty(u,v)+m_um_v$。下界由 Ginibre，上界用横向二点随场不增和同号二点至多为磁化乘积。故 $G(w,a)\asymp g_l$ 于距 $x$ 不超过 $8r$ 之处。由[外场的三点上界 (1)](../amplitude/face.md#任意外场的六个半空间与二荷上界)，
$$
                    U(a,a)=H_{w\star}(a)\le C W b_l
                                     \qquad(a=x,i).
$$
在 $E=x+4r e_1+Q_r$，同样对 $a=x,i$ 有
$$
     H_{wz}(a)\gtrsim g_l b_r,\qquad
     C(w+z-a-v)\le C g_l (G_\infty(z,v)+g_r)
                                  \qquad (z,v\in E).
$$
第一项撤场后用[原格两枚近腿 (1)](../pole/lattice.md#结论)，近腿重合在 $a$，$c_0$ 取小。有界 $r$ 时沿有界格路移荷。第二项用普通 Wick。这里 $W^2\lesssim g_l$。

故[单段裂腿证明 (5)](../pole/split.md#二荷纪录处的一段)的条件齐全。具体以背景 $w-a$ 从 $\star$ 至 $a$ 抽[带背景开迹](../../switch/background.md#定理)，访问 $z\in E$ 计权 $1/H_{wz}(a)$，由两访及 Cauchy，
$$
 \begin{aligned}
    \left(\sum_{z\in E}U(a,z)\right)^2
        &\le 4 U(a,a)\sum_{z,v\in E}
                       U(a,z)\frac{C(w+z-a-v)}{H_{wz}(a)}\\
        &\le C U(a,a) |E|d_r^{-1} \sum_{z\in E} U(a,z).
 \end{aligned}
$$
以 $w$ 为共同锚点，$U(x,i)G(w,z)\le U(x,z)G(w,i)+U(i,z)G(w,x)$。对 $z$ 平均即得 (5)。可先在有限穷竭盒上用开迹公式，再对这些固定点取全格极限。若 $r/l$ 只在同一常数阶，则普通 Wick 已够。

## 返回全部外角响应

现在恢复初始子图。对 $r\le c_0 l$ 选 $w=x+l e_1$。因完整邻域和[留盒探针](../arm/transfer.md#保留软端占据)，对 $a=x,i$ 有
$$
                 |G(a,w)-G_\infty(a,w)|
                      \le C g_R+W^2\le C' g_s .
$$
事实上零场两点路离开完整盒的全格质量至多 $C g_R$，留盒路径在删去外边后质量只增。此外
$$
        |G_\infty(x,w)-G_\infty(i,w)|\le C g_l r/l .
$$
可用[分离核差分](../../ward/flux/chart.md)，也可用轴值对数凸及 $g_{l-r}\ge G_\infty(i,w)\ge g_{l+3r}$。令 $0<\alpha'<\alpha,\ 0<q'<2\Delta$。取 $l\le c_2 s$，$c_2$ 固定充分小，上述二点有 $G(i,w)\gtrsim g_l$。因各响应非负且和为 $m_i$，将 (5) 代入 (4) 得
$$
         \sum_\nu |K(x,h^\nu)-K(i,h^\nu)|
              \le C W\left[(r/l)^{\alpha'}+(l/s)^{q'}\right].
$$
这里用 $d_l/d_r\lesssim(r/l)^{\alpha'}$、$g_s/g_l\lesssim(l/s)^{q'}$。取 $l$ 为 $s(r/s)^{\alpha'/(\alpha'+q')}$ 的相邻整数。$r/s$ 小到使两个分离条件成立时，右端是 $C W(r/s)^{\alpha'q'/(\alpha'+q')}$，其它情况直接用 $2W$。这证明 (1)。

(1) 对一个给定小标签也成立，但误差尺度为所有外侧点同时固定时的 $W$。未将它替成任意小的目标响应。

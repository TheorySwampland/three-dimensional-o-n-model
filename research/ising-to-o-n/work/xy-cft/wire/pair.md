# 两枚任意弱端的普通桥以自身一访控制高阶时间

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。仍记 $g_s=a_s^2$ 为轴上全格复二点，$b_s$ 为轴上全格二荷二点的平方根，$\Gamma_s=s^3 b_s$。本页只需 W，不假设柱曲率上界。

有限原格子图在边长 $s$ 的立方格块 $Q$ 的 $Ls$ 邻域完整，$L$ 为充分大的固定数，外部可任意减边。初始用零场，也允许以下增广图。把所有非负纵场 $h$ 接到一枚共同自由点 $\star$ 作普通键，$\star$ 处也作配对。以下两种场均可用，$\epsilon$ 为充分小的固定数。

* $Q\subset Q_{\lfloor N/100\rfloor}$，$s\le N/1000$，$h$ 支在 $Q_N$ 外，$W_{\lfloor N/8\rfloor}\le\epsilon a_s$。
* 各点 $0\le h_i\le h_0$，全格齐次场磁化 $M(h_0)\le\epsilon a_s$。

用 $C$ 记这张零场图的归一荷矩，$G(x,y)=C(x-y)$，$\nu_{xy}$ 为普通桥，复单位，总质量 $G(x,y)$。任意两点 $x,y$，包括 $\star$、重合点和格块内点，都允许作端。写 $T_i$ 为实际耗时，$D_B=\sum_{i\in B}T_i$，$Z=D_Q/\Gamma_s$。置 $n=|Q|$ 及
$$
 \begin{aligned}
 A&=\frac{1}{n^2 g_s}\sum_{i,j\in Q} C(x+y-i-j),\\
 H&=\frac{1}{2\Gamma_s}\sum_{i\in Q} C(2i-x-y)
               =\int Z\,d\nu_{xy}.
 \end{aligned}
$$
最后一式用[一访切口](../pressure/mass.md#在原测度保留一条配对)。

## 结论

对任意固定 $p\ge1$，
$$
   \boxed{\quad
       A+\int Z^p\,d\nu_{xy}
         \le C_p H,\qquad H\le C G(x,y) .
        \quad}                                                       \tag{1}
$$
因而截断均值满足
$$
             \int\min(1,Z)\,d\nu_{xy}\asymp H .                     \tag{2}
$$
取 $B$ 遍历 $Q$ 中所有立方子格块，边长 $r(B)$。若 $p>1$，$0<d<(3-D_2)(1-1/p)$，则
$$
     \boxed{\qquad
       \int \left[\sup_B \left(\frac{s}{r(B)}\right)^d
                      \frac{D_B}{\Gamma_s}\right]^p d\nu_{xy}
                 \le C_{p,d} H .
     \qquad}                                                       \tag{3}
$$
在 (3) 右边用 $G(x,y)$ 时，可取任意 $p\ge1,\ 0<d<3-D_2$。各式允许两枚非负弱端逐标签加权。

## 两枚端点可在窗内或取场点

先核实[双窗到真二荷 (1)](../fractal/diagonal.md#结论)在此处给
$$
                              A\lesssim H .                         \tag{4}
$$
该文把 $x,y$ 设在大盒外。其从双窗合并到同点的一步不必假设这一点。下面列出对图及位置使用的全部条件。

1. 在 $Q$ 及所用固定倍数的邻域内有 $G(i,j)\asymp g_{1\vee|i-j|_\infty}$ 和 $\sum_{j\in Q}G(i,j)\lesssim n g_s$。下界用[留盒普通路](../arm/transfer.md#真实外端)及 Ginibre。上界用
$$
         G(i,j)=2K_h(i,j)+\langle z_i z_j\rangle_h
                \le G_\infty(i,j)+m_i m_j ,
$$
其中 $K_h$ 是原场的横向核，$m_i$ 是原场磁化。两种情形都有 $m_i\le\epsilon a_s$。
2. 对任意 $y$，内区每一点 $i$ 都有 $G(y,i)\gtrsim\operatorname{Av}_{j\in 2Q}G(y,j)$。原格端用[弱窗内的下界](../arm/transfer.md#真实外端)分别对 $K_h(y,i)$ 和 $m_i=K_h(i,h)$ 使用，再用
$$
          2K_h(y,i)+m_y m_i\ \ge G(y,i)\
                  \ge K_h(y,i)+m_y m_i .
$$
后一个下界由纵向关联的 Ginibre 得到。若 $y=\star$，只用 $m_i$ 的比较。此处也可直接在增广零场图用[好行及单点](../amplitude/point.md#三维窗)。
3. 三枚分离在尺度 $s$ 的本地点满足 $C(2i-u-v)\lesssim b_s g_s$。在第一种场用[内区三点 (2)](../amplitude/external.md#当地的三点)，第二种场先以 Ginibre 放大到全格齐次场再用[齐次场的局部估计 (2)](../pressure/net.md#同一尺度的输入)。固定 $i$ 时，分离的 $u,v$ 还有固定比例达到 $c b_s g_s$，只须用零场的[未动标记](../amplitude/late.md#一枚未动的标记)再增场。

因此可照[两次背景开迹](../fractal/diagonal.md#一枚普通近腿和任意弱外腿)操作。若 $x,y$ 与局部标签重合，可把 $x,y$ 各接一根新叶，叶边任取固定正强。叶子求积后每个标签只带一个固定正因子，$G$ 的内部读数不变，消去两因子即回到原式。这里仅在新增两叶的图上使用有限图交换和上列三项输入，叶边不参加任何原格比较。这样就得到 (4)。

## 同时保留两条弱链

在 $Q$ 上用[两枚弱端的相对矩 (1)](../../non-gaussianity/fourarm/pair.md#结论)，得
$$
  \int Z^p\,d\nu_{xy}
    +\frac1{n^2g_s}\int(\Theta/\Gamma_s)^p\,d\Pi
                        \lesssim_p A+H .                           \tag{5}
$$
$\Pi$ 是 $x,y$ 同取负号、两枚普通正端分别在 $Q$ 上求和的实路配对测度，$\Theta$ 是两链在 $Q$ 的总时间。此处沿用原证明，列明在增广图上需要的检查。

* 奇数个标记在尺度 $l$ 分离后，尚未使用过 $x,y$ 的局部中性表，$k$ 枚双荷、$j$ 枚普通腿，有上界 $C b_l^k a_l^j$。至多允许两枚额外的普通位置 $u,v$ 彼此过近时，若这两枚都计入 $j$，再乘 $1+G_\infty(u,v)/g_l$。这里所有位置都在 $Q$，除这一对外要求不同位置至少相距 $c l$。这是[最近距离的点态矩 (1)](../amplitude/external.md#混合点态矩中每单位净荷的外场费用)的净荷零情形。第二种场先补满格及增至齐次场，用[局部读数 (2)](../pressure/net.md#同一尺度的输入)及[中性字的辅助偶极 (4)](../amplitude/damage.md#逐点磁矩和全程上界)。具体地，三点中距离若为 $l'\le t$，用该文同一配偶分类给 $C(2i-u-v)\lesssim b_{l'}g_t$，所需二荷二点界在齐次场用[格层估计 (1)](../amplitude/layer.md)得轴向上界，一般位移可作三方向的同侧反射缩短。短偶极下界由撤场和原图完整邻域取得。辅助点只需取在 $Q$。
* 同时从两枚弱端读差向开迹，将它们与局部短偶极交换，左输出不含弱端，恰可用上述中性表。右输出遇到释放其他局部配对时，只恢复到初始增广图，所用上界是 $C g_l$ 和 $C b_l g_l$。相连的弱腿都留在右输出，若两条弱链都去一枚双荷，按原来的一访 $H$ 求和。反之保留 $\Pi$ 的至多两次计时。任一位置的未用标记因子都可以独立求和。这正是[两条弱链 (5)](../../non-gaussianity/fourarm/pair.md#右输出的两条弱链)。
* 两枚端点在格块内时不再接叶，直接处理原来的实路。在[奇数标记的分格](../../non-gaussianity/fourarm/pair.md#合并两种时间)中，把距两枚固定端不足 $l$ 的标记也列入失败。若因此产生的失败率大于固定常数，则一座子格承担固定比例。于是分离部分的时间切口完全不涉及重合。差向交换中用[逐枚标签](../../large-charge/dipole.md#输入和交换)，允许中性标签及零长开迹，右输出照常放开位置和，保留所有时间的原积分。这里即使 $x=y$ 也能保留两枚固定负腿。对在 $\star$ 的端无须排除任何标记。
* 尺度比较可取 $3/2<\rho<3$，有 $\Gamma_l/\Gamma_s\lesssim(l/s)^{3-\rho}$。故对充分大的奇数 $k$ 可使 $k(3-\rho)>15$，合并分格及以 $\Pi$ 的零次矩 $A$ 吸收其次矩的步骤不变。底层只用 $T_i\le1$，任一有限个有界 $s$ 上亦可直接用一访吸收高阶。因而 (5) 成立。

没有在接上共同自由点以后把 $\star$ 当作不配对的吸收端。特别，式 (5) 是增广图的完整普通桥估计。由 (4)、(5) 即得 (1) 第一式。再用 Cauchy，$H^2\le C G(x,y)H$。对 $Z>K$ 的部分有 $\int Z\mathbf1_{Z>K}\,d\nu_{xy}\le C H/K$，取固定大 $K$ 即得 (2)。

## 任一子窗

固定二进宽度 $r$。以有界重叠的边长 $\asymp r$ 的子格块族覆盖，使每个边长在 $[r,2r)$ 的子格块都被其中一座包含。把尺度截在 $s$，靠边格块取贴边平移。不论 $x,y$ 在什么位置，对族内每座 $B$ 都可直接用 (1)，因此
$$
       \sum_B\int D_B^p\,d\nu_{xy}
          \lesssim_p \Gamma_r^{p-1}\sum_B\int D_B\,d\nu_{xy}
          \lesssim_p\Gamma_r^{p-1}\Gamma_s H .
$$
这里小尺度 $a_r\gtrsim a_s$，初选的 $\epsilon$ 可保证全部子窗使用同一上界。取 $\rho>D_2$ 充分近使 $pd<(3-\rho)(p-1)$，即可跨尺度求和得 (3)。用更高次和零次插值即得以 $G(x,y)$ 计价的版本。

(1) 不控制 $0<p<1$ 的低阶矩，也没有给出命中概率的同阶上界。若 $H/G(x,y)$ 很小，路上时间只有小于 $\Gamma_s$ 的低阶这一情形尚未排除。

## 在场点首次停下

固定任意原格端 $y$，而 $x=\star$。$G(y,\star)=m_y$。按[共同自由点首次停下](../pressure/ghost.md#在共同自由点停下)，把增广普通桥截在初次到达 $\star$，得到原图上到全部纵场的实际横向路 $\mu_{yh,h}$。每个 $D_B$ 只会变小。以 $\mathbb E_*$ 记该路按真实 $m_y>0$ 的归一期望。故 (3) 给
$$
        \mathbb E_*\left[\sup_B\left(\frac{s}{r(B)}\right)^d
                 \frac{D_B}{\Gamma_s}\right]^p\le C_{p,d},
            \qquad p\ge1,\quad 0<d<3-D_2 .                          \tag{6}
$$
这里不需要窗内有一荷或二荷下界，也不要求 $y$ 接近完整空间。若普通外端的振幅已降，先把振幅吸入相邻边及该点场，最后乘回显式外腿的振幅，左边归一后不受影响。

沿用[余程估计](continuation.md)中的体窗均匀概率 $f$，$J=K_h(y,f)/(a_s m_y)$。当 $J\le1$ 时，对任意 $p\ge1,\ 0<\rho<1$ 有
$$
                  \mathbb E_* Z^p\lesssim_{p,\rho} J^\rho .        \tag{7}
$$
事实上[中间端换位](continuation.md#用真实横向核换一次端)先给一次矩上界，幂可任取小于一。第二种场也可用，所需的一枚普通腿上界在补满后的齐次场由[局部读数 (2)](../pressure/net.md#同一尺度的输入)及 Ginibre 给出。用 (6) 的高阶与一次插值即得 (7)。

若 $\sum_i f_i U_i\ge c b_s$，其中 $U_i=\langle z_i^2\rangle_h$，则对任意 $\delta>0$，
$$
          J\le C,\qquad
                \mathbb E_*\min(1,Z)\ge c_\delta J^{1+\delta}.      \tag{8}
$$
确实，[换腿下界 (3)](continuation.md#用真实横向核换一次端)只用 $m_i\lesssim a_s$ 作分母上界，及 $K_h(i,y)\gtrsim K_h(f,y)$。若 $m_i=0$ 则 $U_i=0$。所以 $\mathbb E_* Z\gtrsim J$，配合 (6) 就有 $J\le C$。再取 $p=1+1/\delta$，
$$
    \mathbb E_* Z
      \le (\mathbb E_*\min(1,Z))^{1-1/p}
                            (\mathbb E_*[Z+Z^p])^{1/p}.
$$
这给出 (8)，没有另要求真实一荷的逐点下界。此处不能在 (1) 中直接把 $H$ 换成首次停下的时间均值，因整桥还包括首达 $\star$ 以后从 $\star$ 出发的根闭路。

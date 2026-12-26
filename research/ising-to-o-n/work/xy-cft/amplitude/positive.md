# 齐次正场的角流面和在二荷截断以前有额外幂次

**研究推导，待复核。** 三维最近邻临界自由 XY，$0\le h\le1$ 为齐次正纵场，$G(x)$ 为零场点积二点，$g(t)=G(te_1)$。记正场磁化 $M$，同点二荷 $U=\langle z_0^2\rangle_h$。对角流相位 Hessian $L^{(h)}$，写
$$
             c_R(v)=\sum_{z\in\mathbb Z^2} e^{\mathrm i v\cdot z}
                                      L^{(h)}_{11}(R,z).
$$
不假设全格距磁极限。存在固定 $C,c>0$、$B<\infty$，使
$$
 \boxed{\qquad
            0\le c_R(v)\le C[L^{-c}g(2R)+ L^B U]
                     \quad (1\le L\le R^{1/10}).
       \qquad}                                                       \tag{1}
$$
特别有 $\epsilon,\eta>0$ 使
$$
          c_R(v)\lesssim R^{-\epsilon}g(2R)
                              +g(2R)^{1-\eta}U^\eta+U.              \tag{2}
$$
若 $U=o(g(2R))$，则面和相对零场二点趋零。到 $g(2R)\asymp U$ 的截断处，(2) 还没有进一步的幂降。截断后仍可使用[实际横向核 (3)](../charge/stiffness.md#保留带场横向核)。

## 先区分直接路和两个接场端

在过零层的镜面折叠，记 $r_i,s_i$ 为[物理直配 (3)](local.md#镜面使用)的两种定向比，$2m_i$ 为合并入射度。$r_i\ge s_i$ 由[开放概率比较](../arm/orientation.md#单图的开放概率)在顶点加一枚自环。对 $R\le n\cdot i\le R+4L$，$n=e_1$，写 $G_*=g(2R)$。以下期望依[短块约定](spacing.md)先固定位置、取对称自由穷竭的上极限。对每个固定整数 $k\ge0$，
$$
 \begin{aligned}
        \mathbb E[(1+m_i)^k(r_i-s_i)]&\lesssim_k G_* ,\\
        \mathbb E[(1+m_i)^k r_i s_i]&\lesssim_k U .
 \end{aligned}                                                       \tag{3}
$$
第二项把两张方向表都换源，得到单侧物理二荷，度数矩由[固定荷重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)支付。第一项保留物理直配。读完它以后，余图中两端的度数矩一致有界；直配本身逐路撤场，再放回同图真空，按两端源的同一重数界给出 (3)。普通边和本点场强和有界足够。

对 $|i-j|\le3L$，由[两套同向场的条件重叠](share.md#不同开迹和两种重叠)及 Cauchy，记正场点积与同号矩为 $C_{ij},M_{ij}$，有
$$
       C_{ij}M_{ij}\le U,\qquad M^4\le U,\qquad
                       hM\lesssim U .
$$
第二项用一次、二次重叠，第三项用[等温线](thermal.md#结论)。第一项中的两套图均为完整的正场模型，不是此处带镜面的折叠。对 $i\ne j$，
$$
          \mathbb E[(1+m_j)r_i s_j]\lesssim U+G_*^2.                \tag{4}
$$
确实忽略度数因子时，变回原图得到 $C_h(i+j-\bar i+\bar j)$。若 $\bar i$ 直接接到 $\bar j$，先抽这条路再按 Ginibre 放大其余两枚同号端，至多为 $C_{\bar i\bar j}M_{ij}\le U$。若接到 $i,j$ 之一，付零场镜距二点乘 $M^2$，至多 $C(G_*^2+U)$。若 $\bar i$ 接场则四腿均接场，至多 $M^4$。度数矩和以前一样先按整个荷表支付。跨面普通二点在当前短块中统一用[相对差分 (1)](../../large-charge/relativegradient.md)。$i=j$ 时由 (3)。

## 高点附近的另一高点

取 $D=x_0+Q_L$，$n\cdot x_0=R+2L$，$\ell=\lfloor L^{1/4}\rfloor$，高点阈值 $t=L^{-\gamma}$，$\gamma>0$ 充分小。仍称高点为坏点，若在距离 $\ell$ 至 $2L$ 有另一个高点。把所有场端并到额外的镜面点 $\star$，$\eta$ 在此处的平衡自动成立。以 $E_\ell^c$ 表 $\eta$ 的过 $i$ 闭迹达到距离 $\ell$ 或在此前使用场边。则
$$
    r_i r_j\le a(i+j)+\Pr_\eta(E_\ell^c\mid\text{重数})
           \qquad(\ell\le |i-j|\le2L)
$$
由[逐重图比较](balance.md)。第一项的期望至多 $C(G_*^2+U)$，因为转回原图为 $C_h(i+j-\bar i-\bar j)$，直配都须跨镜面，其余每腿配场。对第二项保留 $r_i$ 倾斜，并分解为物理 $i-\bar i$ 的两类配对。

只在 $r_i\ge t$ 上估计。两个接场端的费用至多 $\mathbb E[s_i\mathbf1_{\{r_i\ge t\}}]\le U/t$。直接相连时可以去掉高点限制。$E_\ell^c$ 只读过 $i$ 闭迹到出盒或接到场边为止，在这些位置另作 $\eta$ 配对，仅需局部有向重数。由[撤场比较 (2)](local.md#两枚插入之间直接相配)和[零场镜像根 (1)](collar.md)，
$$
       \mathcal D_h(\mathbf1_{E_\ell^c})
                 \lesssim G_*[\ell^{-c_1}+\ell^3(M^2+hM)] .
$$
特别 $\ell^3 M^2 G_*\lesssim \ell^3(G_*^2+U)$。在 $r_i$ 倾斜下对两项用 Markov，对 $a(i+j)$ 求和，得到
$$
     \mathbb E[r_i\mathbf1_{\{i\text{ 坏}\}}]
        \lesssim t^{-2}\big[L^3(G_*^2+U)+G_*\ell^{-c_1}+U/t\big].
                                                                         \tag{5}
$$
这里没有用局部重数决定 $r_i$；先分出两个接场端，才在直接项中去掉非局部条件。

## 分组时保留高点条件

对 $D$ 内既高又不坏的点，沿 $\alpha$ 的开迹用每组 $L$ 次通过作[间隔计数](spacing.md#在开迹上分组)。末组可能提前接到场边；这样的每组至多覆盖 $C\ell^3$ 枚不同候选点，最后一枚场边的普通端在 $x_0+Q_{2L}$ 内。每点场边副本均值至多 $2hM$，故末组对平均的贡献至多 $C\ell^3 U$。其它组的每一次通过发生在距某枚高点至多 $L$ 的位置，必须保留这个条件。因此
$$
 \begin{aligned}
   \frac1{|D|}\sum_{i\in D}
                 \mathbb E[r_i\mathbf1_{\{i\text{ 高且不坏}\}}]
       &\lesssim \ell^3 U+\frac{\ell^3}{L}\sup_{j\in x_0+Q_{2L}}
           \mathbb E[m_j r_j\mathbf1_{\{j+Q_L\text{ 有高点}\}}]\\
       &\lesssim\ell^3 U+\frac{\ell^3}{L}\left[
                    G_*+\frac{L^3}{t}(U+G_*^2)\right].
 \end{aligned}                                                       \tag{6}
$$
末步先对 $r_j-s_j$ 用 (3)，再对 $s_j$ 保留高点条件并用 (4)。抛弃该条件会产生 $M^2$ 级的额外费用。

低点用 $r_i^2\le r_i s_i+t(r_i-s_i)$。高点同样分出 $r_i s_i$，只对 $r_i(r_i-s_i)$ 付 (5)、(6)。加度数权 $1+m_i$ 时，对 $m_i>L^\delta$ 的部分用 (3) 的高阶矩付 $CL^{-1}G_*$；其余乘 $1+L^\delta$。取 $\gamma,\delta$ 充分小，由 $\ell\asymp L^{1/4}$、$G_*\lesssim1/R$ 及 $L\le R^{1/10}$，得到
$$
         \frac1{|D|}\sum_{i\in D}\mathbb E[(1+m_i)r_i^2]
                              \lesssim L^{-c}G_*+L^B U .              \tag{7}
$$
所有指数都可取固定数。

按[整面角流 (4)](../arm/orientation.md#角流面和)及[从边到点](seam.md#从边到点)，$c_t(v)+c_{t+1}(v)$ 由该高度的条件平方乘度数上界控制。谱矩 $c_t(v)\ge0$ 随正整数 $t$ 不增，所以在使用 (7) 时，应把窗口放在 $R$ **以前**，使每一层都控制 $c_R(v)$。具体用 $R-4L$ 代入以上估计，固定倍的取整由 $L\ll R$ 和相对差分支付；$L$ 在上端时可先减半。于是得 (1)。

若 $U\le G_*$，取 $L$ 与 $\min(R^{1/10},(G_*/U)^{1/(B+c)})$ 同阶，得到 (2)。若 $U\ge G_*$，直接取 $L=1$。这个比较在 $U$ 很小时保留了零场的严格幂次，但没有证明在全部 $R,h$ 上可以同时只付 $C U$ 和 $C R^{-\epsilon}g(2R)$。

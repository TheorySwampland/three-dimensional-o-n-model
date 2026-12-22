# 有序点的弱场耗尽长柱的角响应

沿用[平板](slab.md)记号。三维最近邻单位球面模型，$2\le N\le4$，固定 $\beta>0$ 使 $m=m_*(\beta)>0$。横截面 $B$ 为周期矩形，面积 $M$，两边和柱长 $n$ 同阶。把时间 $0,n$ 两层都固定在第一轴 $X$，内部每点有 $h X$ 场。记
$$
  \gamma_{n,h}(B)=
  \left.\partial_{\theta_0}\partial_{\theta_n}
            \log Z(\theta_0,\theta_n;h)\right|_{(0,0)}
$$
为只转两个硬端的混合导数，旋转平面相同。$h=0$ 时等于 $t_n(B)$。以下为研究推导，待复核。

## 结论

若 $h\to0$ 且 $hn^2\to\infty$，则
$$
             \boxed{\qquad \frac nM\gamma_{n,h}(B)\to0 .\qquad}       \tag{1}
$$
更精确地，给每层 $j$ 的端点或场腿角速度 $\lambda_j=j/n$，以总角曲率中两腿都是内部场的部分为 $V_{\rm int}$，全部为 $V$。有
$$
        \boxed{\qquad
           \frac nM V_{\rm int}\longrightarrow\rho,\qquad
           \frac nM V\longrightarrow\rho,\qquad \rho=m^2/A_T .
             \qquad}                                                 \tag{2}
$$
$A_T$ 是所选纯态的单横向牛顿核系数。这里 (1) 也等价于固定 $C$ 先取 $h=C/n^2$、$n\to\infty$ 的上极限，再令 $C\to\infty$ 得零，利用 $\gamma_{n,h}$ 随 $h$ 不增。结果对有界长宽比一致。关键是对 (2) 的两项分别取界，避开弱场下带两个硬端的全图相关长度估计。

## 一　分段上界

给定对齐的有限场腿 $a,b,\ldots$，腿 $a$ 在点 $x_a$，强度 $h_a$。写 $K$ 为对齐时与 $X$ 正交的一个单位坐标的二点。二阶角代价为
$$
        V(\lambda)=\tfrac12\sum_{a,b}h_a h_b K(x_a,x_b)
                                  (\lambda_a-\lambda_b)^2 .
$$
这是共同旋转和混合导数公式，每一项非负。按[逐行比较 (3)](row.md#一保留一组场中的指定行)的同一取极限法允许其中的硬端。特别有 $V\ge V_{\rm int}+\gamma_{n,h}$。

取固定整数 $k\ge2$。在 $k$ 的倍数层添场锁定到该层角速度。按[源场单调性](../../ising-ii/vector.md#对源强的-rayleigh-比较)及[圆周版本](../../lee/phase/rayleigh.md)，$V$ 只增不减。各段独立计费。长 $k$ 的一段，两硬端之间的混合导数不超过 $t_k(B)$，因为 $K$ 随场逐项不增。所有至少含一只内场腿的项，把以这只腿为起点的整行相加，权至多为 $h$，由 $K h_{\rm tot}=m(h_{\rm tot})$ 及磁化至多一。故该段的代价至多
$$
                  (k/n)^2(t_k(B)+hk M).
$$
尾段用 $t_j(B)\le\beta M/j$。固定 $k$ 送 $n\to\infty$，得到 $\limsup nV/M\le k s_k$。取 $k\to\infty$ 用[平板刚度恒等式 (1)](slab.md#结论)，即得所需上界。

## 二　在小盒内取回体二点

写 $K_h$ 为全格齐次场横向核。对半径 $r$ 的格点盒 $Q_r$，将 $Q_{2r}$ 的内边界锁在 $X$，盒中仍有同一个 $h$，记所得横向核为 $K_h^+$。有
$$
 \boxed{\quad
  0\le K_h^+(x,y)\le K_h(x-y),\qquad
  h^2\sum_{x\in Q_r,\ y\in Q_{2r}}
                  [K_h(x-y)-K_h^+(x,y)]\le C_\beta r .
 \quad}                                                              \tag{3}
$$
第一项对 $x,y\in Q_{2r}$。先取包含此盒的更大周期图，在边界加场 $w X$。由原有各点场 $h$ 得
$$
 h\sum_y(K_{\rm old}-K_{\rm new})(x,y)
   = (K_{\rm new} w)(x)+m_{\rm old}(x)-m_{\rm new}(x)
   \le (K_{\rm new} w)(x).
$$
左边各差非负。对 $x\in Q_r$ 乘 $h$ 求和，右边至多为仅含 $Q_r$ 的 $h$ 与边界 $w$ 两组时的相对角曲率，因可撤去其它场。由内外角差在两盒间线性插值，此曲率至多 $C_\beta r$。具体地将两组场角固定到零，格点换元后每边的二阶接触项至多 $\beta$ 乘角差平方，再扣掉非负方差。令边界场趋于无穷，送大图到全格，即得 (3)。全格极限在固定 $h>0$ 下唯一，见[正场选态](../../continuity/face.md)。

## 三　两只软腿的下界

固定小 $\delta>0$，取 $r=\lfloor\delta n\rfloor$，使两倍盒都能放进周期横截面。把柱内去掉两端各 $3r+2$ 层后的区域用互不重叠的 $Q_r$ 平铺，余条舍去，保留总点数至少 $(1-C\delta)Mn$。每个小盒的 $Q_{2r}$ 均在硬端之间。只保留第一只腿在这些 $Q_r$ 内，第二只腿相对位移 $z$ 满足 $|z|_\infty\le D/\sqrt h$ 的项，$D$ 固定。因 $r\sqrt h\to\infty$，第二只腿在相应 $Q_{2r}$ 内。为下界这些项，可分别在各自两倍盒加锁，$K$ 逐项不增，所得就是 (3) 的 $K_h^+$，不必同时对不同盒加锁。

用 (3) 比较，每个盒的损失至多为 $C_\beta r D^2/(h n^2)$，因为角速度差的平方至多 $D^2/(h n^2)$。故
$$
       \frac nM V_{\rm int}\ge
        (1-C\delta)\frac{h^2}2
           \sum_{|z|_\infty\le D/\sqrt h} z_1^2 K_h(z)
                        -\frac{C_\beta D^2}{h r^2}.
$$
最后一项趋零。由[正场位移律及二阶矩 (1)](../../continuity/warm.md)，依次送 $n,D\to\infty$、$\delta\downarrow0$ 得下界 $\rho$。这证明 (2) 和 (1)。

同一证明允许两条周期边远大于 $n$，只需每条都至少为 $n$ 的固定正倍数。还允许把两硬端接到其它图，只要固定后外部看不到内部。此时 (1) 只计从这段内部提供的混合导数。

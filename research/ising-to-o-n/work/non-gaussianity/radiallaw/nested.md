# 一枚混合三荷对任意三个尺度的普通反端

**研究推导，待复核。** 采用[混合三荷反射上界](moving.md)的三维最近邻、偶周期磁化率端点、W 及二进可积牛顿纪录 $r\ll s$，$s g_s/(r g_r)\to1$。固定有限 $N\ge3$。尺度表中任意两个不同档 $i<j$ 都要求 $i/j\to0$；表可任意长，先固定其长度。各档在 $[r,s]$ 内。
沿用 $x_i=c_i/c_r$，$c_i=b_i/(\sqrt2 g_i)$，包含 $x_r=1$。$p=p_r$ 是 $r$ 级的非负光滑概率窗。$h_i$ 是各档中心牛顿势一的反端，按该页 (3) 后定标。首档 $R=h_r$ 用径向光滑壳使其势在格点缩放到连续后，在 $0$ 和 $p$ 的整个支撑上为一，壳与这两处都有正间隙。

记
$$
   Q(f_1,f_2,f_3)=
      \frac{\langle z_0^2 z_p\bar z_{f_1}\bar z_{f_2}\bar z_{f_3}\rangle}
                 {6c_r},\qquad
    H_{ij}=\frac{Q(h_i,h_j,h_j)}{x_i x_j}\quad(i\le j),\qquad
    H_{ji}=H_{ij}.
$$

## 结论

各 $H_{ij}$ 一致有界，对任意 $i\le j\le k$，
$$
    \boxed{\quad
       \frac{Q(h_i,h_j,h_k)}{x_i x_j}=H_{ij}+o(1).
    \quad}                                                         \tag{1}
$$
尤其 $H_{ii}=q_i$，其中 $q_r\to1$。$j<k$ 时允许把 $h_k$ 换成任意距原点正比 $k$ 的真点除以该点到原点的普通二点。

在 $i<j$ 时，若 $W=\delta_w/V(0,w)$，$w$ 距原点正比 $j$，还可读
$$
   \boxed{\quad
         \frac{Q(h_i,W,W)}{x_i x_j c_j}=H_{ij}+o(1).
        \quad}                                                      \tag{2}
$$
故[偏离检验](deviation.md#结论)中 $h_i$ 所得的 $e_i/x_i$ 恰是 $H_{ij}+o(1)$，外端取 $j$。若 $r,j$ 另满足该处双弱秩一条件，则
$$
                   H_{rj}=(1+2 b(r,j))/3+o(1) ,
$$
其中 $b(r,j)$ 指同号缩窗系数，区别于格上的二荷轴值 $b_j$。

## 真外点的初值

以下用任意非首档 $j$ 为观察单位。写 $g=g_j,\ c=c_j$，令
$$
      U=z_0/\sqrt g,\quad D=U^2,\quad P=z_p/\sqrt g,\quad
      T=\sqrt g\,z_{h_i},\qquad Z_i=D P\bar T,\qquad i<j .
$$
大写 $A,B$ 代表距原点正比 $j$ 的正磁腿 $z_y/\sqrt g$。$\Sigma$ 为距原点正比 $j$ 的坐标镜面，$\Theta$ 含共轭，$J=\Theta\bar U$。$C_0$ 表物理期望。

先有
$$
        C_0(Z_r\bar J^2)\lesssim c^2 .                              \tag{3}
$$
事实上[双弱共用单位 (1)](joint.md#结论)与[单窗接入上界](bound.md#结论)在 $r,j$ 两端使用，内真二荷付 $b_r$，两枚磁窗 $p,R$ 合起来付常数，外端两枚真点共同付 $b_j^2/b_r$，再除 $g^2$ 即得。选内盒的固定倍数覆盖 $R$ 的壳即可。

先暂定 $i<j$ 已有
$$
              C_0(Z_i\bar J^2)\lesssim c^2 x_i                     \tag{4}
$$
且可对任一上述真点 $J$ 使用。先对 $i=r$ 应用以下推导，得到 (1) 的首档版本，再在最后一节得到一般的 (4)。

## 净二荷的反射界

有
$$
 \begin{aligned}
   &\|U\|_\Sigma\asymp1,\qquad \|D\|_\Sigma\asymp c,\qquad
       \|D P\|_\Sigma\lesssim c x_j,\\
   &\|U\bar T\|_\Sigma\lesssim1,\qquad
       \|D\bar T\|_\Sigma\asymp c_i,\qquad
              C_0(D\bar T\bar A)\asymp c_i .
 \end{aligned}                                                      \tag{5}
$$
首行来自[混合三荷 (1)](moving.md#结论)。次行第一项用普通配对；确实内侧 $U,\bar T$ 的二点趋于一，$\bar T$ 跨面总质量是 $O(g/g_i)$。末式由[经过近根的一枚更远腿](deviation.md#一根更远的腿)的单弱通量即得，内单位改用 $i$。其正底也给中间项的下界。中间项上界在 $U\overline J$ 背景上加 $U,\bar T,\overline J,\Theta\bar T$，用[四标签三角](../../large-charge/labelexchange.md#三角不等式)，
$$
   \|U\|_\Sigma\|D\bar T\|_\Sigma
       \le\|D\|_\Sigma\|U\bar T\|_\Sigma
                  + C_0(D\bar T\bar J)
       \lesssim c_i .
$$
末步用[普通增长](../twoplane/regular.md#结论)给出的 $c\lesssim c_i$。

在 $D\,\Theta D$ 背景上加 $P,\bar T$ 及二者反射，得
$$
  \|D\|_\Sigma\|Z_i\|_\Sigma
     \le\|D P\|_\Sigma\|D\bar T\|_\Sigma
                     +C_0(Z_i\bar J^2)\lesssim c^2 x_i .
$$
因 $x_j c_i=c x_i$，有
$$
                         \|Z_i\|_\Sigma\lesssim c x_i .              \tag{6}
$$

若 $A,B$ 均在隔开原点的一张坐标面外且留正间隙，则
$C_0(Z_i\bar A\bar B)\lesssim c x_i$，只须对普通两腿用反射 Cauchy。一般位置也有
$$
                   C_0(Z_i\bar A\bar B)\lesssim c x_i .             \tag{7}
$$
确实配 $D\bar T\bar L$，$L$ 为同样距原点正比 $j$ 的辅助普通腿，在 $D\bar T$ 背景上移动 $P$，伙伴只能是 $\bar A,\bar B$。由 (5) 及四标签三角，
$$
     C_0(Z_i\bar A\bar B)\lesssim
          C_0(Z_i\bar A\bar L)+C_0(Z_i\bar B\bar L).
$$
取有限步过渡，使每对相邻方向都有同号的一个坐标且保持正间隙，见[双腿的同一过渡](patch.md#辅助偶极)。这就给出 (7)。

现在只取与 $U$ 在镜面同侧、离面有正间隙的 $A$。由四标签三角同号版及[加反腿界](moving.md#一枚或两枚反腿的范数)，
$$
           \|D\bar T\bar A\|_\Sigma
             \le 2\|D\bar T\|_\Sigma\|D\bar A\|_\Sigma/
                        \|D\|_\Sigma
             \lesssim c_i .
$$

在 $D\bar T\,\Theta(D\bar T)$ 背景上加 $P,\bar A$ 和两份反射，得
$$
 \begin{aligned}
  \|D\bar T\|_\Sigma\|Z_i\bar A\|_\Sigma
       &\le\|Z_i\|_\Sigma\|D\bar T\bar A\|_\Sigma+E,\\
             E&=C_0(Z_i\bar A\bar J^2 T'),\qquad T'=\Theta\bar T .
 \end{aligned}
$$
将 $E$ 与 $C_0(D\bar T\bar J)$ 配对，冻结 $D,\bar T,\bar J$，移动 $T'$。伙伴只能是 $\bar A,\bar J$。于是
$$
 \begin{aligned}
     E\, C_0(D\bar T\bar J)
     \le{}&2C_0(Z_i\bar J^2)\, C_0(D\bar T\bar J\bar A T')\\
           &+2C_0(Z_i\bar A\bar J)\,\|D\bar T\|_\Sigma^2\\
    \lesssim{}& c^2 x_i c_i+c x_i c_i^2 .
 \end{aligned}
$$
首行第二因子用 $\|D\bar T\bar A\|_\Sigma\|U\bar T\|_\Sigma$；另两项分别是 (4) 和 (7)。两次除以 $c_i$ 量级的分母即有
$$
                      \|Z_i\bar A\|_\Sigma\lesssim c x_i .           \tag{8}
$$

## 两个普通点

在 (6)–(8) 下，按[三个普通点时的单极](moving.md#远端单极)的同一证明有
$$
       \frac{ C_0(Z_i\bar A\bar B)}{6 c x_i}
            = H_{ij} G(a)G(b)+o(1)                                 \tag{9}
$$
于互离紧区上局部一致，$a,b$ 是按 $j$ 定标的位置。两普通点均距原点正比 $j$，(7) 排除它们之间的单极，(8) 允许单独反射一枚普通点。普通窗积分亦由 (7)，所以常数正是 $H_{ij}$ 且一致有界。在六张很远但固定倍 $j$ 的坐标面上，
$$
                   \frac{ Z_i \sqrt g\bar z_{h_j}}{6 c x_i}
$$
有一致反射范数界，外核的单极系数是 $\lim H_{ij}$。按[一根腿传递](contract.md#一根腿放到更远壳)即有 (1)。此处 $i=j$ 的情形另由[移动三荷的单腿 (4)](moving.md#结论)，$i=j=r$ 的情形用[偏离检验中 $Q(R,R,S)$](deviation.md#一根更远的腿)，$i=j=k=r$ 则是固定几何的磁链。

按[真外点的径向替换](point.md#在外尺度换成径向球平均)，可在 (9) 中将两枚相同的径向普通窗取在 $w$ 附近很小固定比例的格球上，再把其平方换成 $\bar J^2/c$。换窗误差由 (6) 及反射 Cauchy 给出，按 (9) 单位为 $o(1)$。径向窗到原点的势与 $w/j$ 的牛顿势相同，得到 (2)。若内外另有秩一条件，则 $H_{rj}$ 的值按 (2) 及[直接时间的读数](deviation.md#两根最远腿)即得。

## 在首档上冻结一枚真外点

只剩 (4) 的一般情形。令 $r<i<j$，仍用上述 $W$。由 (3) 已经完成首档 $r$ 的推导，因此
$$
     Q(R,R,W)\to1,\qquad
     Q(R,h_i,W)\lesssim x_i,\qquad
     Q(R,W,W)\lesssim x_j c_j .
$$
固定 $W$ 后 $Q(\cdot,\cdot,W)$ 至多有一个正方向。确实冻结 $z_0^2,z_p,\bar z_W$ 后对其余反端作两次求系数，由[同号实根性](../traceaxis/direction.md#任意固定正号表)即可。在 $R$ 的正交补上用 Cauchy 得[两根剩余腿的乘积界 (9)](../reconnect/tower.md#通量与分段)，即
$$
            Q(h_i,W,W)
                    \le\frac{2 Q(R,h_i,W) Q(R,W,W)}{Q(R,R,W)}
                    \lesssim x_i x_j c_j .
$$
换回 (4) 的单位正是所需。全页每次只对所取的三个尺度及额外首档使用共同估计，不涉及对档数增加的误差求和。

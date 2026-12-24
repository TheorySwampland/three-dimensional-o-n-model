# 用张量三荷之和支付中心时间的方差

**研究推导，待复核。** 三维最近邻零场单位球面铁磁模型，固定有限整数 $N\ge3$，取[周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送偶周期热力学极限。用[四荷接触](contact.md)的 $f,B,R,A,D$，即 $0\le f\lesssim R^{-5/2}$，支于 $Q_{CR}$，$B\subset\{f_i\ge c R^{-5/2}\}$，
$$
      X=\sqrt2\,s^1,\qquad z=s^1+\mathrm i s^2,\qquad
      D=\langle X_f^2\rangle^2-\langle X_f^4\rangle/3,\qquad
      A=\frac1{4!}\sum_{i\in B}\langle z_i^4\bar z_f^4\rangle .
$$
记
$$
       C_h(i,j)=\frac{\langle z_i^h\bar z_j^h\rangle}{h!},
       \quad C_0=1,\quad G=C_1,\quad
       H_R=1+\sum_{x\in Q_{2CR}} C_3(0,x).
$$
可放大 $C$ 使支撑直径的最大范数不超过 $2CR$。则不要求 W 或二荷纪录，有
$$
 \boxed{\qquad
       (A/R)^2\lesssim D\sqrt{H_R},\qquad
              \sum_{R=2^j}\frac1{\sqrt{H_R}}
                              \sup_{f,B}(A/R)^2<\infty .
       \qquad}                                                       \tag{1}
$$
若 $\limsup Rg_R>0$，记 $g_R=G(0,Re_1)$，$c_R=b_R/(\sqrt2g_R)$，$b_R^2=2C_2(0,Re_1)$，则
$$
           H_{2^n}\lesssim 1+\sum_{j=1}^n c_{2^j}^4=o(n).
                                                                    \tag{2}
$$
事实上一般情形也有 $H_R=o(\log R)$。下面的有限图估计同时处理任意带场强度。关键是给一个标记点加入独立的反号源，先求掉所有场腿，再选反号源的大小。

## 有限图的三种接法

在任意有限零场铁磁单位球面图取 $f\ge0$、$t\ge0$，置 $w_i=G(i,f)$、$P(t)=\langle e^{tX_f}\rangle$。对 $m\ge1,\ 0\le r\le m$，定义
$$
 B_{m,r}(i,j;t)=\frac1{P(t)}
   \sum_{l\ge0}\frac{(t^2/2)^l}{l!}
       \left\|\Pi[(i,j)^{m-r},(i,f)^r,(j,f)^r,(f,f)^l]\right\| .
$$
桥以 $X$ 为单位，指定编号配对，质量只除一次真空配分。$m=4$ 即[三种质量](../plateau/tilted.md#三种质量)的记号。取 $u=w_i w_j$，有
$$
  \boxed{\quad
       B_{m,r}(i,j;t)
         \lesssim_m u^r\sum_{h=0}^{m-r}
                            C_h(i,j)(t^2u)^{m-r-h}.
           \quad}                                                   \tag{3}
$$
特别在 $t=0$，右侧只余 $C_{m-r}u^r$ 乘常数。这里 $m$ 固定。$i,j$ 可以重合。没有关于磁窗方差或磁亏损的假设。

先取 $u>0$，各有正权的窗位于同一连通图，退化情形用连续性。给 $a>0,\ a\ge t$、$x>0$，令
$$
        Z=x\bar z_j+\sqrt2\left(a s_f^1
                                 +\mathrm i\sqrt{a^2-t^2}\ s_f^3\right),
                \qquad q=x\delta_j+(a/\sqrt2) f .
$$
用[同纵轴的实稳定逼近](../../continuity/cone-source.md#实铁磁图)，对 $0\le k\le m$ 考察 $\langle z_i^k e^{v Z}\rangle$。此处 $Z$ 属于锥内。按平面荷，每次加一枚正端，原点根的重数恰增加一，$k$ 次首系数为 $\langle z_i^k\bar z_q^k\rangle/k!$。按[逐枚交错](marked.md#一根实参数上的交错)，去掉原点幂和首系数后，在有限逼近中各 $1+\lambda_l v^2$ 的根参数降序逐个不增。于是取 $v=1$ 再送逼近，
$$
       \langle z_i^m e^Z\rangle
             \le \frac{\langle z_i^m\bar z_q^m\rangle}{m!}
                                          \langle e^Z\rangle .
                                                                    \tag{4}
$$

没有标记时，按双线性内积，
$$
        \langle e^Z\rangle=\left\langle
                \exp\big((a/\sqrt2)z_f+
                          (t^2/(\sqrt2 a))\bar z_f+x\bar z_j\big)
                                                 \right\rangle.
$$
两边的 $f$ 与 $f$、$f$ 与 $j$、$j$ 与 $j$ 这三种收缩分别相同，故等式成立。$x=0$ 时正是 $P(t)$。用[单号方向的对数导数](../plateau/row.md#有限图)，
$$
                 \langle e^Z\rangle/P(t)\le e^{x a w_j/\sqrt2}.
$$
用[钉点后的同号源 (2)](../reconnect/pin.md#钉点后的同号源)在 $i$ 处逐枚分出接到 $f$ 的臂，得
$$
        \frac{\langle z_i^m\bar z_q^m\rangle}{m!}
                      \lesssim_m
             \sum_{h=0}^m C_h(i,j) x^h(a w_i)^{m-h}.
$$
常数可以取与 $N$ 无关，因分出一枚时 $\kappa/(\kappa+l)\le1$，$\kappa=N/2$，$l$ 是已保留的标签数。

反之，在 (4) 左侧，所有配对的颜色因子非负，保留 $x^m$ 项。两枚点的同类腿不能互接；若每处都有 $r$ 枚标签接向 $f$，颜色因子各为 $a/\sqrt2$，另有 $l$ 对 $f$ 互接。与[复方向的计数](../plateau/tilted.md#复方向储存任意多根磁腿)相同，得
$$
       \frac{\langle z_i^m e^Z\rangle}{P(t)}
          \ge x^m\frac{m! (a^2/2)^r}{(m-r)!(r!)^2}\,
                            B_{m,r}(i,j;t).
$$
取 $x=1/(a w_j)$，置 $z_*=a^2u$，合并即得
$$
       B_{m,r}\lesssim_m u^r
                 \sum_{h=0}^m C_h(i,j) z_*^{m-r-h}
                                  \quad(z_*\ge t^2u,\ z_*>0).       \tag{5}
$$
写 $l=m-r$，简记 $C_h=C_h(i,j)$。$C_{h+1}/C_h$ 不增，因为 $\sum C_h z^h/h!$ 有负实根的多项式逼近，见[负根乘积](../symmetric/root.md#结论)或直接用[平面荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)。当 $l>0$ 取 $z_*=\max(t^2u,C_l/C_{l-1})$，$h>l$ 的各项至多 $C_l$。若取到第二个数，$h<l$ 的各项亦至多 $C_l$。$l=0$ 可直接送 $z_*\to\infty$。由此得 (3)。

## 正好需要三次传播的部分

在三维应用中记 $H=H_R$，$s=t^2/2$。把[横向二点](../plateau/row.md)写作 $K=K_{ij}(t)$，在 $i,j\in B$ 用 $u\lesssim R^{-1}$。写 $B_r=B_{4,r}$。由 (3)，
$$
     B_1\lesssim R^{-1}
             \left(C_3+(s/R) C_2+(s/R)^2G+(s/R)^3\right).
$$
若 $K\le s/R$，用[三种质量 (2)、(5)](../plateau/tilted.md#头两阶)中的 $a^2=RK$，得 $B_1\lesssim R^{-1}K^3\le R^{-1}(s/R)^2 K$。取零时用极限。若 $K>s/R$，上式最后的 $(s/R)^3$ 也至多 $(s/R)^2 K$。因此
$$
     \sum_{i,j\in B} B_1(i,j;t)
                   \lesssim R^2(H+s+s^2).
$$
这里用 $C_2\le G^2$，$G$ 的行和为 $O(R^2)$、平方行和为 $O(R)$，$K$ 的行和为 $O(R^2)$。充分大的有限偶周期盒常数可统一，因固定 $R$ 后只需原图有限多个二点、三荷值以及[带场逐行估计](../plateau/row.md#在三维盒内求和)。

对另外两项直接用 $B_r\lesssim R^{-r}K^{4-r}$，故
$$
      \sum_{i,j\in B} (B_1+t^2 B_2+t^4 B_3)\lesssim R^2(H+s^2).
$$
于是[中心时间二阶矩](contact.md#读数的二阶矩)中 $\log(2R)$ 可换成 $H$。该页其余各步不变，给
$$
            A/R\lesssim s D+\sqrt{D(H/s+s)} .
$$
取 $s=\sqrt H$。若 $sD>1$，直接用 $A/R\lesssim1$，否则平方。由[体积磁窗的绝对可和](window.md)得 (1)。

## 三荷级数

沿轴及全格均有 $C_3\le C_2^{3/2}$，也有 $C_3\le C_2^2/G$，来自上述相邻比。由[二荷轴值消失](charge.md)和反射 Cauchy，在最大绝对坐标的中面反射，有 $C_2(0,x)\le C_2(0,|x|_\infty e_1)$，从而 $C_2(0,x)=o(|x|^{-2})$，逐壳求和即得 $H_R=o(\log R)$。若 $\limsup Rg_R>0$，按[全部充分大半径的比较](../plateau/drift.md#全部充分大的半径可用)，$G(0,x)\asymp1/r$，$C_2(0,x)\lesssim c_r^2/r^2$ 在 $r\le |x|\le2r$ 一致，故第二个上界给 (2)。这里的结论仍允许四荷响应在某些尺度很小。

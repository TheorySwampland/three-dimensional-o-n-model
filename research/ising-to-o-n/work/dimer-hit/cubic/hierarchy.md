# 层次球面模型的迹方差与磁化凹性

## 构造与结论

固定整数 $N\ge2$，写 $d=N-1$。每个有限零场铁磁单位球面模型附一个指定非负窗口 $U$，记
$$
                    S_U=\sum U_i s_i .
$$
从单点配任意正权开始，交替使用以下操作。

1. 取独立直和，各个指定窗口可分别乘任意正数，合并成新的指定窗口。
2. 保持窗口不变，乘上 $\exp(t|S_U|^2/2)$，$t\ge0$，即把每个非对角耦合增加 $t U_i U_j$。

允许任意有限多步及固定点数下的有限极限。该类包括任意大小的均匀全连接块以及在不同层分别取不同强度的树状分块。窗口与构造一起指定。

加向量场 $y\cdot S_U$，$r=|y|,\ z=r^2/2$。对实列 $V$ 定义
$$
 \begin{gathered}
       \mathbb E_y S_V=y\,g_V(z),\qquad
       f=g_U,\quad h=-f',\quad c_V=-g_V',\\
       R_V(z)=\mathbb E_y|S_V|^2-|\mathbb E_y S_V|^2 ,
 \end{gathered}
$$
其中撇号对 $z$ 求导，零处取连续延拓。只要 $U\ne0$，便有
$$
              \boxed{\qquad
              h>0,\qquad -R_V'\ge d\,\frac{c_V^2}{h}
                   \quad (z\ge0,\ V\text{ 任意实列}).
              \qquad}                                                 \tag{1}
$$
特别地，沿指定场的磁化 $M(r)=r f(r^2/2)$ 在 $r\ge0$ 上凹。取 $V=U$ 时，(1) 的余量正是 $-M''(r)/r$，此处 $M$ 的导数取实变量 $r$。零场下还得到 $S_U$ 与任意有符号窗口的四阶比较，
$$
 \frac2N\langle S_U\cdot S_V\rangle^2
        -\operatorname{Cov}(|S_U|^2,|S_V|^2)
                  \ \ge\ N d\,\frac{c_V(0)^2}{h(0)} .                \tag{2}
$$
因为 $g_V(0)=\langle S_U\cdot S_V\rangle/N$，对 $R_V$ 在零处微分，用旋转不变性即可。

本页的方程与[树上高斯标记的热方程](../tree-heat.md#热方程)共用实向量热流。这里的起点是单位自旋，平方修正中使用径向的一阶导数 $h$，因而对 $V=U$ 可读出纵向磁化的凹性。

## 单点与直和

单点的磁化为 $M(r)=U_1 L(U_1 r)$，$L$ 是单位场方向的单点均值。$L(r)/r$ 递减且二阶平方场导数严格正，可由[单点极点式](balance.md#单点的极点展开)得到，该式的级数证明对 $N=2$ 也成立。于是 $h>0,\ h'<0$。由[球面单点方程](star-bundle.md#单点与角度)，$L''(r)<0$ 于 $r>0$，其与 $r$ 的比在零点有严格负极限。该证明只用了 $N\ge2$。单点的 $V$ 总是 $U$ 的倍数，故 (1) 成立。

直和时 $R_V,h,c_V$ 都是各块的相应量之和。带权 Cauchy 不等式给
$\sum c_j^2/h_j\ge(\sum c_j)^2/\sum h_j$，故 (1) 及 $h'<0$ 在直和下保持。缩放 $U\mapsto aU$ 时，
$g_V(z)\mapsto a g_V(a^2z),\ f(z)\mapsto a^2 f(a^2z)$，
$R_V(z)\mapsto R_V(a^2z)$，也保持结论。

以下证明第二个操作保持 $h>0,\ h'<0$ 和 (1)。暂时所有 $U_i>0$，且开始时 $-M''(r)/r>0$，这些严格条件也将保持。


## 热方程

以点表示对增加耦合的参数 $t$ 求导。记
$$
      \Lambda(y,v,t)=\log\mathbb E_0
                 \exp(y\cdot S_U+v\cdot S_V+t|S_U|^2/2).
$$
$v$ 是独立的向量外场，$\mathbb E_0$ 为本次增加前的零场律。于是
$$
              \dot\Lambda=\tfrac12\Delta_y\Lambda+
                               \tfrac12|\nabla_y\Lambda|^2 .
$$
在 $v=0$，$\nabla_y\Lambda=yf,\ \nabla_v\Lambda=yg_V$，
$\Delta_v\Lambda=R_V$。略去下标，置
$$
  \alpha=N/2,\quad
  \mathcal L=z\partial_z^2+(\alpha+1+2zf)\partial_z,\quad
  \ell=g-2zc,\quad K[V]=-R_V'/2 .
$$
用 $K[U,V]$ 表示极化。求导给
$$
 \begin{aligned}
          \dot g&=\mathcal L g+fg,\qquad
          \dot f=\mathcal L f+f^2,\\
          \dot c&=\mathcal L c+c'+(3f-2zh)c+hg,\\
          \dot h&=\mathcal L h+h'+(4f-2zh)h,\\
          \dot K[V]&=\mathcal L K[V]+(2f-2zh)K[V]
                      +2\ell K[U,V]+2d z c^2 .
 \end{aligned}                                                       \tag{3}
$$
为核对末式，混合 Hessian $\nabla_y\nabla_v\Lambda$ 的横向与纵向特征值分别为 $g,\ell$。故
$$
  \dot R_V=(\mathcal L-\partial_z)R_V+\ell^2+d g^2,\qquad
  2 K[U,V]=-\ell'+d c=(N+2)c+2z c'.
$$
再对 $z$ 微分即得。上述量均在 $z=0$ 解析，来自球面对称和外场的绝对收敛级数。

## 高场边界

在 $t$ 的任一固定紧区间内，令 $r\to\infty$。一致地有
$$
 \begin{aligned}
   g_V&=\frac{\sum V_i}{r}
                  -\frac{d}{2r^2}\sum_i V_i/U_i+O(r^{-3}),\\
   R_V&=\frac d r\sum_i V_i^2/U_i+O(r^{-2}) .
 \end{aligned}                                                       \tag{4}
$$
各余项允许任意固定有限次 $r$ 导数，每次多衰减一幂。这里取 $V$ 遍历一个有界集。

说明所需的一致性。固定场方向 $e$，主贡献来自全部 $s_i=e$。在每个点附近用切向坐标 $u_i$ 参数化
$$
       s_i=e(1-|u_i|^2/2)+u_i\sqrt{1-|u_i|^2/4},\qquad u_i\perp e .
$$
提取 $e^{r\sum U_i}$ 后外场恰为精度 $rU_i$ 的独立高斯。剩余作用及坐标密度在原点附近光滑、正，任一有限阶导数在所用的紧区间上一致有界。用固定光滑截断隔开该邻域，外部积分及其各阶导数相对主项指数小。在内部对剩余函数作 Taylor 展开，令 $u_i=\xi_i/\sqrt r$，奇次项的高斯积分消失。导数可在缩放前插入额外的 $-\sum U_i|u_i|^2/2$ 幂，故余项按所述方式衰减。于是
$\mathbb E(1-s_i\cdot e)=d/(2rU_i)+O(r^{-2})$，横向协方差的首项由独立高斯给出，纵向方差只在次阶出现。这证明 (4)。

令 $U_*=\sum U_i,\ n$ 为点数。特别地
$$
     h=\frac{U_*}{r^3}-\frac{dn}{r^4}+O(r^{-5}),\qquad
     h'=-\frac{3U_*}{r^5}+O(r^{-6}),\qquad
           3h+2zh'=\frac{dn}{r^4}+O(r^{-5}).
$$
因此以下标量符号在充分大 $z$ 上一致严格。矩阵
$$
         H[V]=K[V]-\frac d2\,\frac{c_V^2}{h}
$$
也在充分大 $z$ 上一致地有
$$
 H[V]=\frac d{2r^3}\left[\sum V_i^2/U_i-\frac{(\sum V_i)^2}{U_*}\right]
                    +O(r^{-4}) .
$$
首项特别在 $U^\perp$ 上严格正，余项的算子范数一致趋零。


## 标量符号

记 $p=-h'$，$B=3h+2zh'=-M''(r)/r$。由 (3) 直接计算，
$$
 \begin{aligned}
     \dot p&=\mathcal Lp+2p'+(6f-6zh)p+6h^2,\\
     \dot B&=\mathcal L B+(4f-6zh)B+d p .
 \end{aligned}                                                       \tag{5}
$$
先对 (3) 的 $h$ 方程用标量最大值原理，再依次用 (5)。三者初始严格正，并已知在高场端一致严格正，故全程 $h,p,B>0$。具体可截至有统一正右边界的有界 $z$ 区间，每个方程用 $\epsilon e^{-Ct}$ 作严格下解，$C$ 取大于零阶系数绝对值的上界，再取小的 $\epsilon>0$。在 $z=0$ 若出现首次接触，一阶右导数非负且其系数严格正，二阶导数系数为零，仍然矛盾。特别地，
$$
                        H[U]=B/2>0 .                                 \tag{6}
$$

## 矩阵的零方向

置 $q=c/h$。对 $c^2/h$ 用二阶链式法则，
$$
 (\partial_t-\mathcal L)(c^2/h)
       =(c^2/h)'+(2f-2zh)c^2/h+2cg-2zh(q')^2 .
$$
结合 $H[U,V]=K[U,V]-dc/2$ 与 $\ell=g-2zc$，(3) 给出
$$
 \boxed{\quad
    \dot H[V]=\mathcal L H[V]+(2f-2zh)H[V]
       +2\ell H[U,V]+d h\left[z(q')^2-qq'-\frac{h'}{2h}q^2\right].
 \quad}                                                              \tag{7}
$$
末项对一般列未必非负，下面仅在需要的方向上计算。

若 $H[U,V]=0$，则
$$
                 3c+2zc'=0 .
$$
在 $z>0$ 处置 $a=-zh'/h$。由上式 $zq'=(a-3/2)q$，故 (7) 中的方括号等于
$$
       \frac{q^2}z\left[(a-3/2)^2-(a-3/2)+a/2\right]
            =\frac{q^2}z\left[(a-7/4)^2+11/16\right]\ge0 .
$$
若 $z=0$，则 $c=q=0$，直接代入 (7) 的方括号也是零。

现在令 $P$ 为到 $U^\perp$ 的正交投影，取
$$
                      H_\epsilon=H+\epsilon e^{Ct} P .
$$
这一选择保证 $H_\epsilon[U,V]=H[U,V]$。初始 $H_\epsilon$ 由 (6) 严格正定。由高场展开，在 $U$ 方向的正对角项为 $r^{-4}$ 阶，其与正交补的交叉项是 $O(r^{-4})$，正交补的对角块在大 $r$ 时有正下界为正常数乘 $r^{-3}$。因此 $H$ 在大 $r$ 时已一致正定，可在有界 $z$ 区间内检验首次退化。

假设首次退化，取零方向 $V\ne0$。此时 $PV\ne0$ 且 $H[U,V]=0$。在 (7) 中把左边和前两个右端项的 $H$ 换成 $H_\epsilon$，右边还需加上
$$
                      (C-2f+2zh)\epsilon e^{Ct}|PV|^2>0
$$
其中 $C$ 取得充分大。交叉项为零，方括号非负，空间导数项在最小点非负，含 $z=0$ 的右侧情形。因此时间导数严格正，矛盾。令 $\epsilon\downarrow0$ 证明 (1)。

固定点数下取有限极限时，矩阵不等式可先写为
$-hR_V'\ge d c_V^2$ 通过极限。对非零非负 $U$，极限中仍有 $h>0$。事实上由[实场的锥管逼近](../../continuity/cone-source.md)在指定轴限制，$Z(r)=\mathbb E e^{r e\cdot S_U}$ 是偶整函数，可用仅有纯虚零点的偶多项式局部一致逼近。也可先用单轴实根逼近再以 $r,-r$ 的乘积逼近 $Z(r)^2$。因而 $f$ 有正的单极展开及可能的非负常数项，证明与[单点极点展开](balance.md#单点的极点展开)相同。有界自旋给 $f(z)\to0$，而 $\mathbb E|S_U|^2>0$ 给 $f(0)>0$，故至少存在一个有限极点，$h>0$。


## 以整块为中间读数

有一个直接的[平行路径推广](star-bundle.md)。取 $N\ge3$，保留两端 $p,q$。允许其间有任意两端铁磁网络，另加若干互不相交的内图。第 $i$ 张内图带指定窗口 $U_i$，按本页开头规则得到。内图各自只通过
$$
                   (a_i s_p+b_i s_q)\cdot S_{U_i},\qquad a_i,b_i\ge0
$$
接触两端。于是对任意实系数
$$
                 S=v_p s_p+v_q s_q+\sum_i v_i S_{U_i},
$$
有
$$
    \operatorname{Cov}(s_p\cdot s_q,|S|^2)
        \le\frac{1-g}{N+g}(\mathbb E S\cdot V_+)^2
          -\frac{1+g}{N-g}(\mathbb E S\cdot V_-)^2 ,                    \tag{8}
$$
其中 $g=\mathbb E(s_p\cdot s_q),\ V_\pm=(s_p\pm s_q)/\sqrt2$。这里 (8) 只测试各块指定窗口本身及两端的组合，(1) 则允许单块内的任意测试列。

**证明。** 先对各块 $U_j>0$、两臂全正的情形证明。在[一条路径的比较](star-bundle.md#一条路径的量)中将单点替为整块。取 $x=1+s_p\cdot s_q,\ r_0=(a-b)^2/(2ab),\ z=ab(x+r_0)$。该块的条件均值是 $(a s_p+b s_q)l(x)$，其中 $l(x)=f(ab(x+r_0))$。条件方差的迹是 $R(x)=R_U(ab(x+r_0))$。本页证明的凹性与严格性给
$$
         R'(x)<d l'(x)<0,\qquad
                     l(x)/(-l'(x))>2(x+r_0) .
$$
后者因为 $f(z)+2z f'(z)$ 是纵向方差，严格正。该块外场配分的单极展开由上面的实根逼近给出，
$$
                  l(x)=\frac1{ab}\sum_{k}\frac1{x+r_k},
                        \qquad r_k>r_0 ,
$$
每个 $r_k$ 来自块配分在 $z$ 变量上的负零点，按重数计。这就给出[单点与角度](star-bundle.md#单点与角度)所需的全部性质，包括 $-l'$ 递减、$-(x+r_0)^2 l'$ 不减及该文的 (5)。余下[区间反演与合并](star-bundle.md#两个差商的乘积)仅使用这些性质、块的角权对数导数为 $ab l(x)$ 和给定端点后各块独立。因此原证明逐步适用。取极限包含剩余情形。

同一论证也适用于任意有限零场铁磁内图与指定非负方向，只要另知该方向的纵向磁化曲线凹。若只知非严格凹性，在上面的方差迹导数和全图结论中用非严格号即可。

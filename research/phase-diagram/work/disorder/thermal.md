# 同号二阶亏损的传播与温度方向的幂次

研究推导，待复核。三维最近邻铁磁单位球面 $N\ge3$，固定正紧逆温区间。记
$$
       S(\beta)=\sum_x G_\beta(x)/N,\qquad
       S_h(\beta)=M_\beta(h)/h,\qquad
       \ell(s)=\log(2+s).
$$
$G$ 为零场偶周期局部极限的点积，$M_\beta(h)$ 为齐次正场 $hX$ 的纵轴均值。$S=\infty$ 时其负次幂取零。本文得到两项温度估计。
$$
 \boxed{\begin{aligned}
   S_h(\beta)&\ge c\min\{S(\alpha),
                  (h+|\beta-\alpha|)^{-6/11}\},
                       &&0<h\le1,\\
   |S'(\beta)|&\le C S(\beta)^{23/8}\ell(S(\beta))^{1/4},
                       &&S(\beta)<\infty .
 \end{aligned}}                                                     \tag{1}
$$
第二行在有普通导数处成立，下文还证明局部 Lipschitz 界，故至少几乎处处适用。两条中的常数只依赖温区和分量数。特别，
$$
 \boxed{\begin{aligned}
   S(\beta)&\ge c\,\operatorname{dist}(\beta,\mathcal D_N)^{-6/11}
                   &&\text{在发散集附近},\\
   s&\longmapsto s^{-15/8}\ell(s)^{-1/4}
                   &&\text{与 }S\text{ 复合后关于温度 Lipschitz}.
 \end{aligned}}                                                     \tag{2}
$$
第二条的意义在于控制两个接近但磁化率相当的温度，不只与发散集作比较。两项都改进任意分量的[平方倒数](../../../ising-to-o-n/work/periodic-threshold/inverse.md)及[对数改进](extent.md#温度方向)。三、四分量在此温度问题上已有更好的[一次倒数](../../../ising-to-o-n/work/phase-diagram/reciprocal.md)。

## 第一项和可和处的邻域

先在偶周期盒工作。取 $T_h(i,j)=\langle Y_iY_j\rangle_h$ 为横向核，$S_h$ 等于其行和。由[两窗比较 (1)](../../../ising-to-o-n/work/periodic-threshold/factor.md#有限图结论)分别用于单点与一键、两键，再按相对位置求和，得
$$
   |\partial_\beta M(h)|\le C S_h,\qquad
                0\le\partial_\beta^2 p(\beta,h)\le C S_h,            \tag{3}
$$
$p$ 为每点对数配分。第二式包括零场。这里任一端标记至多按常数重数计入。
积分第一式的对数形式 $|\partial_\beta\log S_h|\le C/h$，并用[场强积分 (3)](extent.md#在另一个齐次场上估计)的证明，得
$$
 \begin{aligned}
   S_h(\beta)&\ge e^{-C|\beta-\alpha|/h}S_h(\alpha),\\
   0\le S_h(\alpha)^{-11/5}-S(\alpha)^{-11/5}&\le C h^{6/5}.         \tag{4}
 \end{aligned}
$$
第二式在有限图的零场量用其实际行和，故两式直接传至体极限。以 $h+|\beta-\alpha|$ 代替场强，再用 $S_h$ 随 $h$ 不增，即得 (1) 第一行。若新场强超过一，直接用横向对角项的统一下界。取 $h\downarrow0$，得到 (2) 第一行，发散集附近的温区可先稍扩大。

特别，令 $s=S(\beta)<\infty$，则
$$
       S(\alpha)\asymp s\qquad
                       (|\alpha-\beta|\le c_0 s^{-11/6}) .          \tag{5}
$$
确实先将第一项的两温度交换来比较，取 $c_0$ 小到使距离项乘常数后超过 $2s$，再反向比较。下文在这个邻域内积分，所有用到的 $S(\alpha)$ 均可在上界中换为 $Cs$。

## 同号二阶导数

下文先固定一个 $S(\beta)=s<\infty$ 的温度，省去 $\beta$。沿实齐次场写
$$
       D_h(i,j)=T_h(i,j)-\operatorname{Cov}_h(X_i,X_j),\qquad
       d(h)=\sum_j D_h(o,j),\qquad A(h)=\sum_j\sqrt{D_h(o,j)} .
$$
则
$$
 \boxed{\begin{aligned}
  &0\le D_h(i,j)\le 2T_h(i,j),\qquad
          d(h)=-h S_h'\le C h^{6/5}s^{16/5},\\
  &\left|\frac{d}{dh}\left(\frac{d(h)}{h^2}\right)\right|
                          \le 2 A(h)\,\frac{d(h)}{h^2}.
 \end{aligned}}                                                     \tag{6}
$$
首行见[同号二阶和均值亏损 (2)–(5)](probe.md#混合二阶导数的平方根)，齐次场直接将[微分式 (2)](average.md#有限图的微分式)除以体积。为证次行，仍取 $z=X+\mathrm iY$，写 $Z(p,q)$ 为加源 $p z+q\bar z$ 的有限配分。令
$D(i,j)=-\partial_{p_i}\partial_{p_j}\log Z$，在 $p=q=h\mathbf1/2$ 时即为 $D_h$。由总荷平衡，
$$
              D(i,j;cp,c^{-1}q)=c^{-2}D(i,j;p,q).
$$
故在该点
$$
           (\partial_h-2/h)D_h(i,j)
                        =\sum_k \partial_{p_k}D(i,j).
$$
右侧只有同号源的三阶对数导数。用[实稳定三阶界 (4)](stable.md#实稳定多项式的两个局部界)，其绝对值至多
$$
                  2\sum_k\sqrt{D_h(i,j)D_h(i,k)D_h(k,j)} .
$$
对 $j$ 求和，将含 $j$ 的两个平方根用 Cauchy，恰得到 $2d(h)A(h)$。这证明有限图上的 (6)。也可直接使用次行在两个正场之间积分所得的双向指数比较。固定闭正场区间时，$d,A$ 的求和尾由原有[指数行和 (4)](../../../ising-to-o-n/work/periodic-threshold/interior.md#横向核在磁化率尺度的指数尾)及 $D\le2T$ 一致控制，故两种积分式都传到体极限。特别 $d$ 在正场上局部绝对连续，(6) 的次行至少在几乎处处成立。

## 比通常平方根和稍长的实场区间

记 $L=\ell(s)$，取
$$
           b=c_1 s^{-31/16} L^{-5/8},\qquad 0<c_1\le1 .
$$
常数充分小使 $b\le 1/4$，且 $b\le c_0 s^{-11/6}/8$。以下按 $s$ 充分大叙述，在有界区间内可用[原平方倒数](../../../ising-to-o-n/work/periodic-threshold/inverse.md)。由[指数尾 (1)](extent.md)，对 $0<h\le b$，在 $|x|_\infty>C_1 s L^{2/3}$ 的区域上 $\sqrt{D_h(0,x)}$ 之和可压到 $s^{-8}$，只须 $C_1$ 充分大。事实上 $S_h\le s$，尾界的长度至多 $C s L^{-1/3}$，再作加权 Cauchy 即可。其余区域按点数及 (6) 得
$$
 \begin{aligned}
   A(h)&\le C s^{3/2}L\sqrt{d(h)}+s^{-8}
         \le C s^{31/10} L h^{3/5}+s^{-8},\\
   \int_0^h A(v)\,dv&\le C h/b .
 \end{aligned}
$$
其中 $s^{31/10} L b^{8/5}=c_1^{8/5}$。因此 $d(h)/h^2$ 在零点有极限 $d_*$，且
$$
         0\le d_*\le C s^{16/5} b^{-4/5},\qquad
         |d(h)/h^2-d_*|\le C s^{16/5} b^{-4/5}\, h/b .             \tag{7}
$$
这里先将 (6) 的指数比较用于 $b$ 和任意更小正场，使 $d(h)/h^2$ 一致有界，再由局部绝对连续及导数的可积上界取极限。不要求 $d_*$ 严格正。

取体增压和二次商
$$
         P(h)=p(\beta,h)-p(\beta,0),\qquad W_h=2P(h)/h^2 .
$$
由 $S_h'= -d(h)/h$、$P'(h)=h S_h$ 两次积分，得
$$
 \begin{aligned}
      |W_h-s|&\le C s^{16/5} h^{6/5} &&(0<h\le1),\\
      |W_h-s+d_* h^2/4|
                &\le C s^{16/5} b^{6/5}(h/b)^3 &&(0<h\le b).        \tag{8}
 \end{aligned}
$$
第一行只用 (6) 首行。在 (5) 的整段温度上，(7)、(8) 都可用同一个 $b$、同一个上界 $s$ 的常数倍，因为 (6) 及指数尾只用到 $S(\alpha)\le Cs$。当然 $s,d_*$ 在 (8) 的绝对值内须换回当前温度的实际数值。

## 用压强消去四次项

记温度窗半宽 $w=c_0s^{-11/6}$。在整个窗中，
$$
        |\partial_\beta W_h|\le C s/h,\qquad
        \operatorname{Lip}(\partial_\beta W_h)\le C s/h^2.           \tag{9}
$$
第一式将 (3) 首式按场积分即可，第二式用其后式。可先在任意固定正场上对温度积分，再送体积。正场趋零后，零场一阶温度导数仍由[平移不变态的分类](../../../ising-to-o-n/work/continuity/sphere.md)唯一确定，因此第二式中涉及零场压强的部分也成立。更具体地，正场能量的一阶导数界至多 $C S_h\le Cs$，在固定窗内一致，能量本身在每个温度趋向零场值，故零场能量亦为 Lipschitz。

对温度上的 $C^{1,1}$ 函数 $F$，若整窗有 $|F|\le E$ 且 $\operatorname{Lip}(F')\le U$，则内半窗有
$$
                   |F'|\le C(\sqrt{EU}+E/w) .
$$
用长度 $\min(w/2,\sqrt{E/U})$ 的割线即可。取 $0<t\le w$，用在 $W_t-W_{t/2}$，由 (8) 的首行和 (9)，得到
$$
       |\partial_\beta(W_t-W_{t/2})|
                     \le C s^{21/10} t^{-2/5}.                     \tag{10}
$$
确实 $E=C s^{16/5}t^{6/5}$，$U=C s/t^2$，因 $t\le w$ 有 $E/w\le C\sqrt{EU}$。取一列 $w,w/2,\ldots$ 到首次 $t_*\le b$ 为止。由 (9) 第一式起步，对 (10) 求几何和，得到 $W_{t_*}$ 与 $W_{t_*/2}$ 的温度导数上界均为
$$
                 C s^{21/10} b^{-2/5}
                       \le C' s^{23/8} L^{1/4}.
$$

再令 $R_t=(4 W_{t/2}-W_t)/3$。在 $t\le b$ 时，(8) 第二行的二次项消去。对 $R_t-R_{t/2}$ 取
$$
              E=C s^{16/5} b^{6/5}(t/b)^3,\qquad U=C s/t^2 ,
$$
得到
$$
         |\partial_\beta(R_t-R_{t/2})|
                   \le C s^{21/10}b^{-2/5}(t/b)^{1/2}.
$$
因此 $R_{2^{-j}t_*}\to S$ 时，内半窗的一阶导数也一致收敛，特别 $S$ 在可和开集上有连续一阶温度导数，得到 (1) 第二行。此处的几何可和正是保留 (6) 次行的用途。

最后，$s^{-15/8}\ell(s)^{-1/4}$ 的导数绝对值在 $s$ 有统一正下界时至多 $C s^{-23/8}\ell(s)^{-1/4}$。在可和开集的每个连通分支内复合即得一致 Lipschitz。发散点处由 (4) 可知复合函数连续取零，分支之间经发散点连接即可。这就证明 (2)。

## 有限周期配分的一段无零区

同号二阶式还可反向使用。若 $s=S(\beta)<\infty$，则对这一 $\beta$ 的所有充分大偶周期盒，齐次场配分函数 $Z_\Lambda(h)$ 在复圆盘
$$
               |h|<c_2 s^{-31/16}\ell(s)^{-5/8}                     \tag{11}
$$
内无零点。常数仍在逆温正紧区间内统一，所需的体积起点可依赖 $\beta$。同一半径缩小固定倍后，可允许逐点任意方向的复向量场。

为证此，先将上面的 $c_1$ 减小。由对 $A(b)$ 的界及其周期收敛，可以使所有充分大体积的 $b A_\Lambda(b)\le1/4$。取 $q=b\mathbf1/2$，让 $p=r q$，其中 $r$ 为实数。记此时的同号二阶核为 $D_{ij}(r)$。在从 $r=1$ 向左尚未遇零的区间里，Rayleigh 比较及三阶界仍成立，因为只在实稳定逼近的实点上使用固定 $q$ 的同号源。因而
$$
       D_{ij}(r)\ge0,\qquad
       |\partial_r D_{ij}(r)|
            \le b\sqrt{D_{ij}(r)}\sum_k\sqrt{D_{ik}(r)D_{jk}(r)} .
$$
写 $A_r=\sum_j\sqrt{D_{oj}(r)}$，则
$$
           A_r\le A_1+(b/2)\int_r^1 A_v^2\,dv .
$$
可以先在被微分的平方根中加一个正数，积分后送零。由平移不变，$A_1=A_\Lambda(b)$。Riccati 比较给 $-1\le r\le1$ 上 $A_r\le 2A_1$，一直到可能的首个零点前。配分对数的二阶导数是 $-(b^2/4)|\Lambda|\sum_jD_{oj}(r)$，绝对值有界，有限体积不可能在这个区间首次到零。

总荷平衡给 $Z(r q,q)=Z_\Lambda(b\sqrt r)$，在 $r<0$ 取纯虚平方根即可。因此齐次虚轴上 $[-\mathrm i b,\mathrm i b]$ 无零，再由 Lee–Yang 得到 (11)。对逐点复向量场，采用[实盒到复盒的二元证明](stable.md#实盒到复盒)。在该文 $x$ 坐标下，若每处复向量范数至多 $b/12$，则分别处理实虚部。写实部、虚部分别为 $u,v$，令 $e_0$ 是每点的时间轴。以 $u+b e_0/2$ 与 $b e_0/2-u$ 作两方向，其和是 $b e_0$。二元实稳定行列式表示表明 $Z(u)$ 不为零，因为 $u$ 是这两方向之差的一半，对角线无零区间含 $[-1,1]$。此步也说明实表在逐点范数小于 $b/3$ 时无零，因为 $|u_0|+|u_{\rm sp}|\le\sqrt2 |u|< b/2$。再以 $u$ 作基点、$c=b e_0/12+v/2,\ d=b e_0/12-v/2$ 作两方向。$c,d$ 落在锥内，且 $|u+\lambda(c+d)|$ 的逐点范数在 $|\lambda|\le1$ 时至多 $b/4$。同一行列式表示按 $+\mathrm i c,-\mathrm i d$ 插入，得 $Z(u+\mathrm i v)\ne0$。每次均先在实稳定多项式逼近上使用已知实段的紧性，再由 Hurwitz 或零点连续性对缩小后的开盒取极限。这里仅需各固定有限体积的逼近，不要求其收敛速度与 $s$ 无关。

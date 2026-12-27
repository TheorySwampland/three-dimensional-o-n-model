# 用三轴分色同时保留一刀或两刀

**研究推导，待复核。** 采用[各圈的参数](clockmap.md#结论)的三维零场最近邻球面、三四分量、偶周期磁化率端点同温周期极限、W、$3/2<\rho<2$ 宽二荷纪录、向外幂及合格图。可换成[完整盒](hall.md#结论)的前提。先取格距极限，读数在同一份弱桥及末图实际圈的联合聚点上；也可只用真空。

这里将[共轭薄层](../forecast/stripe.md)的中心化余量放在**未取任何锚时间**的测度中。再补一刀读开路前段或后段，补两刀读中间段及圈的两段。这样可以用同一份二次项，且不必将切口附近的开路和闭圈分别作为新的真空。

## 所用的势

写 $U=\alpha G$，$\alpha=1/\sqrt2$。取[合格壳](../frame/ring.md#小剂量锥壳的首铃概率和迹的费用)中的 $n$ 个半径，最小的记为 $r_*$。各层内核剖面取固定的非负光滑概率密度，紧支在 $1<|z|<2$，允许逐层转动。各层归一到 $\int U w_i=1$，令
$$
       v=\sum_i w_i,\qquad v_b(x)=v(x-b),\qquad A=\sqrt v\,U\sqrt v .
$$
$b$ 在固定有界区间的体积盒中按 $db$ 取，全部位移势支在测量紧区。$\mathbb E$ 包括 $db$ 及未取锚的真空或弱桥测度。令
$$
    l=L(v_b),\qquad x_\gamma=L_\gamma(v_b),\qquad
    M=l+\sum_\gamma\min(x_\gamma^3,x_\gamma).
$$
真空令 $l=0$。取任意实数 $d_i$，以
$$
     D=\operatorname{diag}(d_1,d_2,d_3,0,\ldots),\quad
       d_1+d_2+d_3=0,\qquad
       q_D=\frac{\operatorname{tr}(D^2)}{2N},
       \qquad w_D(z)=\frac1N\operatorname{tr}e^{zD}
$$
表示只动三轴的矩阵，以下也容许有界复数 $d_i$。定义未动圈的乘子
$$
 \begin{aligned}
   C_D(z;\mathcal C)
     &=\prod_{\gamma\in\mathcal C:x_\gamma>1} w_D(zx_\gamma)
       \prod_{\gamma\in\mathcal C:x_\gamma\le1}
                e^{-q_D z^2x_\gamma^2} w_D(zx_\gamma),\\
   J_D(z)&=\sum_{k\ge3}\frac{z^k}{2k}
                         \operatorname{tr}(D^k)\operatorname{tr}(A^k).
 \end{aligned}
$$
$\mathcal C$ 是全部圈或撤掉一枚以后余下的圈。对固定矩阵界有 $|J_D(z)|\le C n |z|^3$ 于固定小盘，见[壳算子 (2)](../frame/ring.md#壳算子)。

## 无锚时的同一份中心化余量

可增记一份实随机数 $\Delta$ 使得
$$
        \boxed{\qquad
           \mathbb E e^{c(M+|\Delta|)}\le C e^{Cn}.
          \qquad}                                                   \tag{1}
$$
在无锚律上的读法为
$$
    \mathbb E e^{q_D z^2\Delta+zd_1l} C_D(z;\mathcal C)
            =\int db\, e^{J_D(z)} R_b(zd_1) ,                       \tag{2}
$$
$R_b$ 是保留弱端首行 $h$ 和终窗 $f$ 的参考开链，零阶为一，每一阶按主路次序加入 $v_b$ 及边核 $U$；真空取 $R_b=1$。结论在固定小盘成立。

说明[三轴证明](../forecast/stripe.md#中心化余量的两侧)的各项输入和四分量时的改动。以 $T=\operatorname{diag}(1,\omega,\omega^2,0,\ldots),\ \omega=e^{2\pi\mathrm i/3}$，以及 $c_N=3/N$。可写 $D=(\lambda T+\mu\overline T)/2$，$q_D=c_N\lambda\mu/4$。令 $a_j,b_j$ 是缩去小间隙的两种薄层指示，厚度趋零，极限比例各一半。暂用 $X_\gamma=L_\gamma(a_j v_b),Y_\gamma=L_\gamma(b_j v_b)$。如[确定薄层的选取](../forecast/stripe.md#选取有间隙的薄层)，对 $db$ 和原始样本的乘积作选择即可。这时每个编号及开路的两份读数都依概率趋于各半，且 $\Delta$ 是以下各项沿一次子列的联合极限，
$$
   \Delta_j=4\left(\sum_{x_\gamma\le1}X_\gamma Y_\gamma
            -\frac N2\iint a_j(x)v_b(x)b_j(y)v_b(y)U(x-y)^2\,dx\,dy
                   \right).                                        \tag{3}
$$
无需未见圈的余量，由[跨区二访 (1)](wake.md#结论)。间隙固定时跨区二次项来自
$\operatorname{tr}(T\overline T)=3$，每圈的混合二次系数为 $c_N$。故所扣的参考二次系数恰为 (3) 内积分乘 $N c_N/2$ 再乘 $\lambda\mu$，与 $q_D\Delta_j$ 的系数相符。三次起用固定阶迹展开和体积弱星极限即可。

对正开链有 $\sup_b R_b(t_0)\le C e^{Cn}$，$t_0>0$ 充分小。确实从 $h$ 开始积分，$U*f$ 有界，相邻壳间的行和由[开链的几何上界 (3)](../forecast/bell.md#参考开链的两侧)按从小到大的次序上控。头一枚直接用 $\|v\|_\infty$ 或更精确地以 $db$ 平均。为免去 $r_*$ 的费用，以下局限到
$$
                       r_*\ge e^{-C_* n}                             \tag{4}
$$
的壳表，允许常数依赖 $C_*$。于是头一枚至多付 $C e^{C n}$，因为 $h$ 在内紧区可积，$1/I_r\lesssim r$。若只看真空则此处无此限制。

在[单区公式](unity.md#wick-真空下的开盘)和[两区公式](bicolor.md#有混合-wick-值时)中，三色时沿用原式。四色时每个非空的圈块只须给三的倍数项或模三相等项再乘 $c_N$，因为第四个对角元为零。两色位置各用 $T,\overline T$，主路第一轴系数均为一。以[全部物理矩](../overlap/total.md#物理矩)、[分离真空 Wick](palette.md#结论)及[实际圈的固定阶](height.md#非负标记表)作同一展开，仍是非负系数且在相同算子范数门槛内收敛。用小正参数便有 $M$ 的 (1)，因
$$
      \log\left(1+c_N\sum_{k\ge1}\frac{u^{3k}}{(3k)!}\right)
                                     \gtrsim\min(u^3,u),\qquad u\ge0 .
$$

两参数先扣参考二次项，照[逐阶传递](../forecast/stripe.md#每一步先扣除整份跨区二次项)，右边剩余级数受 $C e^{Cn}$ 支配。在 $\lambda=\mu=2$ 取 $4k$ 次，给每个固定 $n,k$ 的 $\mathbb E|\Delta_j|^{2k}$ 一致界，此时最高项只多因子 $c_N^{2k}$。在同一对参数的正实小点使用非负级数，扣除小圈二次项后的乘子至少 $e^{-Ct^3 M}$，故 $\mathbb E e^{c(\Delta)_+}\le C e^{Cn}$。另一侧用前三轴 $2,-1+2\mathrm i,-1-2\mathrm i$，在[两鞍点引理](../forecast/saddle.md#命题)中令 $Y=-c_N\Delta/3$，单圈函数换成
$$
             w_N(u)=1-c_N+c_N(e^{2u}+2e^{-u}\cos(2u))/3 .
$$
引理的证明不变。具体沿正实轴，$w_N(u)-w_N(-u)$ 和 $w_N(u)+w_N(-u)$ 都严格为正。小模下 $\log(w_N(-u)/w_N(u))=-10c_N u^3/3+O(u^5)$，大模仍由正轴指数主项给出锥内的比值衰减。小圈的二次补偿改为 $c_Nu^2/3$，其余对数和导数界相同。至此 (1)、(2) 成立。这里不将 $\Delta_j$ 在每个样本的极限预定为某个中心化积分。

## 单刀和双刀

下述等式读作小盘内的测度等式。各刀位置按原路的定标时间取，记 $dL(x)$；实际积分仍保留取到的时刻。圈上用 $dL_\gamma(x)$。可乘含 $b$ 和各刀位置的任意有界联合权。先固定 $n$，两刀间留有正距离，刀与势的支撑也留有正距离。要求两刀在固定的互离紧盒内。势与刀间允许另一个依赖 $n$ 的间隙。记
$$
  U_s^b=(I-s U v_b)^{-1}U,\qquad
   p_s^b=U_s^b f,\qquad h_s^b=h(I-s v_b U)^{-1}.
$$
$s_1=d_1 z,\ s_2=d_2 z$。记所有圈的公共乘子为
$$
                C=e^{q_Dz^2\Delta} C_D(z;\mathcal C),
$$
$\mathcal C$ 为全部圈。在弱桥上一刀时，$l_-,l_+$ 是刀前、刀后在 $v_b$ 上的时间。有
$$
    \boxed{\quad
       \mathbb E\, C\, e^{s_1 l_-+s_2 l_+} dL(x)
                  = db\,dx\,e^{J_D(z)}h_{s_1}^b(x)p_{s_2}^b(x) .
      \quad}                                                        \tag{5}
$$
左边的 $db$ 已含在期望内。两刀时，在开路上令 $m$ 为两刀之间在 $v_b$ 上的时间，不规定哪一刀在先。在同一圈上令 $a_\gamma,a_\gamma'$ 为两段各自在 $v_b$ 上的时间，
$$
       C_\gamma=e^{q_Dz^2(\Delta-\mathbf1_{\{x_\gamma\le1\}}x_\gamma^2)}
                       C_D(z;\mathcal C\setminus\{\gamma\}).
$$
则
$$
 \begin{aligned}
 &\mathbb E\,C\,e^{s_1(l-m)+s_2 m}dL(x)dL(y)\\
 &\quad+\frac1N\mathbb E\,e^{s_1 l}
    \sum_\gamma C_\gamma\left(e^{s_1 a_\gamma+s_2 a_\gamma'}
                          + e^{s_2 a_\gamma+s_1 a_\gamma'}\right)
                                      dL_\gamma(x)dL_\gamma(y)\\
 &\quad=db\,dx\,dy\, e^{J_D(z)} U_{s_2}^b(x,y)
      \left[h_{s_1}^b(x)p_{s_1}^b(y)+h_{s_1}^b(y)p_{s_1}^b(x)
                                  +R_b(s_1)U_{s_1}^b(x,y)\right] .
 \end{aligned}                                                       \tag{6}
$$
在真空上取 (6)，删去左边首项和右边含 $h_{s_1}^b$ 的两项，$R_b=1,\ l=0$。小盘半径只取决于原有壳条件、固定区域及 $D$ 的界。

证明在每一刀放 $E_{12}+E_{21}$，其它标签先按薄层分别用 $\lambda T,\mu\bar T$。一刀以第一轴起、第二轴终，它只能落在开路上，圈上孤立的换轴给零。两刀以第一轴起讫，必同在开路或同在一枚圈上。后一情形在该圈只有两个可行起轴，读数就是两段交换后的和除以 $N$。若该圈原本小于等于一，(3) 须将它撤去，故有 $C_\gamma$ 中的修正。

固定薄层及固定阶，仍可按实际路由取限。含刀的圈至多付跨区的两锚点时间乘积，若再读位置，逐枚付其总时间。其它圈的二次块只用两薄层之间的跨区二访，故[等高处理](bicolor.md#两枚来自不同的跨区圈)及[固定阶高矩](stock.md#结论)适用。刀与薄层标签在同一圈时也是确切的实际时间排序，见[各圈的时间参数](clockmap.md#结论)。在薄层选择中再保留每份时间位置测度限制到有理参数区间的读数，其均值也趋各半。对非负势，因归一时间边缘无原子，这个收敛沿区间端点一致，故两刀的任意位置均可用。固定系数的编号尾项用[跨区二访全部可见](wake.md#结论)及高矩插值。各小圈三次起的尾项仍用[小于三的幂和](stock.md#结论)。

这些操作都可在 (3) 的同一联合子列作。把参考二次项扣除，再传递每个固定系数。左侧收敛用 $\Delta_j$ 的固定阶一致高矩；右侧各项是连续位置上的可积核，先固定 $n$，有正间隙的两刀不产生额外二次发散。确实含两刀的圈在不含其它位置时给 $U(x-y)^2$，在含其它位置时，所有经过势的段用正行和，刀到第一枚势标签的核有界。薄层弱星极限使每个对角标签恰给 $D$。参考侧按各段次序求和，开路得到 (5) 和 (6) 中有 $h$ 的两项；带两刀的圈得到 $U_{s_2}^b U_{s_1}^b$ 的逐点乘积，因为两种定向抵消循环的二分之一。没有刀的圈给公共指数。用 (1) 及各刀总质量的固定高矩，按 Cauchy 在更小固定盘内绝对可积。两式由形式级数得到实值，特别实轴上 (6) 的左边各项分别非负。

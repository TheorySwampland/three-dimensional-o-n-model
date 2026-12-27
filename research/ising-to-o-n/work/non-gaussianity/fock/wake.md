# 跨区二访都来自可见圈

**研究推导，待复核。** 沿用[两区共轭](bicolor.md)的三维最近邻零场三、四分量单位球面、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、向外幂 $1+\delta>1$ 与有效尺度。使用[混色真空 Wick 式](palette.md#结论)。也可换成[完整盒](hall.md#结论)的假设，这时免去向外幂。以下均取定标后的时间和位置。

## 结论

读任意归一弱桥 $W\to f$ 后，再在末图抽取实际无色圈；或直接在给定图 $q$ 取真空无色圈。$K$ 是测量区中的固定紧盒，可先扩至稍大的紧盒再作限制。以 $L_\gamma$ 表按盒内时间不增编号的[联合聚点](height.md#联合聚点)。在两座相隔正距的紧盒 $E,F\subset K$ 上，以 $S_{EF}$ 表[跨区二访](bicolor.md#要一同记录的二访)的共同极限，格距时的量是同一圈两访的总和。则几乎处处
$$
       \boxed{\qquad S_{EF}
                   =\sum_\gamma L_\gamma|_E\otimes L_\gamma|_F .
               \qquad}                                               \tag{1}
$$
因而[混合开盘式](bicolor.md#混合的逐阶公式)中的 $D_{EF}$ 及 $D_{EF}^0$ 均为零。这里保留了真实终点和全部其它测试，无需在两区域间预设任何可积二荷条件。

### 归一化的内壳

写 $U=\alpha G$，$\alpha=1/\sqrt2$，$G$ 为磁核的分离极限。固定非负光滑概率密度 $\varphi$ 紧支于 $1<|x|<2$。在[合格半径](../frame/ring.md#小剂量锥壳的首铃概率和迹的费用)中选 $r_1>r_2>\cdots\downarrow0$，相邻之比 $r_{i+1}/r_i\le 1/8$。第一壳充分小，以下所用壳仍在扩大后的盒内。记
$$
  I_r=\int U(z)\varphi_r(z)\,dz\asymp U(r),\qquad
  k_r=\varphi_r/I_r,\qquad
  Z^\gamma_r(x)=\int k_r(z-x)\,L_\gamma(dz),
  \qquad \varphi_r(z)=r^{-3}\varphi(z/r).
$$
这里 $I_r$ 含 $\alpha$。有 $\int U k_r=1$、$1/I_r\lesssim r$、$I_r/I_t\lesssim t/r$ 于所选 $t<r$，且 $\sup_y\int U(z-y)\varphi_r(z)\,dz\lesssim I_r$。这些都是正 Yukawa 混合及向内合格性的推论。取
$$
   \overline Z^\gamma_n(x)=\frac1n\sum_{i=1}^n Z^\gamma_{r_i}(x).
$$
还证明
$$
   \boxed{\qquad
      \mathbb E\sum_\gamma\int_E L_\gamma(dx)L_\gamma(F)
                    \big(\overline Z^\gamma_n(x)-2\big)^2
                                    \le C/n .
           \qquad}                                                    \tag{2}
$$
同圈的二访在标记处看见两个方向。所有常数允许依赖两座盒和内紧区。

## 只需三阶的误差方向

以下先在所有位置高度互离的小盒上作[物理颜色展开 (1)](../harmonic/detector.md#每种路由的正测度)。主路是弱桥，保留给定次序；余下标记落在一批实际圈上，每圈按循环排列读，反向算同一种。记实际及 Wick 参考测度为 $M_\Gamma,Q_\Gamma$，此处对终点用 $g=f$ 积分。若只取真空，只保留主路为空的项。参考圈长二时系数 $N/2$，长至少三时系数 $N$，每边付 $U$。参考主路为空时因子为一；非空时首枚位置 $x$ 付 $h(x)$，内边付 $U$，最后 $y$ 付 $(U*f)(y)$。$h$ 在内紧区可积，最后的因子有界。以下上界先用于互离布局再穷竭，绝不求真实二圈在全对角上的质量。

任一给定正间隙下，由[逐阶取限](height.md#非负标记表)及[二元块的等高控制](bicolor.md#两枚来自不同的跨区圈)，单圈三访、四访的和及跨区两访都能保留到上述极限。特别在同一圈加一枚或两枚标记时，极限已经是可见圈时间积之和，不再有编号尾项。在不加新标记时，目前只知
$$
         P:=\mathbb E S_{EF}(E\times F)
              =\tfrac N2\int_{E\times F} U(x-y)^2\,dx\,dy .
$$
确实取两次相同的非零无迹矩阵、在未用的一根轴上读磁腿，或用[第 $N$ 阶以前的读数](../harmonic/rankword.md#一条主路及其余圈)。若第一坐标区间有交叠，二访也不给等高部分质量。盒边界可按此平均公式去掉。

取 $x\in E,y\in F$，$z$ 在 $x$ 外的第 $r$ 壳。记 $\triangle$ 为三标记同圈、主路未标的读法。在三分量有弱桥时，用[共同余项 (1)](../harmonic/rankword.md#一条主路及其余圈)得
$$
  M_{\triangle}=Q_{\triangle}-2N\,\delta,\qquad
   \delta_+\le N^{-1}Q_{z\,;\,(xy)},\qquad
   \delta_-\le Q_{x y z}.
                                                                    \tag{3}
$$
第二项中主路只读 $z$，剩下 $x,y$ 在同一二圈，第三项为全部上主路的指定次序。两界都不经过短边 $xz$。四分量由同页取 $\delta=0$。直接取真空时也取零，因为三个位置只有一个无向循环，用非零的三矩阵迹就已识别。这里对终点积分后仍是同一代数，若只在 $D$ 中保留终点检验也可先用内紧集截断再穷竭 $\{f>0\}$。

两份上界在乘 $k_r(z-x)$ 积分后都至多为 $C/I_r$；对 $h(z)$ 一项先积 $x$。而 $Q_\triangle$ 的密度为 $N U(x-y)U(z-y)U(z-x)$，$U(z-y)=U(x-y)+O(r)$。由 $\int U k_r=1$ 得
$$
       \mathbb E\sum_\gamma\int_E L_\gamma(dx)L_\gamma(F)
                          Z^\gamma_r(x)=2P+O(r).                    \tag{4}
$$

## 四访时给最近两枚不同的颜色

取 $z,w$ 落在 $x$ 附近的两个壳，半径 $r,t$，其中 $t\le r$。证明
$$
 \begin{split}
    A_{rt}
      &:=\mathbb E\sum_\gamma\int_E L_\gamma(dx)L_\gamma(F)
                                 Z^\gamma_r(x) Z^\gamma_t(x),\\
    A_{rr}&\le C,\qquad
    A_{rt}\le4P+C(r+t/r)\quad(t<r).
 \end{split}                                                        \tag{5}
$$
只需上界。将三个近点 $x,z,w$ 重记为 $u,v,l$。异壳时取 $u=x,v=w,l=z$；同壳时按最近对为 $u,v$ 作有限个可测分割。这样 $u,v$ 到 $l$ 的距离都至少 $c r$，$u,v$ 间的距离在异壳时约为 $t$，同壳允许任意近。

写 $E_{ab}$ 为矩阵单位。用两种无迹对称矩阵
$$
              A=E_{12}+E_{21},\qquad B=E_{23}+E_{32}.
$$
在 $y,u$ 给 $A$，在 $v,l$ 给 $B$，主路两端用第三轴。另用一份交换 $u,v$ 的检验。所有路由的颜色系数均非负。由于 $\operatorname{tr}(A^2 B^2)=1,\ \operatorname{tr}(ABAB)=0$，首份检验中四枚同圈的系数乘 $N$，恰好选出 $y$ 与 $u$ 相邻的两种无向循环，每种系数一。另一份选 $y$ 与 $v$ 相邻的两种。

因此 $A_{rt}$ 至多为两份物理矩之和乘 $N$ 后的积分。这里取积分权
$$
        \mathbf1_E(x)\mathbf1_F(y)\, k_r(z-x) k_t(w-x).
$$
用[全色物理矩](../overlap/total.md#物理矩)与[真空值](palette.md#结论)换成参考矩。两个含短边 $uv$ 的四圈各付一次，不含该边的四圈付两次。对其它项分类如下。

* 二圈不能配 $u,v$，因 $\operatorname{tr}(AB)=0$。两圈各两枚时，总核至多为 $C I_r^2$。只有一枚二圈时，若两点皆在近端，亦付 $C I_r^2$，其余主路的边通到 $y$，有界；若二圈含 $y$，主路至多有一根短边。
* 三圈的迹均为零，因 $A,B$ 只连接 $\{2\}$ 与 $\{1,3\}$。全部上主路时，$A$ 不能读第三轴，故 $y$ 既非首枚也非末枚。这条主路至多有一根近端之间的边。
* 不含 $uv$ 的四圈，两条近边都至多 $C I_r$，另外两边有界。

这些项总积分至多 $C(I_r/I_t+1/I_r)$。事实上先固定相对位移 $z-x,w-x$，则 $h$ 在任何一处都是一次可积，位置的平移不改变费用。对那一根可能任意近的边，按两份概率密度 $\varphi_r,\varphi_t$ 求平均至多 $C I_t$，包括同壳下两处相遇。这解释了为何第一项不能允许 $u,v$ 同落在二圈。

剩下的两种四圈各含一根 $uv$ 边，另一近边至多 $C I_r$，故同壳积分有界。异壳时每份核中两条远边之积为 $U(x-y)^2+O(r)$，两条近边为
$$
          U(w-x)\,U(z-x)\,(1+O(t/r)).
$$
这里 $U(z-w)/U(z-x)=1+O(t/r)$，由合格半径上的[一次差分](../frame/ring.md#以首铃所在的壳计数)。故每一种含短边的圈付 $N\int_{E\times F}U(x-y)^2+O(r+t/r)$，合计正是 (5)。证此式只在全异位置用物理矩。同一圈四访的其它位置由[等高零质量](height.md#同时控制每枚圈)去掉，右边的异号矩阵也没有留下必须积分的短边平方。

## 先确定质量再作二阶恢复

令 $P'=\mathbb E\sum_\gamma L_\gamma(E)L_\gamma(F)$，由[二访余量非负](bicolor.md#要一同记录的二访)有 $P'\le P$。按 (4)、(5) 展开平方，因 $\sum_i r_i<\infty$ 和 $\sum_{i<j\le n} r_j/r_i=O(n)$，
$$
  0\le\mathbb E\sum_\gamma\int_E L_\gamma(dx)L_\gamma(F)
               (\overline Z_n^\gamma(x)-2)^2
                \le 4P-8P+4P'+O(1/n).
$$
这同时强迫 $P'=P$ 和 (2)。平均质量取等与测度差非负即给 (1)。可以先用有理小盒，再在每个紧集上以有限个正间隙盒积覆盖，故结论对所有离开空间对角的限制同时成立。没有得到 $\sum_\gamma L_\gamma(K)^2$ 的有限性。

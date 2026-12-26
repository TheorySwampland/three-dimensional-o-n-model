# 平移整层梯度控制静态波形的指数矩

**原格定理，研究推导待复核。** 三维最近邻铁磁余弦 XY，固定正上端逆温 $\beta_*$。在边长 $N$ 的周期立方体上用真空整数净流，$N$ 为 $m$ 的倍数，$m=2^j$。取[标准柱固定端曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体) $\mathcal T_d$ 于 $\beta_*$，记
$$
        S(r)=1+\sum_{\substack{d\le r\\ d=2^i,\ i\ge0}}\mathcal T_d.
$$
下文所有真空上界均允许实际逆温 $0\le\beta\le\beta_*$。只读时间正向边，给横向 $m$ 周期实表 $F$，置
$$
        Y(F)=\frac1m\sum_{t,x,y}F(x,y)I_0(t,x,y),\qquad
        P(F;s)=\left(\frac mN\right)^3\log\mathbb E_N e^{sY(F)} .
$$

## 结论

若 $|F|\le1$ 且每一横向一步差分绝对值至多 $1/m$，则对所有 $1\le r\le m/128$ 的二幂及 $|s|\le s_0$，
$$
   \boxed{\qquad P(F;s)\le
         C_{s_0}s^2\left\{\frac mr\,\mathcal T_r
                              +\frac rm\, S(r)\right\} .\qquad}       \tag{1}
$$
$C_{s_0}$ 也允许依赖 $\beta_*$。此式在右端第一项中只读**指定半径**，同侧面内的短距代价另付第二项，$r/m$ 较小时二者所乘系数不同。

取 $F(x,y)=b_m(x)b_m(y)$，$b_m$ 为[尖峰](peak.md)或[正弦](wave.md)，则
$$
   \boxed{\qquad P(F;s)\le
         C_{s_0,\delta}s^2\left\{\frac mr\,\mathcal T_r
                              +(r/m)^\delta S(r)\right\} .\qquad}     \tag{2}
$$
正弦可取 $\delta=1$，尖峰可取任意固定 $0<\delta<2\alpha$，其中 $0<\alpha<1/2$ 是尖峰系数的衰减幂。特别地，取 $r=m/128$，
$$
                     P(F;s)\le C_{s_0}s^2 S(m) .                       \tag{3}
$$
小 $m$ 可增大常数。原[斜条带方差界](../../../ising-to-o-n/work/infrared/strip.md#结果)是对多频率方差的和的估计。本页改用平行的平面，直接控制**指数矩**，再将厚度与波长分开。

## 平均前每张板都是梯度

取 $L=32r$，每隔 $L$ 层标出一张时间壁。对给定起始壁 $\tau$，在每段 $a\le t\le a+L$ 上取势
$$
             \phi(t,z)=\frac{s}{m}(t-a-L/2) F(z),
                         \qquad z=(x,y),\quad a\equiv\tau\pmod L .
$$
每段的全部时间边及非壁层上的横向边给这段势的差分。壁层上的横向边不赋值，取零。特别地墙上的顶点在两块里可以对应两个不同势值，原图的每条键只取一次。将这些实偏移记作 $A_\tau$。时间分量恰等于 $sF/m$，横向在 $L$ 个平移中的平均严格为零，
$$
                 \sum_{h=1}^{L-1}(h-L/2)=0 .
$$
所以对数矩的凸性允许用任一 $A_\tau$ 的对数矩作所求上界，各次平移的对数矩相同。

按[纯虚相位增边比较 (2)](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，给所有壁上的顶点加无偏移接线边，使它们锁成同一角，增压只增。此极限按有限图归一化的角核集中得到，锁边本身对配分比的因子消去。固定共同角为零后，各段内点独立。每段的偏移对内点是精确势差，按整数流守恒把偏移搬到两端固定边界。于是每个壁边所接的相邻内点有纵场标签 $\beta$，两侧标签相位分别为
$$
                     \psi_\pm(z)=\pm\frac{sL}{2m}F(z).
$$
由[任意边界虚角不等式 (1)](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)，每段增压至多
$$
     \frac12\sum_{u,v}\beta^2 K_h(i_u,i_v)
                                      (\cosh(\psi_u-\psi_v)-1),       \tag{4}
$$
$u,v$ 为两层全部标签，$i_u$ 为其所接内点，$h$ 为全体标签的零相位纵场，$K_h$ 为正场横向磁核。对于 $|s| L\|F\|_\infty/m\le C_0$，双曲余弦项至多 $C_{C_0}|\psi_u-\psi_v|^2$。这一步是从方差到指数矩的关键。

## 标签分层

写 $A=\|F\|_\infty$。先假设 $F$ 的非零位置只占一个 $m\times m$ 周期截面的比例 $\omega$，横向一步差分至多 $A/b$，$1\le b\le m$。结论也允许把 $A$ 同时放大到上确界和 $b$ 倍差分的共同上界。

对任一二幂 $1\le d\le r$，将同一边界面切成边长 $d$ 的横向贴片。对第一标签在该贴片、第二标签的内点距贴片中心至少 $4d$ 的全部项，核重 $\beta^2 K_h$ 的总和至多 $C\mathcal T_d$。这是[壁上电势的分片证明](../../../ising-to-o-n/work/infrared/strip.md#接线块的边界电势)的同一估计。先删去其余纵场标签，所留横向核增大。两组之间的总重就是两组固定端的相对角曲率；再增边与锁定内外边界，由[六面比较](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)界住。用于比较的内外盒均小于横向周期的半径，若有缺边可补齐，盒外全锁为第二端，故周期边不影响该界。半径很小时取固定常数并入 $S(r)$。下面长距项在 $r=1$ 等小半径也可直接用同一贴片比较，$\mathcal T_r$ 在固定正 $\beta_*$ 的有限个小半径均为正。

此处更方便利用横向平移不变性。对一枚指定的第一标签，第二标签满足距离 $\ge8d$ 的核重总和至多 $C d^{-2}\mathcal T_d$。因为每枚第一标签的该和相同，对整张贴片求和后即被上面的总和控制。该结论适用同侧、异侧及二者之和。$L-2\ge8r$，故相反侧全部可以用 $r$。同侧距离 $\ge8r$ 也并入这一项。每个非零差分至少有一个标签位置在 $\operatorname{supp} F$，可以按交换对称只对这部分第一标签计数，再乘二。单段远距代价至多
$$
                 C\omega N^2(sLA/m)^2\,r^{-2}\mathcal T_r .
$$

其余同侧距离在 $[8d,16d)$ 时，势差另有 $C d/b$ 因子。距离小于八直接用有界的 $\beta^2 K_h$ 及 $O(1)$ 个邻点。同侧近距总代价至多
$$
                 C\omega N^2(sLA/m)^2\, b^{-2} S(r).
$$
乘 $N/L$ 段数及归一化 $(m/N)^3$，得
$$
  \boxed{\quad P(F;s)\le C_{C_0}\omega A^2 s^2
       \left\{\frac mr\,\mathcal T_r+\frac{m r}{b^2} S(r)\right\}
                \quad (|s|LA/m\le C_0).\quad}                        \tag{5}
$$
取 $A=\omega=1,b=m$ 即得 (1)。在任意逆温用 $\beta_*$ 的 $\mathcal T$，可以从一开始就在增压比较中将原耦合提升到 $\beta_*$。

## 尖峰的每个分量

在[尖峰定义](peak.md#原格判据)中将两根轴上的求和相乘。第 $d,e$ 个乘积 $F_{de}$ 满足
$$
         A_{de}\le C 2^{-\alpha(d+e)},\qquad
         \omega_{de}\le C 2^{-d-e},\qquad
         b_{de}=m2^{-\max(d,e)} ,
$$
这里 $b_{de}$ 是控制离散差分的尺度，已把母函数导数吸收到 $A_{de}$。只有 $d,e\le j-2$ 可能非零。取 $0<\gamma<\alpha$，以 $w_{de}=c_\gamma 2^{-\gamma(d+e)}$ 在所有非负对上归一，依凸性各片使用 $s/w_{de}$。由于 $A_{de}/w_{de}$ 有界，(5) 的 $C_0$ 可固定。只看 $d\ge e$，每对选
$$
               r_d=\min\big(r,\ \max(1,b_{de}/128)\big)
$$
作 (5) 的半径。若 $b_{de}\ge128r$，则 $r_d=r$。在 $d\ge e$ 下，乘回权重后，第一项几何求和至多 $C s^2 (m/r)\mathcal T_r$。第二项至多
$$
      C s^2 (r/m) S(r)
         \sum_{2^d\le m/(128r)}2^{(1-2\alpha+\gamma)d}
                      \le C' s^2 (r/m)^{2\alpha-\gamma} S(r).
$$
若 $b_{de}<128r$，则 $r_d\asymp b_{de}$，括号两项合计至多 $C 2^d S(r)$。乘 $\omega_{de} A_{de}^2/w_{de}$ 再求和，至多
$C s^2(r/m)^{2\alpha-\gamma} S(r)$。交换两轴另一半同理。任意 $\delta<2\alpha$ 均可通过先取小的 $\gamma$ 得到 (2)。

## 在临界点缩短单次读数

取 $\beta_*=\beta_\chi$。由[标准柱的严格幂上界 (1)](../../../ising-to-o-n/work/xy-cft/intersect/stiff.md#从磁二点的严格幂次到正场刚度与柱曲率)，有模型常数 $\delta_0>0$ 使
$$
                 S(m)\le C m^{1-\delta_0}.
$$
因此在[一座波形周期环面的普通矩与实相位 (2)–(3)](finite.md)中，**阶数 $P$ 可取为不小于 $m^{1-\delta_0}$ 的最小偶数**，不改变等价条件。事实上在 $N=m$ 上 (3) 给 $\log\mathbb E_m e^{wY}\le C w^2 P$ 于 $0\le w\le1$，正是所需的尾段代价。即使不知道指数的数值，取 $P$ 为 $m/\log^A(2+m)$ 向上取偶，对任意预定 $A>0$ 也足够。更一般，若已知 (2) 右侧花括号的某个确定上界 $B_m\ge1$，则 $P\ge c B_m$ 的偶数都可用，常数依赖 $c$。这一点也适用于取独立副本的普通矩 (5)。

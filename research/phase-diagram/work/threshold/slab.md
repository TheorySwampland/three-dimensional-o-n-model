# 单根余轴的时间质量恰由冻结自由平层给出

研究推导，待复核。三维最近邻、固定 $N\ge3$、$\beta>0$。沿[正密度余轴](lower.md)取 $\mu>0$、$g(\mu)>0$ 及最优荷的宽度子列。记 $\lambda$ 为该子列沿进一步子列在整张 $r_i=|U_i|$ 上的任一局部极限。它是角展开后的真实概率，空间和时间都平移不变。取时间为第一方向 $e$，记 $C(y,n)$ 为首态的 $U_{(0,0)}U_{(n,y)}$ 极限，$y\in\mathbb Z^2$，$C(0,n)=C_U(|n|)$。可一并取子列使全部极限存在。

对有限诱导图 $S$，给定 $r$ 以后只在 $S$ 内用边强 $\beta r_i r_j$ 抽自由零场 Ising，置
$$
       K^r_S(i,j)=r_i r_j\langle\sigma_i\sigma_j\rangle_{S,r},
                    \qquad K^r_\infty=\lim_{S\uparrow\mathbb Z^3} K^r_S .
$$

## 结论

设 $\tau=\tau_U$，则
$$
 \begin{aligned}
     C(y,n)&=\lambda K_\infty^r(0,(n,y)),\\
     F_n:=\sum_y C(y,n)&\le F_0e^{-\tau|n|},\qquad
                    F_0\le[2\beta(1-e^{-\tau})]^{-1},             \tag{1}\\
     \boxed{\quad
       \tau=\inf_{l,S}\frac{-\log\lambda K^r_S(0,le)}{l}.
       \quad}                                                       \tag{2}
 \end{aligned}
$$
这里 $l$ 为正整数，$S$ 为 $[0,l]\times\mathbb Z^2$ 中含两个指定端点的任意有限诱导图。允许两端在两面上横向错开时下确界仍相同。故只用这张表的有限窗平均就有 $[\mu,3\mu)$ 内的真实质量，若 $g$ 在 $\mu$ 向右没有与极限荷密度同斜率的仿射段，则它等于 $\mu$。和[普通态的退火质量](../percolation/tube.md)不同，此处不要求偏移后有横向反射正性或三个空间方向等价。

## 层和的指数

固定横宽时先取无限时间的首态。有限自由时间柱给定 $r$ 后的 $U$ 号正是该图的自由 Ising，端点的平面荷不改动这个条件律。因而各点二点非负，且在宽度极限中对固定 $S$ 有
$$
                  \lambda K_S^r(0,(n,y))\le C(y,n).
$$
对任意固定有限水平窗 $B$，令 $A_B$ 为该窗的 $U$ 之和除以 $\sqrt{|B|}$。两份 $A_B$ 相隔时间 $n$ 的极限谱是非负测度，支撑上端至多 $e^{-\tau}$。事实上每对点用转移 Cauchy 和水平平移，至多为 $C_U(|n|)$，先固定 $B$ 取时间的高次根即可。由[高斯层差 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/spacing.md#二支撑斜率的中点)，取首向量和 $\mu$ 的归一转移，谱测度的 $2(1-t)$ 矩至多 $\beta^{-1}$。该二阶估计使用前一节的共轭范数界，适用于任一最优荷及任一首向量。得总质量至多 (1) 给出的 $F_0$ 上界。令 $B$ 为增大的方窗，用非负性及每个位移的重叠比例趋一，得到 (1) 的层和估计。特别是整格上可和。各个点的 $C(y,n)$ 又都至多 $e^{-\tau|n|}$，给出 (2) 的一个方向。

## 从时间两面切断

在有限自由柱上取内盒 $S$，$i,j\in S$。给定整表后把 $S$ 的穿边从零加到实际值。用零场 Ising 的四点上界及 Griffiths，
$$
 \begin{aligned}
    0\le K^r_{\rm full}(i,j)-K^r_S(i,j)
      \le\beta\sum_{u\sim v,\ u\in S,\ v\notin S}
       \left(K^r_{\rm full}(i,u)K^r_{\rm full}(v,j)
                  +K^r_{\rm full}(i,v)K^r_{\rm full}(u,j)\right).
                                                                    \tag{3}
 \end{aligned}
$$
这里对单边求导得到截断四点，四点上界可直接用两流换色。带四源的流中 $i$ 总能接到其余三源之一，在两流总图中按这三种连接作并上界，沿选中的路交换该对源。这样得到三种二点乘积，减去 $ij,uv$ 项即得所用形式。右边保留每点实际的 $r$ 因子，因此去掉一条二点时费用至多一。

取 $i=0,j=ne$，$n\ge1$，$S$ 为时间在 $[-b,n+b]$、水平在 $[-R,R]^2$ 的盒，$b\ge0$ 整数。首面穿边只留通到 $j$ 的因子，末面只留通到 $i$ 的因子。侧壁任选一端。取整表平均，依次送时间两端、横宽到无穷，最后固定 $n,b$ 送 $R$ 到无穷。由 (1) 的可和性，侧壁贡献消失。记 $K^r_{[-b,n+b]}$ 为只在水平方向扩大自由盒的极限，则
$$
    0\le C_U(n)-\lambda K^r_{[-b,n+b]}(0,ne)
                 \le 4\beta F_0 e^{-\tau(n+b)} .                  \tag{4}
$$
令 $b$ 增大即得 (1) 首式，横向错端的证明相同，同层也可用 $n=0$。由于 $-\log C_U(n)=\tau n+o(n)$，可取整数 $b=b_n\ge1$、$b=o(n)$ 使右端小于 $C_U(n)/4$。再取每个 $n$ 各自充分大的有限 $R$，使相应的有限盒满足
$$
             \lambda K^r_S(0,ne)\ge C_U(n)/2 .                    \tag{5}
$$
无需对 $R$ 作数量级限制。

## 把两个内点延伸到两面

写 $X=K_S^r(0,ne)$，$D$ 为两条竖直格路 $[-b,0]e,[n,n+b]e$ 的点集，$d=2(b+1)$。用同图内的 Griffiths 沿路拼接及 $\tanh(\beta t)\ge t\tanh\beta$ 在 $0\le t\le1$ 上的界，得
$$
        K^r_S(-be,(n+b)e)
                   \ge (\tanh\beta)^{2b} X\prod_{i\in D}r_i^2 .    \tag{6}
$$
以下给出加权费用。先在两端带平面荷的有限自由时间柱取实际概率，将第一平面作角箭展开，记 $k_i$ 为接触 $i$ 的全部箭数之半。$D$ 不含两处荷源，故 $k_i$ 是非负整数。给定全部箭数、其余点的半径及余坐标，$r_i^2=v$ 的先验连同平面半径幂给出
$$
               v\sim\operatorname{Beta}(1/2,(N-1)/2+k_i).
$$
确实可同时固定除去 $U$ 后的归一化向量在平面外的那些分量，平面角已被积分。除这份密度外，$U$ 号的配分随 $v$ 不减，余下非角坐标的接触作用只给有界上下倍数。由于 $X$ 随 $v$ 不减，逐点积分并用单变量正关联，有
$$
      \mathbb E\left[X\prod_{i\in D}r_i^2\right]
              \ge c^d\,\mathbb E\left[X\prod_{i\in D}(1+k_i)^{-1}\right].
                                                                    \tag{7}
$$
常数与盒和距离无关。

按[角箭的阶乘矩 (2)](odd.md#有限窗里增加若干支角箭)，在两头送远的实际柱概率下
$$
                     \mathbb E\exp\sum_{i\in D} k_i\le e^{C d}.
$$
可先取箭数的联合极限，固定次数由更高矩给一致可积，再以非负级数取和。此界和 (7) 传到横宽极限，对任意进一步取得的局部联合律都适用。用 $X/\lambda X$ 倾斜这份概率，倾斜后 $\sum_{i\in D} k_i$ 的均值至多为 $C d+\log(1/\lambda X)$，因为 $0\le X\le1$。由 Jensen，
$$
      \lambda\left[X\prod_{i\in D}r_i^2\right]
         \ge \lambda X \exp\left[-d\log
                      \left(C'+C'\frac{\log(1/\lambda X)}d\right)\right].
$$
(5) 给 $\log(1/\lambda X)=O(n)$，又 $d=o(n)$，故指数损失为 $o(n)$。由 (6)，时间平移后得到长 $l=n+2b$ 的有限自由平层，所付负对数至多 $\tau n+o(n)$。这完成 (2)。

本页取退火平均后再读质量。尚未把 $\lambda$ 的抽样温度与冻结 Ising 的试验温度分开比较。

# 多个电荷与实磁场同时缩小时的方向选择

固定三维最近邻单位球面铁磁模型，有限整数 $N\ge2$，逆温度 $\beta>0$。以下为研究证明，待复核。记 $m$ 为零场最大磁化长度。若 $m>0$，置 $\rho=m^2/A$，其中 $A$ 是单个横向的牛顿核系数。若 $m=0$，置 $\kappa=\rho_*$，用[零动量相位曲率](pressure-reverse.md)定义，允许为零。[电荷合并](charge-sum.md)进一步给出 $N\ge4$ 时 $\kappa=0$。

选两两正交的内部平面 $P_1,\ldots,P_d$，每面取一个单位转动 $T_j$。也用 $P_j$ 表示正交投影，$P_0=I-\sum_{j=1}^d P_j$。令
$$
           T_\lambda=\sum_{j=1}^d\lambda_j T_j,\quad
           \lambda\in\mathbb R^d,\quad H\in\mathbb R^N .
$$
在每条时间正向键加入纯虚转动 $\exp(-\mathrm i T_\lambda)$，各点加 $H\cdot s_i$。先在固定横截面取时间周期的无限长度极限，再放大正方截面。单位体积的对数配分减去未改动的体压强，记为 $\mathcal P(\lambda,H)$。

## 定理

有在参数紧集局部一致的极限
$$
 \boxed{\begin{aligned}
 F(\lambda,H)
     &=\lim_{t\downarrow0}t^{-2}\mathcal P(t\lambda,t^2 H)\\
     &=
       \begin{cases}
          \displaystyle\max_{|n|=1}
                    \left[mH\cdot n+\frac{\rho}2 |T_\lambda n|^2\right],
                                     &m>0,\\[2mm]
          \displaystyle\frac{\kappa}2\sum_j\lambda_j^2,&m=0 .
       \end{cases}
 \end{aligned}}                                                     \tag{1}
$$
特别地，$H=0$ 时有序相选取最大绝对化学势，$F(\lambda,0)=\rho\|\lambda\|_\infty^2/2$。零磁化相则是各平面的二次项相加，即使此时的 $\kappa$ 未知也能检验有序性。对 $N\ge4$，取两平面，
$$
 \boxed{\quad
  \lim_{t\downarrow0}
  \frac{2\mathcal P((t,0),0)-\mathcal P((t,t),0)}{t^2}
     =\begin{cases} m^2/(2A),&m>0,\\0,&m=0.\end{cases}
       \quad}                                                       \tag{2}
$$
因此零磁场下的多荷压强在原点有二次型展开当且仅当 $m=0$，只需两个平面。

还有一个适用于 $N\ge3$ 的单平面版本。取 $d=1$，单位向量 $v$ 垂直于该平面。$m>0$ 时
$$
 F(1,sv)=
   \begin{cases}
       \rho/2 + m^2s^2/(2\rho), & |s|\le\rho/m,\\
       m|s|,& |s|\ge\rho/m .
   \end{cases}                                                       \tag{3}
$$
这是在 $v\cdot n\in[-1,1]$ 上直接优化。特别在 $s=0$，函数 $s\mapsto F(1,sv)$ 的二阶导恰为 $A$。$m=0$ 时此函数为常数。这里先做 (1) 的联合极限，再作参数微分。

## 一　有限体积及下界

时间核在联合整数荷 $\mathbf q$ 的扇区上乘 $e^{\lambda\cdot\mathbf q}$。各层实场给两端同一个有界正乘子。因此沿[横截面拼接和三线证明](density-energy.md)逐项得到体极限及 $(\lambda,H)$ 的联合凸性，允许周期或自由侧边。实场所在的方向不限，三线证明中场算子都是乘法，荷算子之间对易，二族之间无需对易。还有
$$
       |\mathcal P(\lambda,H)-\mathcal P(\lambda,0)|\le|H| ,
       \qquad \mathcal P(\lambda,H)\ge\mathcal P(\lambda,0)
$$
第一式由两端乘子，第二式由全体自旋同时反号及凸性。按[时间键的模上界](density-energy.md#一扇区和横截面的拼接)，
$\mathcal P(\lambda,0)\le\beta(\cosh\|\lambda\|_\infty-1)$。故左端的缩放函数在紧集上一致有界，凸性给局部等度连续。

在每个有限环面，固定各平面半径及剩余坐标，角度是 $d$ 组独立的铁磁圆周模型。每组中实场方向固定，强度是投影长度乘该点半径，选择角零即可。故任何实边表对应的纯虚转动配分严格正。条件于这些数据，[条件圆周二次下界](density-energy.md#二与齐次磁场的联合凸性)可以逐平面相加，再用 Jensen。总下界即以原实场曲率计算的零偏移二次项，因条件一次导数均为零。

当 $m=0$，先用实场反号去掉 $H$。对 $\mathcal P(t\lambda,0)$ 使用[横向随机分块](pressure-reverse.md#二横截面分块给出反向比较)，每个横向小块将全部化学势同时乘一个独立公平符号。块间边删除以后同步作内部反射即可去掉块符号。上述零偏移二次项的不同平面间交叉为零，剩下每一项由同文 (4) 给出 $\kappa\lambda_j^2 t^2/2$。这给 (1) 的下界。

当 $m>0$，取任一 $c>0$ 和内部单位向量 $n$。在实场 $t^2 c n$ 使用上述二次下界，再沿时间和横截面取极限。正场的流协方差有统一指数尾，这里固定 $t>0$，可以分解为以 $n$ 为首轴的基本转动，见[流的谱紧性](crossover.md#一谱的局部紧性)。故
$$
     \mathcal P(t\lambda,t^2 c n)
         \ge p(t^2c) +\tfrac12 t^2
                    \widehat{\mathcal K}_{t^2 c n}^{T_\lambda,T_\lambda}(0) .
$$
设 $F$ 暂为任一局部一致聚点。由[齐次联合低频公式 (1)](crossover.md#联合低频公式)和 $p'(0+)=m$，有
$$
      F(\lambda,c n)\ge mc+\tfrac{\rho}2 |T_\lambda n|^2 .
$$
而 $F(\lambda,H)\le F(\lambda,0)+|H|$ 的斜率常数可改成 $m$。具体地，对 $0<\delta<1$ 联合凸性给
$$
 \mathcal P(t\lambda,t^2 H)
      \le (1-\delta)\mathcal P(t\lambda/(1-\delta),0)
                   +\delta p(t^2|H|/\delta).
$$
先固定 $\delta$ 取极限，再送 $\delta\to0$ 即得改进。一个凸函数若在整个空间至多以此斜率线性增长，则每条直线上的割线斜率模均至多为 $m$。因而
$$
        F(\lambda,H)\ge mc+\tfrac\rho2 |T_\lambda n|^2-m|cn-H|.
$$
送 $c\to\infty$ 再对 $n$ 最大化，得到下界。

## 二　在同一遍历分量内计两种场

对时间键的 $tT_\lambda$ 作[随机反射](fold-spectrum.md)。该操作允许将单个 $T$ 换成 $T_\lambda$，因为反射共轭时所有平面同号或同时反号，实磁场保持不变。另有逐点归一化
$$
                        \sum_{i=1}^3 a_{x,i}^2=1 .                  \tag{4}
$$
事实上横向折叠后每点只有第一方向绝对值为一。斜折叠时，固定该文的 $n$ 层，标量边表在一类 $v$ 奇偶上模为一，在另一类为零。复制整层只会保持或交换奇偶类。在同一出发点的两条正向边，其 $v$ 相差一，即得 (4)。

使用[固定盒的条件积分 (3)](pressure-stiffness.md#一有限盒的代价)，给对数配分的上界。把该公式中的 $\mu$ 换成 $t$，$T$ 换成 $T_\lambda$，并将 $H_l$ 换成
$$
      H_l'(a,s)=\sum_b a_b^2 c_b^{T_\lambda}
           -\sum_D V_D^+(a)+2\sum_x H\cdot s_x .
$$
这是因为新增的实场已经带 $t^2$，对于每个固定盒，其与一次旋转项的乘积在余项中。给定盒外对实场项仍可作 Jensen。原环面的均匀纯虚偏移加实场转移正自伴，故仍可用幂迹不小于首本征值同次幂的方向。

沿同文的联合聚点，给定表、格子与自旋的遍历分量后，内部自旋律为该零场分量。以 $\nu_n$ 表磁化为 $mn$ 的态，$m=0$ 时 $\nu_n$ 与 $n$ 无关。新增的每点项在这一条件下恰给 $2mH\cdot n$。按[预测误差 (5)–(7)](pressure-stiffness.md#二局部方差恢复及频率上界)，每盒的二次项至多是
$$
             (a_D,\mathcal K_{\nu_n}^{T_\lambda,T_\lambda}a_D)
                +(a_D,P_D a_D)+C_\lambda l^{5/2}.
$$
这里 $P_D$ 可取同文的统一矩阵乘 $\sum\lambda_j^2$。这个误差可以在所有方向上同时控制。

令
$$
           B(n)=\begin{cases}
                     \rho |T_\lambda n|^2 ,&m>0,\\
                     \kappa\sum_j\lambda_j^2 ,&m=0.
                  \end{cases}
$$
[有序刚度](stiffness.md#定理)及[零磁化公式 (3)](pressure-reverse.md#一零磁化时的格点输入)给出曲率谱在非零小频率的算子上界 $B(n)+o(1)$，对 $n$ 一致。有序时用有限种基本转动的混合式，零磁化时不同平面由内部反射正交。因此
$$
      (a_D,\mathcal K_{\nu_n}^{T_\lambda,T_\lambda}a_D)
            \le B(n) l^3+
                    \int \omega(k)|\widehat a_D(k)|^2\frac{dk}{(2\pi)^3},
$$
$\omega$ 为与 $n$ 无关的非负有界函数，非零频率趋零时 $\omega(k)\to0$。第一项使用了 (4)。将实场与 $B(n)/2$ 在**同一方向**上相加再放大至最大，所有剩余误差就不再读 $n$。依次送体积、$t$、$1/l$ 和随机反射的误差至相应极限，按同文 (7)–(8) 误差消失。即得 (1) 上界，所有聚点一致。

## 三　体电荷能量及联合凸对偶

将[单荷扇区拼接](density-energy.md#一扇区和横截面的拼接)中的 $q$ 换为 $\mathbf q\in\mathbb Z^d$。删边仍按总荷分解，不同分量可分别给定符号。固定小方块的下凸包至多用 $d+1$ 个整数荷向量，剩余点可按坐标取整分摊，单点球面支持每个整数荷向量，因相应复坐标及其共轭的幂乘积不恒零。用任一单坐标的超线性界即得对整个向量的强制增长。故固定向量密度的体能量存在并有
$$
         e(x)=\sup_\lambda[\lambda\cdot x-\mathcal P(\lambda,0)].
$$
当 $m>0$ 时，
$$
              e(x)=\frac{\|x\|_1^2}{2\rho}+o(|x|^2)
                  \qquad (x\to0).                                   \tag{5}
$$
当 $m=0,\kappa>0$ 时右端换成 $\|x\|_2^2/(2\kappa)+o(|x|^2)$。若 $m=0,\kappa=0$，则 $e(x)/|x|^2\to\infty$。这些结论由 (1) 的局部一致性、单个坐标上的[全局二次下界](pressure-reverse.md#定理)及对偶给出。任一坐标单独反号不变，凸性允许将其余坐标都改为零。正系数情形因此可把最优 $\lambda$ 限制到 $O(|x|)$；系数零时只用小参数二次上界测试对偶即可。

进一步在 $m>0$ 时定义热力学压强的联合凸对偶
$$
        I(x,b)=\sup_{\lambda,H}\{\lambda\cdot x+H\cdot b
                                            -\mathcal P(\lambda,H)\}.
$$
这里仅指凸对偶，不赋予不对易磁化和电荷一个联合测量。对任意 $|b|<m$，
$$
 \boxed{\quad
        \lim_{t\downarrow0}t^{-2} I(tx,b)
          =\frac1{2\rho}\min_{w}
                   \sum_{j=1}^d\frac{x_j^2}{w_j},
 \quad
      \sum_{j=0}^d w_j=1,\qquad
      w_j\ge\frac{|P_j b|^2}{m^2},\quad
      w_0=0\ \text{若}\ P_0=0 .
       \quad}                                                       \tag{6}
$$
零除零取零，非零分子除零取正无穷。收敛在 $x$ 有界、$b$ 离球面有正距离的内紧集一致。

证明先将对偶变量写成 $t\lambda,t^2 H$。缩放压强同时至少为 $m|H|$ 和 $\rho\|\lambda\|_\infty^2/2$。前者用实场凸性及对化学势的偶性，后者用反号及单坐标下界。两项取固定凸组合，让 $|H|$ 的系数仍严格大于 $|b|$。因而对偶上确界限制到公共紧集，(1) 给出极限为 $F^*(x,b)$。

最后令 $b,w$ 同时变化，右边的最小值定义下半连续凸函数，球外取正无穷。这由平方透视函数的凸性和 $w$ 的紧性即得。其共轭先对 $x$ 优化，得
$$
       \sup_{w,b}\left[H\cdot b+
                    \frac{\rho}2\sum_{j=1}^d w_j\lambda_j^2\right].
$$
固定 $w$ 时可在各非空子空间中让 $P_j b$ 沿 $P_j H$ 取长度 $m\sqrt{w_j}$，若投影为零则任取方向。这样 $|b|=m$，令 $n=b/m$，恰恢复 (1) 中的最大值。反向每个 $n$ 都给允许的 $w$。由双共轭得 (6)。特别对一个平面、$b$ 垂直于该平面，系数为 $[2\rho(1-|b|^2/m^2)]^{-1}$。

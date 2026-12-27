# 原表稍增键后，普通盒内任意两点的冻结距离

研究推导，待复核。三维最近邻 $N=3,4$，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。按真正零场的平移不变态 $\pi$ 抽取 $r_i=|\Pi_P s_i|$，两块 $P,P^\perp$ 维数均为一或二。记 $a=\dim P$，$C^r_{D,\gamma}(x,y)$ 为 $D$ 内自由单位 $a$ 分量模型的点积，键强 $\gamma r_i r_j$。令 $d_{D,\gamma}=-\log C^r_{D,\gamma}$，$Q_L=[-L,L]^3$ 只取整点。

固定 $0<s\le1$。存在 $C_s,c_s>0$，使 $L\ge2$ 时，写 $H_s(L)=\exp(C_s\sqrt{\log(eL)})$，有
$$
 \boxed{\quad
   \Pr_\pi\Big(\max_{x,y\in Q_L}d_{Q_{2L},\beta+s}(x,y)>H_s(L)
                   \ \Big|\ r_{Q_{4L}^c}\Big)
          \le C_s\exp(-c_s\log^2 L).
       \quad}                                                         \tag{1}
$$
平移同样成立。允许任意相容的外半径条件核，包括先在嵌入大偶周期的盒中取条件。只在冻结后改键，无易轴也不改抽表参数。下文先给不取条件时的更精细估计。

## 只用同阶大小的自由盒

有固定 $A$ 使每一对 $x,y\in Q_L$ 有
$$
                   \pi C^r_{Q_{2L},\beta}(x,y)\ge c L^{-A}.           \tag{2}
$$
说明一种不用大幂次截断的办法。以原点为中心，轴上 $2m e_1$ 处的原自旋二点至少为 $c m^{-2}$。这是[不可和时的轴向下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，原核不可和由[切面判据](../doubling/critical.md#每个尺度区间保留一定比例的尺度)给出。由[全格自由条件识别 (6)](../resample/mass.md#无磁化发散点)，退火全格单位点积也至少为此量的常数倍。沿定表的路取首次离开 $Q_m$ 的步，用[单段切割 (2)](../enhancement/exit.md#按一条路切开)，得
$$
      c m^{-2}\le C\sum_{v\in\partial_{\rm in}Q_m}
                               \pi C^r_{Q_m,\beta}(0,v).
$$
可从有限自由图取极限。由对称性在 $v_1=m$ 上有一处 $v$ 的读数至少 $c m^{-4}$。把盒子关于 $x_1=m$ 反射，在两盒之并上用[冻结距离三角式](../resample/mass.md#平移不变态中的轴向距离)，再用半径表的正关联，得到从 $0$ 到 $2me_1$ 的退火下界 $c m^{-8}$。奇距离再接单步，有界小距离直接用单步。可将两个盒都放在沿轴的线段的 $m$ 邻域内。一般的 $x,y$ 按三个坐标相继移到位，每段长度至多 $2L$，两侧余量足够。再用三角式和格条件即得 (2)。

## 两份表比较

记 $D=Q_{2L}$。对任何 $\gamma$ 属于固定正紧区间，
$$
           0\le \partial_{\log r_i}\log C^r_{D,\gamma}(x,y)\le C_0
                  \qquad(0<r_i\le1).
$$
圆周由[零场两腿的单点代价 (2)](../enhancement/negative.md#对数的坐标代价)去掉显式端点长度即可。符号用[一颗星的凹性](../dilation/star.md#下降的强度)或同一标记步证明。下界是 Ginibre 或 Griffiths。取 $0<\delta\le1$ 使 $\beta e^{2\delta}\le\beta+s/2$。先把 $r_i$ 降为 $\min(r_i,e^\delta r_i')$，然后比较键，得到
$$
  d^{r'}_{D,\beta+s/2}(x,y)
    \le d^r_{D,\beta}(x,y)
          +C_0\sum_{i\in D}(\log r_i-\log r_i'-\delta)_+ .            \tag{3}
$$
将第一张表限于 (2) 左边随机量至少 $c L^{-A}/2$ 的事件，概率至少 $c L^{-A}/2$。由[整表超额 (2)](slack.md#隔开两个事件)，对 $z\ge1$ 有
$$
   \Pr_\pi\{d_{D,\beta+s/2}(x,y)>C+A\log L+z\}
       \le C L^A\exp\{-c z\exp(-C B_s-C\sqrt{B_s\log(eL)})\},
           \qquad B_s=\log(e/s).                                    \tag{4}
$$
特别把 $z$ 取为 $\exp(C'B_s+C'\sqrt{B_s\log(eL)})$，对点对取并仍可将右边压到 $C\exp(-\log^2 L)$，其中 $C'$ 足够大。这里还没有要求 $s$ 固定。

## 给定盒外半径

用 $Q_{4L}$ 的 $X+$ 真自旋外界作所有半径条件律的上界，$Y+$ 作下界，$X\in P,\ Y\in P^\perp$。这种[两块的极端外界](../resample/spray.md#半径的最大外界和最小外界)也夹住 $\pi$ 的内部边缘。将上界整个旋转到下界。其内部的非负场表为 $H_i=\beta d_i^\partial$，$d_i^\partial$ 为出边数。在 $Q_{2L}$ 上用[对数坐标的速度 (3)–(4)](turn.md#两个方向的场)，式中中心项 $H$ 换成 $H_i=0$。所用圆周在相应端点没有二次势，邻点的同向均值至多为 $C L^{-\alpha}$，其中 $\alpha>0$。此界在[三分量同向盒](../resample/coupling.md#在同一份耦合上控制多处例外)和[四分量同向盒](../enhancement/weak.md#单点高矩与弱侧)的证明中均可直接取内场为零。也可将同向盒缩到邻点周围任意含它的边长 $\lfloor L/2\rfloor$ 的小立方体，取遍相对位置平均，再用 $L^{-1/2}$ 量级的内场与去穿边代价。

故由同样的二次幂高矩，考虑任意一份上侧无条件表与下侧有条件表时，内盒上可耦合使各点 $r_i^{\rm up}\le e^{\delta'}r_i^{\rm low}$，除概率至多 $C_s e^{-c_s\log^2 L}$，其中 $(\beta+s/2)e^{2\delta'}\le\beta+s$，$\delta'>0$ 固定。具体先将上侧表升至 $X+$，下侧表降至 $Y+$，粘合两端的随机序和中间的旋转。在其余事件上由键序直接应用 (4)，得到 (1)。在极限表中只要对任意有限组外半径事件取混合，再用条件期望收敛即可。

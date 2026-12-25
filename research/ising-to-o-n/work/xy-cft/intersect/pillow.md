# 方柱无缝切分的三个幂迹

**研究推导，待复核。** 三维最近邻零场 XY，空间为 $2d\times2d$ 周期，普通时间周期 $T$，$d,T\ge 8$。沿方柱而非横带切开两次读数的迹。这样可把任意量子外插入全部放在外面，无须留缝。代价由一个矩阵的相邻幂迹给出。下文在 $\beta_\chi$ 取得多尺度上界，并给出一项有逆权的无损变式。尚未取得无缝的传播界。

## 四分之一截面

将空间切成四个 $d\times d$ 方块，标为 $00,10,11,01$，切口穿过键。每块为时间周期 $T$ 的完整方柱。每条过切口键用[实 Gram 分解](../../ising-ii/thermal.md#周期条带分解)
$$
         e^{\beta s\cdot s'}=\langle v(s),v(s')\rangle ,
           \qquad \|v(s)\|=e^{\beta/2}.
$$
把沿 $x$ 方向穿过两侧的全体指标合成空间 $X$，沿 $y$ 的合成 $Y$。内部按通常 Gibbs 权积分，单柱的振幅为 $K:X\to Y$。这是实 Hilbert–Schmidt 算子，因特征向量逐点范数有界。把另三块按越过的相邻边作镜像标号，彼此接触的两个同向面总是逐点配对，连周期接缝处也如此。

记 $P$ 为 $00$ 柱，$E$ 为另外三柱的并。给空图记号
$$
     G=K^*K,\qquad Z_j=\operatorname{Tr}G^j\quad(j=1,2,3).
$$
则 $Z_1$ 是 $P$ 与自身沿全部切口合成的双面方形的配分，$Z_2$ 是原环面配分，$Z_3$ 是 $E$ 的双面图配分。确实，在任一块，两张 $x$ 面接同一邻块，两张 $y$ 面也接同一邻块。原图的块序为
$$
             00\xrightarrow{x}10\xrightarrow{y}11
                         \xrightarrow{x}01\xrightarrow{y}00 .
$$
删去 $00$ 留下从 $X$ 到 $Y$ 的三块链 $KG$，反射闭合即得 $Z_3$。特别地，$Z_3\le Z_2^{3/2}$，无须另证三重盖比较。

在 $P$ 内放一组实或复插入，允许对整数时间移位作有号求和，记其矩阵为 $D:X\to Y$。在 $E$ 上若干普通时间的切口放量子收缩，每枚可任意联合三个块，记其共轭矩阵为 $B:X\to Y$。两侧支撑与公共边界保持至少三格距离。在[整数切口的欧氏实现](../energy/band.md#整数插入的欧氏块)中，原图的归一化读数为 $\operatorname{Tr}(B^*D)/Z_2$。外部的 Hilbert–Schmidt 平方由 $E$ 与共轭副本同时闭合得到。普通时间方向未反转，同一时刻两份插入落在不同空间块，合成张量积收缩。所用双面图沿普通时间仍是固定截面上最近邻正转移，故 Schatten Hölder 给 $\|B\|_2^2\le Z_3$。可先取有限三角核，再按真实切口的强收敛与范数下半连续性撤去截断。于是
$$
 \boxed{\quad
   \frac{|\operatorname{Tr}(B^*D)|}{Z_2}
       \le e^{\Psi}\frac{\|D\|_2}{\sqrt{Z_1}},\qquad
   \Psi=\frac12\log\frac{Z_1 Z_3}{Z_2^2},\qquad
   0\le\Psi\le \tfrac14\log\frac{Z_1^2}{Z_2}.
 \quad}                                                               \tag{1}
$$
令 $\sigma=G/Z_1$。确切损失 $2\Psi=\log(\operatorname{Tr}\sigma^3/(\operatorname{Tr}\sigma^2)^2)$ 只测量谱权的离散程度。即使 $\sigma$ 的秩很大，只要非零谱平坦也无损失。

## 双盖与四条棱

设 $\mathcal T_s$ 是[标准自由侧面柱的端角曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)。取 $T\le d$，$T\ge128$，令 $h$ 为不超过 $T/64$ 的最大二次幂。则
$$
 \boxed{\quad
 \Psi\le C_\beta T\left(1+
      \sum_{s=1,2,4,\ldots,h}\frac{\mathcal T_s}{s}\right)
                  +C_\beta\frac{d}{T}\mathcal T_h .
 \quad}                                                               \tag{2}
$$
$T\ge d\ge128$ 时用不超过 $d/64$ 的最大二次幂作 $h$，去掉末项亦成立。在 $\beta_\chi$ 已有[零磁化处的曲率界](../../continuity/onset.md) $\mathcal T_s=o(s)$，故在 $T\le d$、$T\to\infty$ 时，右侧为 $o(T\log T)+o(d)$。若另有 $\sum_{j\ge0}2^{-j}\mathcal T_{2^j}<\infty$ 则改进为 $O(T)+o(d)$。

**证明。** 双面方形有两张，全部 $x,y$ 过切口键都在两张之间。原环面对它是沿全部 $x$ 过切口键交换的双盖。事实上以块的两个位之和模二为张号，第一位为盖内标号即可。令 $a$ 为这批 $x$ 键上从第零张指向第一张的单位偏移，其余为零。由[双盖比较](../../continuity/winding.md#双盖恒等式)与[实角二次界](../../walsh/finite/opposite.md)，
$$
             \log(Z_1^2/Z_2)\le (\pi^2/4)\mathcal E(a).
$$
这里 $\mathcal E$ 是双面图无偏移时的角曲率。先把每张 $x$ 面最靠 $y$ 边的两排端点从偏移中去掉，即只把每一面两个角处的纵线删去。改动项至多 $C T$ 条边，裸二次型上界为 $C_\beta T$，用正半定二次型三角不等式即可。记剩余的 $x$ 端点为 $A$，所有 $y$ 端点为 $B_0$，两者在单柱中不交。

用[任意相位的 Rayleigh 比较](../../lee/phase/rayleigh.md#任意偏移的比较)在两张上同时加标签并把强度送至无穷。第零张的所有 $A,B_0$ 角固定为零，第一张的 $B_0$ 角固定为零，$A$ 角固定为恰抵消 $x$ 键偏移的角度。各过切口键至此角差恒为零，第二张内恰剩单柱自由侧面、时间周期的 $T_P(A,B_0)$。标签用随参数转动的角，新增边强为零时原二次型不变。在强场极限可先改变量令场朝向固定，再对其余有限键求导。因此
$$
                \mathcal E(a)\le C_\beta T+2T_P(A,B_0).
$$

在每张 $x$ 面按到 $B_0$ 的距离 $u$ 划分。$u<8$ 的部分用单点裸界，代价 $O_\beta(T)$。对 $8s\le u<16s$、$s<h$ 为二次幂的部分，按半径 $s$ 的格盒覆盖，共需 $O(T/s)$ 片。剩下 $u\ge8h$ 用半径 $h$ 的盒覆盖，片数 $O(dT/h^2)$。由[固定端曲率分片次加](../../lee/series.md#串联与分片)，只需分别控制各片到 $B_0$ 的曲率。将片锁到第一端，盒中心四倍半径以外锁到第二端。时间圆周不在该盒折返。补齐缺边，再按[六面比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)，每片至多 $6\mathcal T_s$ 或 $6\mathcal T_h$。当 $T\le d$ 时 $h\asymp T$，否则 $h\asymp d$。代入即得 (2)。

## 仅在外部支付逆权

设 $G$ 的正谱支撑为 $P_G$。对任意 $\varepsilon>0$ 有
$$
 \frac{|\operatorname{Tr} B^*D|}{Z_2}
 \le
 \left(\frac{\operatorname{Tr}D(G+\varepsilon)D^*}{Z_2}\right)^{1/2}
 \left(\frac{\operatorname{Tr}B(G+\varepsilon)^{-1}B^*}{Z_2}\right)^{1/2}.     \tag{3}
$$
这是在虚指标上放入互逆平方根的 Cauchy 不等式。若 $B(1-P_G)=0$ 且第二因子在零端有界，可令 $\varepsilon\downarrow0$。第一因子此时是**原平环面**上相邻两块各有一份插入及其共轭的读数平方根。第二因子在空外部 $B=KG$ 时恰为一。若能对全部允许的 $B$ 以 $e^{o(d)}$ 控制第二因子，即可在原几何用两枚互离的内插入作消去。由于 $G$ 的小谱和核，空外部的等式本身尚不能推广给任意 $B$。允许先选 $\varepsilon$ 随 $d$ 变化，此时还要将第一因子中附加的 $\varepsilon\|D\|_2^2/Z_2$ 计入。

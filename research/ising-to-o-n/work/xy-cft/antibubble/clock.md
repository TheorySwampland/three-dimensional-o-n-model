# 用一侧的稳定性比较两份删圈记录

**研究推导，待复核。** 在任意有限连通 XY 图上取中性整数荷 $A,B$，两份物理流的源是 $A,-B$。将和方向配对，在各点放 $|A_x-B_x|$ 枚相应符号的外腿。$T_i$ 是所有开迹在 $i$ 的总单纯形份额，包括外端接合。以 $E_{A,B}$ 表这两份流及配对各自归一后的期望。令
$$
        R_{ij}=Z(A+i-j)/Z(A),\qquad S_{ij}=Z(B+i-j)/Z(B)
$$
为初始有向核。本页比较
$$
               L(v)=E_{A,B}\exp(-\textstyle\sum_i v_i T_i)
$$
在不同非负速率 $v$ 下的下降。只须控制 $R$ 在已有速率下的稳定性；$S$ 只取一个方向的初值。

## 两个位置集

取互不相交的非空位置集 $I,J$，$I$ 不碰 $A-B$ 的支撑。用 $\operatorname{av}$ 表对所列位置独立均匀平均。给定 $g>0,\ M\ge1,\ 0<\beta\le1$，设
$$
 \begin{aligned}
     R_{ij},R_{ji}&\le M g,\qquad
        R_{ij}R_{ji}\ge\beta g^2               &&(i\in I,\ j\in J),\\
     \operatorname{av}_{j,k\in J}R_{jk}&\le M g.
 \end{aligned}                                                       \tag{1}
$$
固定 $0<\epsilon<1$，假设
$$
  \operatorname{av}_{i\in I,j\in J} R_{ij}S_{ji}
                               \le \epsilon\beta g^2/128 .            \tag{2}
$$
存在仅依赖 $M,\beta,\epsilon$ 的 $\delta,c>0$，使得只要
$$
  \operatorname{av}_{i\in I,j\in J}
     \sum_a v_a (R_{ia}R_{aj}+R_{ja}R_{ai})\le\delta g,             \tag{3}
$$
就有
$$
   \boxed{\quad L(v)\ge\epsilon
        \quad\Longrightarrow\quad
             -\frac{d}{dt}L\big(v+t\mathbf1_I/(|I|g)\big)
                              \bigg|_{t=0}\ge c .\quad}              \tag{4}
$$

## 只取一个根圈的二访

先在任意现态工作。记振幅为 $p$，两个余背景为 $A',B'$，有向核为 $U,V$，如 $U_{ij}=p_i p_j Z_p(A'+i-j)/Z_p(A')$。从同一 $i$ 开根圈，$A',B'$ 的圈测度分别为 $\mu_i^+,\mu_i^-$，总质量均为 $p_i^2$。用 $\tau_j$ 表根圈在 $j$ 的时间。以 $d_i$ 表现态中物理源 $A',-B'$ 的开迹在 $i$ 的总时间期望。若 $A'-B'=A-B$，则对 $i\in I$、支于 $J$ 的任意 $w\ge0$，
$$
   \frac12\sum_j w_j U_{ij}U_{ji}
      \le \sum_j w_j U_{ij}V_{ji}
          +\sqrt{2d_i \int (\textstyle\sum_j w_j\tau_j)^2 d\mu_i^+}.
                                                                    \tag{5}
$$
事实上[根圈的第二处标记](../conductance/asymmetry.md#两个任意背景)给出密度平方根 $f_+,f_-$ 及 $0\le b\le1$，对共同参考测度
$$
  \int(f_+^2+f_-^2-2bf_+f_-)=2d_i,\quad
  \int \tau_j b f_+ f_-\le U_{ij}V_{ji}/2,\quad
  \int\tau_j f_+^2=U_{ij}U_{ji}/2.
$$
用 $(f_+-2bf_-)_+^2\le f_+^2+f_-^2-2bf_+f_-$ 及 Cauchy 即得 (5)。

另由[带背景的两访](../../switch/background.md#定理)，
$$
       \int (\textstyle\sum_j w_j\tau_j)^2d\mu_i^+
          \le 4\sum_{j,k} w_jw_k U_{ij}U_{jk}U_{ki}.                \tag{6}
$$
确实先放大到访问指标乘 $p_j^2$，根圈带因子 $p_i^2$，故把所引无振幅核改为 $U$ 时恰好相消。$j=k$ 亦可用。

## 取已有记录的平均

以速率 $v$ 跑时间一的[双份删圈](../separated/erasure.md#删圈与改变初始荷)。用初始零背景记录为参考，$F_A,F_B$ 是初始背景 $A,B$ 的密度平方根。记末振幅为 $p$，末背景分别为 $A',B'$，有向核如上。定义记录上的次概率
$$
                d\nu=\prod_z p_z^{|A_z-B_z|} F_A F_B\,d\mathbb P_0 .
$$
由[先读开迹的交换](affinity.md#两种记录)，
$$
        \nu(1)=L(v),\qquad
       -\partial_{v_i}L(v)=\int d_i\,d\nu .
$$
两式都在删圈后加进 $A-B$ 的外腿，留第二份背景的整体反号，得到两份剩余配分 $Z_p(A') Z_p(B')$；第二式保留这些开迹在 $i$ 的绝对时间。

在初始 $A$ 的记录律 $\mathbb P_A$ 下有
$$
   E_A U_{ij}^2\le R_{ij}^2,\qquad
   E_A|U_{ij}-R_{ij}|^2\le R_{ij}\sum_a v_a R_{ia}R_{aj}.
$$
第一式用[记录的二阶矩](../separated/erasure.md#有向二点核的微分)，第二式先展开平方，再在 $R_{ij}-E_A U_{ij}$ 上按 $1-e^{-t}\le t$ 和背景一访。另有 $E_B V_{ij}^2\le S_{ij}^2$。所以
$$
     \int U_{ij}V_{ji}\,d\nu\le R_{ij}S_{ji},\qquad
     \nu(D)\le\sqrt{\mathbb P_A(D)}
$$
对任意记录事件 $D$ 成立。

只保留 $\operatorname{av}_{j,k} U_{jk}\le C_0 g$ 的记录，再对每个 $i$ 只保留 $U_{ij},U_{ji}$ 和初值分别相差至多 $\beta g/(4M)$ 的 $j$。由 (1)、(3) 及上述二阶估计，前一项所失 $\nu$ 质量至多 $\sqrt{M/C_0}$，后一项所失的平均 $\nu$ 质量至多 $C_{M,\beta}\sqrt\delta$。这里也可将均匀的 $i,j$ 抽样一起放在记录空间中。固定 $C_0$ 大再取 $\delta$ 小，可使两项之和至多 $\epsilon/2$。

在 (5) 中 $w_j$ 取 $1/|J|$ 乘上述两项保留指示。好对上 $U_{ij} U_{ji}\ge\beta g^2/2$，且各因子至多 $2Mg$。故 (6) 至多 $16M^2 C_0 g^3$。对 (5) 按 $\nu$ 及 $i$ 平均，并用 (2)，得
$$
        \epsilon\beta g^2/8
            \le \epsilon\beta g^2/128+
                    C_{M,C_0} g^{3/2}
                       \left(\operatorname{av}_{i\in I}
                                          \int d_i\,d\nu\right)^{1/2}.
$$
即为 (4)。

若用两点集的若干层依次运行时钟，(3) 中需计入前面全部已用速率，包括本层已经运行的部分。因此不要求任意删圈历史有统一下界。

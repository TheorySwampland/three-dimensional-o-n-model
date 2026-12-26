# 成对磁窗只需在一侧扣除交项

**研究推导，待复核。** 零场有限图，取[分组磁窗](../sign/junction.md)的 $N=2,3$、记号 $X,Y,K,Z,I$。给定分别支在两端 $A,E$ 上的非负表 $f_i,g_i$，$1\le i\le m$，单张表的 $K$ 方差至多一。则
$$
 \boxed{\quad
 I(A,E)\ \ge\ c\sum_i K(f_i,g_i)
   -\min\left\{\sum_{i<l}K(f_i,f_l),\;
                \sum_{i<l}K(g_i,g_l)\right\}.
       \quad}                                                        \tag{1}
$$
允许两张同侧表重合。也适用于[固定活动平面长度](../sign/curvature.md)后的 XY 图，此时 $K$ 与 $I$ 都取该条件图的量。

## 一侧保留全场

写 $f=\sum_i f_i$ 和 $g=\sum_i g_i$。由[硬钉扩张及垂直两块比较](../sign/junction.md#任意分组的界)，
$$
                   I(A,E)\ \ge\ \log\frac{Z(f+g)}{Z(f)Z(g)} .
$$
在任意非负的 $X$ 场下，$X$ 单项式间协方差非负。确实给定全体 $|X|$ 时由符号 Griffiths 得到，且每个单项式的条件均值非负并随绝对值表逐项不减。绝对值仍满足[格条件](../resample/spray.md#半径的最大外界和最小外界)，因为符号配分现在多出的非负场仍可用 Griffiths 算混合偏导，补空间维数至多二。逐项展开指数得
$$
 \frac{Z(f+g)}{Z(g)}
       \ \ge\ \prod_i\frac{Z(f_i+g)}{Z(g)}
       \ \ge\ \prod_i\frac{Z(f_i+g_i)}{Z(g_i)} .
$$
第二步用 $g\ge g_i$。再用原单对的对数下界 $c K(f_i,g_i)$ 和
$\log Z(f)\le\sum_i\log Z(f_i)+\sum_{i<l}K(f_i,f_l)$，交换两侧，即得 (1)。

## 一列目标的指数尾

用[一列成对窗口](../sign/cascade.md#一列成对的窗口)的三维 $N=2,3$ 记号和全部条件。给出旧点集 $A$ 和各窗口的配对，其中 $e_{D_i}(A)\ge e>0$，$1\le i\le m$。写
$$
      q=\sqrt{e/L_j},\qquad
      b=\left\lceil C_0\log(2+m)\min\{\sqrt{eL_j},1/\sqrt{eL_j}\}
                                                       \right\rceil .
$$
$C_0$ 为足够大的常数。再喷洒 $0<s\le1$ 至允许的时刻得 $A'$，则
$$
 \boxed{\quad
  \Pr\left(\frac1m\sum_i e_{W_i}(A')<
               \frac{c s^2 q}{1+j}\ \middle|\ A\right)
                  \ \le\ C\exp\left[-c s^2 m q/b\right].
       \quad}                                                        \tag{2}
$$
特别有 $b\le C\log(2+m)$。原指数用的是 $\min(e,L_j^{-1})$，这里取两者几何平均。若二者相差一个足够大的对数因子，$b=1$。

依[固定分支探针](../sign/cascade.md#用小容量集合不易击中的探针)在每个目标中取一张，原点集和探针上的相应两表有质量 $c_1\sqrt{eM_j}$ 和 $c_1\sqrt{M_j/L_j}$。同对交项至少 $c_2 q$。在任一间隔至少 $b$ 的下标子集 $H$ 上，(1) 扣掉的一侧至多
$$
       C|H|\min(e,L_j^{-1})\log(2+m)/b \le c_2 c |H|q/2 .
$$
若两端尚未相遇，转角代价至少 $c_3 |H|q$。每个长 $2b$ 的整段中，以一半概率不取目标，否则在前 $b$ 个位置均匀取一枚。各段独立。当 $m\ge4b$ 时，除去概率 $Ce^{-c m/b}$，至少取得 $c m/b$ 枚。用[两次时钟](../sign/stiffness.md#条件不相连概率)，所有探针都未遇 $A'$ 的条件概率至多 $C e^{-c s^2 m q/b}$。反向先给 $A,A'$，此概率至少为
$$
                 \exp\left[-\frac{C(1+j)}b\sum_i e_{W_i}(A')\right],
$$
因为每枚探针的命中概率至多 $C(1+j)e_{W_i}(A')$，且每段以一半概率留空。结合即得 (2)，$m<4b$ 时放大常数。移到全格以及给定更早同源可达集仍按[后选目标的条件核](../sign/cascade.md#后选目标和条件核)。

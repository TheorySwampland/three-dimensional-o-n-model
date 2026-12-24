# 同根多臂的条件时间只需较低一阶的对数

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。本页假设 $\limsup_R Rg_R>0$。采用[二荷下界](triangle.md#对二荷的推论)的记号，$z=s^1+\mathrm i s^2$，$V(F,G)=\langle z_F\bar z_G\rangle$，$g_r=V(0,re_1)$，$b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$，$c_r=b_r/(\sqrt2 g_r)$。有 $rg_r\to a>0$，$0<c_r\le1$，全部大半径满足[二荷矩估计的假设](../reconnect/power.md#结论)。

给充分大的二进半径 $r$，取 $I=\{i:\alpha r\le |i|\le\beta r\}$，$0<\alpha<\beta<\infty$ 固定。外窗 $W$ 非负、有限支撑，$V(0,W)=1$，$\sup_{i\in I}V(i,W)\le C_0$。例如 $W=h_s$ 是半径 $s\gg r$ 的非负光滑厚壳，按原点二点归一。令
$$
   A_k(W)=\langle z_0^k\bar z_W^k\rangle/k!,\qquad
   \lambda_i=\frac{\langle z_0^k\bar z_i\bar z_W^{k-1}\rangle}{k!\, A_k(W)},
   \qquad \Lambda=r^{-2}\sum_{i\in I}\lambda_i .
$$
$k\ge2$ 固定。$0<A_j(W)\le1$，上界由[同号逐根比较](../plateau/row.md#有限图)给出。读 $k$ 条同图指定的 $0\to W$ 普通桥，按总质量 $A_k(W)$ 除成概率，$\mathbb E_*$ 表其期望，$T_i^1$ 为第一条臂的真实时间。无限体积时也可在充分大的有限偶周期图先做路径计算，以下矩的上界取热力学上极限，单次时间和 $\lambda_i$ 用物理矩取限。

## 结论

有常数 $C,B$ 可依赖于 $k$、模型及固定几何，使任意整数 $l\ge1$ 满足
$$
   \boxed{\qquad
      \mathbb E_*\left(\frac{\sum_{i\in I} T_i^1}{r^3 b_r}\right)^{2l}
         \le (Cl)^{Bl}
            \frac{1+\Lambda}{c_r^{2k} A_{k-1}(W)^{k-1}} .
       \qquad}                                                     \tag{1}
$$
特别，若[真切口下界 (6)](../positive/orbit.md#晶格轨道)在 $I$ 上成立，系数为 $c_r$ 的固定正倍数，则
$$
    \boxed{\qquad
                \Lambda\le C'
               \big(1+\log(1/c_r)+\log(1/A_{k-1}(W))\big)^{B'} .
       \qquad}                                                     \tag{2}
$$
关键是 (1) 中归一时没有额外付出 $A_k(W)^{-1}$，且 $\Lambda$ 只出现一次。下文不要求各点 $\lambda_i$ 的密度一致有界。

## 两类积分

记 $D=|I|^{-1}\sum_{i\in I}z_i^2$。用[交替切口](../reconnect/transverse.md#同一份平面矩的两种保留)在第一条臂依时序先放负二荷，再放正二荷，交替 $2l$ 次，其余臂保持指定配对。有
$$
 \mathbb E_*\left(\frac{\sum_{i\in I}T_i^1}{|I|}\right)^{2l}
       \le \frac{(2l)!}{A_k(W)}
                  \left\langle z_0^k\bar z_W^k\, |D|^{2l}\right\rangle .
                                                                    \tag{3}
$$
这里每条指定桥以一对 $z,\bar z$ 计。保留一份编号配对已足够，允许同一个停留被多次切开，有序单纯形恢复无序幂只付 $(2l)!$。其余所有平面配对非负。

展开右侧，正二荷位置为 $x_1,\ldots,x_l$，负二荷位置为 $y_1,\ldots,y_l$，全部独立均匀于 $I$，记平均为 $\mathbb E_I$。将[成组抽取 (1)](group.md#两个正号组)用于
$$
       H=z_0^k,\qquad G=\prod_{a=1}^l z_{x_a}^2,\qquad
       Y_{[k+2l]}=\bar z_W^k\prod_{a=1}^l\bar z_{y_a}^2 .
$$
每次抽走 $k$ 枚反标签与 $H$ 同表，记其中来自 $I$ 的有 $h$ 枚，来自 $W$ 的 $k-h$ 枚。设 $J$ 为选中的编号，$J_*$ 为其中来自 $I$ 的编号表，位置写作 $y(u)$，重复时仍分开记。

第一份表有
$$
     \frac{\langle H Y_J\rangle}{A_k(W)}
         \lesssim_k
       \frac{r^{-h}}{A_{k-1}(W)^{k-1}}
          \left(1+\sum_{u\in J_*}r\lambda_{y(u)}\right).
                                                                    \tag{4}
$$
$h=0$ 时直接成立。$h>0$ 时在[删根交错 (2)](group.md#删掉一枚真根的交错)取 $U=r\sum_{u\in J_*}\delta_{y(u)}$。左侧提取 $h$ 次项，其中一项正是所求的表乘 $r^h$ 除固定阶乘。右侧一次对数导数为 $k\sum_{u\in J_*} r\lambda_{y(u)}$。低阶的对数导数至多 $C_k/A_{k-1}(W)$，因为 $r V(0,y(u))\lesssim1$，各反端在固定正源 $z_0$ 下逐根分出即可。这一步也处理了两枚来自同一个 $y_a$ 的反端。

第二份表只余 $h$ 枚 $\bar z_W$，另有两种内部标签。先以真空作第二表，对每一枚 $\bar z_W$ 用[常数一的根式交换](../reconnect/exchange.md#结论)抽掉一对。它只能与一枚正 $x$ 配对，二点不超过 $C_0$。代价至多 $(Cl)^{2h}$ 乘所有可能抽法所得的余表之和。每一余表是
$$
               C_*=\left\langle\prod_{a=1}^l
                              z_{x_a}^{u_a}\bar z_{y_a}^{v_a}\right\rangle,
       \qquad 0\le u_a,v_a\le2,\qquad
              \sum u_a=\sum v_a=2l-h .
$$
把 $2l$ 个指数中等于二的数目记作 $q$，等于一的数目记作 $p$。两个指数表各移走 $h$ 枚单腿，因此
$$
                   2q+p=4l-2h,\qquad q\ge2l-2h .
$$

## 保留任意一枚未平均的位置

对任一个 $y_a$，先固定它的任意值 $y\in I$。有
$$
       \mathbb E_I[C_*\mid y_a=y]
                \le (Cl)^{Bl} b_r^{q}\, r^{-p/2}.                 \tag{5}
$$
确实，将全部位置同时平移 $w\in Q_r$ 再作 $w$ 的均匀平均，物理矩由平移不变保持原值。其它位置各自的 $I+w$ 均含在同一 $Q_{Cr}$ 中，把对应平均按配对非负性放大到该大盒上的和乘 $C r^{-3}$。最后 $y+w$ 也按大盒一次平均放大。所有位置现在独立求和。在大盒上 $r^{-3}\sum z_x$ 的 $2l$ 阶范数至多 $C\sqrt l\,r^{-1/2}$，用普通二点界和[实色磁矩](../../continuity/real-wick.md)或同号逐根比较。$r^{-3}\sum z_x^2$ 的 $2l$ 阶范数至多 $C l^B b_r$，用[二荷高矩 (2)](../reconnect/power.md#结论)及固定倍率的二荷比较。逐因子 Hölder 即证 (5)，包括 $v_a=0$。所有随 $l$ 增长的常数均可并入 $(Cl)^{Bl}$。

现在对 (4) 的常数项作全部平均，对任一含 $\lambda_{y(u)}$ 的项先固定这个位置，使用 (5) 再按它平均。$|I|\asymp r^3$，故
$$
                    \mathbb E_I r\lambda_{y(u)}\lesssim\Lambda .
$$
又 $b_r\asymp c_r/r$ 给
$$
        r^{-h} b_r^q r^{-p/2}
            \le C_k b_r^{2l} c_r^{-2k}
$$
因为 $h+q+p/2=2l$ 且 $0\le 2l-q\le2k$。连同抽法数及 (1) 之前各阶乘，代回 (3) 就得 (1)。推导可先将每个固定 $r,s,l$ 用到的正表换成热力学极限再作放大，故无须随 $l$ 一致取极限。

最后，若 $\mathbb E_*T_i^1\gtrsim c_r\lambda_i$ 在 $I$ 上成立，则 $\Lambda$ 至多是 (1) 左边所用随机量的一次矩乘常数。因此当 $\Lambda\ge1$，
$$
       \Lambda^{2l-1}\le
        (Cl)^{Bl}\,c_r^{-2k} A_{k-1}(W)^{1-k}.
$$
取 $l=\lceil1+\log(1/c_r)+\log(1/A_{k-1}(W))\rceil$ 得 (2)。若 $\Lambda<1$ 则直接成立。

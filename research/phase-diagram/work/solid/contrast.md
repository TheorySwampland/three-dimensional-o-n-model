# 同时控制原二点、弱区响应和整盒温度响应时的负曲率

研究推导，待复核。三维最近邻零场 XY。若有 $\beta_\chi<\beta_c$，在开温带内几乎每个 $\beta$ 取[重抽根闭迹](renewal.md#取尺度和根数)的记号。下文给另一种[匹配判据](../fidelity/matching.md)。改动图有不同的约束，弱区接触键可以有三个格方向，最小强度有多项式下界。新要求是**在出现无界亏量的同一图**，整盒的真实变温对数导数低于任一预定的小幂，弱区本身的对数导数总和按严格幂次趋零。

## 一条有全图分量的降键方向

固定 $1<p<3/2$ 使 $G_{\beta_c}(v)\le C(1+|v|_\infty)^{-p}$。取 $3-p<d<3$，取 $0<\eta<\min((p+d-3)/4,(p-1)/6)$。以下可令 $\eta$ 任意小。对正下密度的二进指标，记 $R$ 为对应半径，$\Lambda=Q_{AR}$，$A$ 为固定大整数。可在两窗 $I,I'$ 中分别选 $x,y$ 及盒内点集 $S$。令 $D$ 为接触 $S$ 的全部键，置
$$
    a=R^{-p+2\eta},\qquad
    w_e=\begin{cases}1&e\in D,\\ a&e\notin D,\end{cases}
        \qquad J_e(t)=\beta-tw_e .
$$
记 $F=G_J(x,y)$，$F_0=G_\Lambda(x,y)$ 是全图同取 $\beta$ 时的二点。设
$$
 h_e=\partial_{J_e}F,\qquad
 M_{ef}=-\partial_{J_e}\partial_{J_f}F,\qquad
 W=\sum_e w_e h_e.
$$
存在 $0<t<\beta-R^{p-3/2-3\eta}$ 使
$$
 \boxed{\begin{aligned}
    & F\ge (1-\beta R^{-p+5\eta})F_0,\qquad
                                        F_0\asymp g_\beta(R),\\
    & F_0 R^{-p+4\eta}\le W\le F_0 R^{-p+5\eta},\qquad
                \sum_{e,f} w_e w_f M_{ef}\ge c_\eta\log R\, W,\\
    & \sum_{e\in D}h_e/F\le 2 R^{-p+5\eta},\qquad
                \sum_e h_e/F\le 2R^{3\eta}.
 \end{aligned}}                                                     \tag{1}
$$
第三行求和用盒的无向内边，后一项是每条键同时增加单位强度的方向导数。$D$ 与 $x,y$ 的距离至少 $H=\lfloor R^{p/3-\eta}\rfloor$。在任意边长 $1\le l\le 2AR$ 的立方块 $T$ 内，
$$
           |S\cap T|\le C\big(a l^3+l^{3-p}\log R\big),\qquad
                                |D|\le C R^{3-p+2\eta}.             \tag{2}
$$
特别，$D$ 占盒内全部键的比例是 $o(1/R)$，且 $D$ 外只有至多 $\beta a$ 的共同降键。

### 在起始图选点

取[重抽过程 (6)、(7)](renewal.md#将接触键恢复一部分)的 $S=S_n$，独立均匀选 $x\in I,y\in I'$。固定充分大的 $C_1$，由 (5)、(7) 及 Markov，有概率至少 $3/4$ 使 $G^{(s_0)}(x,y)\le F_0/2$，其中 $s_0=R^{p-3/2-3\eta}$。由 (6) 每点删去概率至多 $Ca$，故两端的 $H+2$ 邻域有删点的概率至多 $C a H^3=o(1)$。式 (2) 由同文 (3) 以概率趋于一成立，整盒项用 $\log R\le R^{2\eta}$。

沿全盒同温度，
$$
      \mathbb E_{x,y}\sum_e h_e(0)/F_0\le C_\beta (\log R)^3         \tag{3}
$$
在开温带中几乎每处对全部充分大的二进 $R$ 成立。确实在任意闭子区间上积分，左边为各对的 $\log F_0$ 增量的平均，两点在该区间左端有 $F_0\ge c R^{-3/2}$，由[全格倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)和[普通链触面损失](../xy/inside.md#带根闭迹与内部二荷)得到。这里还没选取[重抽过程 (4)](renewal.md#取尺度和根数) 的好尺度，故说明该下界的一种做法。在左端对距离为 $R$ 阶的这两点，全格点积至少为 $g_\beta(4R)$，而截去盒外损失至多 $6g_\beta(\lfloor AR/2\rfloor)$。由[固定倍数下降](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，预先取 $A$ 充分大就有上述下界。$A$ 可在所有候选整数上同取满测集。这样积分为 $O(\log R)$，除以 $(\log R)^3$ 后沿二进求和即可。

起点的 $h_e(0)$ 不依赖 $S$。所以由 (3) 及 $\mathbb E w_e\le Ca$，在这些温度和尺度上，
$$
            \Pr\{W(0)> F_0 R^{-p+3\eta}\}=o(1).
$$
故可以固定一份满足全部要求的 $x,y,S$。在 $t=\beta-s_0$，即使盒中其余键保持 $\beta$，已有 $F\le F_0/2$，故一起降低后仍成立。

### 选取同一个中间点

$-dF/dt=W\ge0$。在 $W/F_0$ 首次达到 $R^{-p+5\eta}$ 以前，$F/F_0$ 至少为 $1-\beta R^{-p+5\eta}$，因此必能达到该门槛。在此前最后一次达到 $R^{-p+4\eta}$ 到首次到达上门槛之间，对 $\log W$ 用中值定理，注意到 $W'=\sum w_e w_f M_{ef}$，得到 (1) 第二行，$c_\eta=\eta/\beta$ 即可。因 $w_e\ge a$ 且 $h_e\ge0$，同一处有 (1) 第三行。若只给 $D$ 降键，最后的整盒导数控制不由此得到。

## 远处一条键的合计亏量

在上面同一张图和同一对端点上，记 $K$ 为一份 $x-y$ 有源流与独立真空流合计的无向 Taylor 重数，$j_e(K)$ 是给定该表后单位流在 $e$ 的有符号净数均值。用 $j_e(K)^2/K_e$ 乘表的概率后归一，记所得律 $\nu_e$，零重时乘子取零。$n_f$ 是单份真空在 $f$ 上的两向总重数。给定
$$
                  (3-d)/p<\alpha<1 .
$$
可以选一条键 $e$ 和一组彼此平行的其它键 $B$，使 $E=\{e\}\cup B$ 满足
$$
 \boxed{\begin{aligned}
    &\operatorname{dist}(E,\{x,y\})\ge H,\qquad
             R^{-10}\le h_e,\quad 0<h_f\le h_e\quad(f\in B),\\
    &\sum_{f\in E\cup D} h_f/F\le C R^{-p+5\eta},\\
    &\sup_{f\in E}\sum_{k\in E\setminus\{f\}}
                     (1+\operatorname{dist}(f,k))^{-d}=o(1),\\
    &b_f:=\frac{2\mathbb E_0 n_f-\mathbb E_{\nu_e} K_f}{J_f}>0
                            \quad(f\in B),\qquad
                     \sum_{f\in B} b_f\ge c (\log R)^{1-\alpha}.
 \end{aligned}}                                                     \tag{4}
$$
这里用端点间最大范数距离的最小值。可以要求 $B$ 中的键强相同。$e$ 自己的方向、强度允许不同。第三行特别允许把核换成两键之间四个全格 $G_{\beta_c}^{d/p}$ 之和。最后一行按 $J_f$ 归一，因最小强度尚会趋零，不把这一结论说成未归一亏量发散。

### 只保留负混合导数

由[非负系数展开与逐键改权](../fidelity/matching.md#只按一条键的角流平方改权)，有
$$
             M_{ef}\le2\min(h_e,h_f),\qquad
                          M_{ef}/h_e=b_f\quad(f\ne e,\ h_e>0).
$$
在 (1) 第二行去掉 $M_{ef}\le0$ 的项。再去掉对角，只损失至多 $2W$。距端点小于 $H$ 的键全有 $w_f=a$，去掉含这些键的项至多再损失 $C a H^3 W=o(W)$，这里用另一条键的 $h$ 作上界。把每一对交给 $h$ 较大的一条，等值按固定顺序。若接收者的 $h_e<R^{-10}$，去掉相应全部项只损失 $O(R^{-4})=o(W)$，因为 $F_0\gtrsim R^{-3/2}$。故按 $w_e h_e$ 平均后存在 $e$，其收到的另一端键集 $B_*$ 满足
$$
             \sum_{f\in B_*}w_f b_f\ge c\log R .
$$
按方向及是否在 $D$ 中分成六组，可只留一组，调整常数。同时 $0<b_f\le2$，且 $b_f\le 2h_f/h_e$，所以 $h_e\le C W/\log R$。

### 让行和在每个入选位置都小

置 $K(f,k)=(1+\operatorname{dist}(f,k))^{-d}$，$\sigma=(3-d)/p<1$。由 (2) 和体积界，
$$
             \sup_f\sum_k w_k K(f,k)\le C (\log R)^\sigma.
                                                                    \tag{5}
$$
确实 $a$ 的背景项代价至多 $Ca R^{3-d}=o(1)$。半径 $l_0=(\log R)^{1/p}$ 内的代价至多 $C l_0^{3-d}$，余下的第二项按二进半径相加为 $O(l_0^{3-p-d}\log R)$，因 $d>3-p$。

记 $u=(\log R)^{-\alpha}$，$v=(\log R)^{-(\alpha-\sigma)/2}$。从 $B_*$ 中移走 $K(e,f)>v$ 的项，损失至多 $2 C (\log R)^\sigma/v=o(\log R)$。余下的每条 $f$ 用概率 $u w_f$ 独立抽取。条件于指定一条 $f$ 入选，$f$ 至其它随机入选键的行和及 $e$ 至 $f$ 以外入选键的行和各有均值 $O(v^2)$。同时其它入选键的 $h$ 总和期望至多 $u W$。

若 $e$ 的行和超过 $2v$ 或入选键的 $h$ 总和超过 $2W$，本次全部放弃。否则去掉至其它随机入选键的行和超过 $v$ 的各条 $f$。给定 $f$ 已入选，它被去掉的条件概率至多 $O(v+u)$，由 Markov、$K(e,f)\le v$ 及 $h_f\le h_e\le W$ 得到。保留下来的亏量和非负，期望至少为 $cu\log R$，故可取一份达到这个下界。并上 $e$ 后每行至多 $2v$，得到 (4)。

[整张半径记录](cable.md)给出第二行的一个推论。这里仍未排除 (4)，特别是尚需在上述实心盒和同一组低响应条件下控制改权后远键的亏量。

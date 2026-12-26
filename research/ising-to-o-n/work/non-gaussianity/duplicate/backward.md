# 从末图二荷读最后返程以前的真实时间

**研究推导，待复核。** [三阶压缩](../frame/ordered.md#同一批矩阵)中让起点与一枚标记重合。这样同一条桥在末次离开起点以前的平均占时可以在末图直接读出。对有界星强度，另一个格点的真首达是否早于这次末离，概率也与该处读数双侧可比。不用临界假设，不要求两点分离到某个尺度。

## 从有序双访到一次返程

任意有限零场铁磁球面图，固定有限整数 $N\ge3$，$\kappa=N/2$，任意正平方半径表 $q$。取从格点 $i$ 到非负窗 $f$ 的普通桥 $\mu^q_{if}$，采用[实际时间](../traceaxis/active.md#普通链的绝对时间)，实腿为 $\sqrt2$ 倍实际坐标。对 $j\ne i$，令 $r_i$ 是桥最后一次在 $i$ 停留完毕的时间，允许等于真实寿命。记 $T_j^-=\int_0^{r_i}\mathbf1_{\{I_s=j\}}ds$，$p=q-T$ 为末图，$z=s^1+\mathrm i s^2$ 含实际半径，$K_p(i,j)=\langle z_i^2\bar z_j^2\rangle_p$。则
$$
 \boxed{\qquad
    \int T_j^-\,d\mu^q_{if}
           =\frac{\kappa+2}{2q_i}\int K_p(i,j)\,d\mu^q_{if}.
         \qquad}                                                   \tag{1}
$$
右侧在给定真实前缀后可直接用于以 $i$ 为当前点的余路。它没有保留末图条件分布，只是平均等式。

先用[有序双访 (1)](../frame/ordered.md#同一批矩阵)，起端为 $\delta_i$，读 $j$ 后 $i$ 的次序。$X_i U$ 是标量阵，因为 $U$ 是 $M_i$ 的倍数，$X_i$ 是其伴随矩阵的倍数。用三阶的实迹，迹乘积正是所减乘积迹的三倍。因此
$$
                  2\int T_{j\to i}\,d\mu^q_{if}
                               =\int K_p(i,j)\,d\mu^q_{if}.        \tag{2}
$$
一般半径可先归到单位球面，二次标记和时间都各多一份相应的 $q$，等式不变。

现在按 $j$ 的全部时间切开，得到指定的 $i\to j$ 和 $j\to f$ 两臂在同一表上的测度。$T_{j\to i}$ 的积分是这两臂测度上第二臂在 $i$ 的时间积分。第一臂必访 $i$。第二臂也访 $i$ 的质量正是原桥上 $T_j^-$ 的积分。按[钉点的时间分配 (4)](../reconnect/pin.md#真实时间在钉点的分配)，两臂都访 $i$ 的条件下，其在该点的时间及未用时间除以 $q_i$ 后为 $\operatorname{Dirichlet}(1,1,\kappa)$，故第二臂的平均时间为 $q_i/(\kappa+2)$。代入 (2) 即得 (1)。这一步不能把第二次取时替换为第一臂和第二臂的总时间。

## 真首达

记 $\tau_j$ 为真首达 $j$ 的时间。假定 $\sum_{k\sim j}J_{jk}\sqrt{q_jq_k}\le D$，其中耦合按单位球面指数 $\sum J_{jk}\sqrt{q_jq_k}\,s_j\cdot s_k$ 计。则
$$
 \boxed{\quad
  \frac{\kappa+2}{2q_iq_j}\int K_p(i,j)d\mu^q_{if}
   \ \le\ \mu^q_{if}(\tau_j<r_i)\
   \le\ \frac{(\kappa+1)(\kappa+2)e^{2D}}{q_iq_j}
                                \int K_p(i,j)d\mu^q_{if} .
        \quad}                                                     \tag{3}
$$

左边直接用 $T_j^-\le q_j \mathbf1_{\{\tau_j<r_i\}}$。右边在事件上保留所有访问 $j$ 之间的游程，但不保留这些游程的排列。设全路在 $j$ 共有 $n\ge1$ 次停留。给出步列及其它位置的停留后，各份 $j$ 时间在固定和时可交换。其总和 $t$ 的密度正比于
$$
             t^{n-1}(q_j-t)^{\kappa-1} Z(q-T)
                   \mathbf1_{\{0<t<q_j\}} .
$$
这是[普通桥的绝对时间密度](../traceaxis/active.md#普通链的绝对时间)对时间单纯形的积分。配分随 $t$ 的最大最小比至多 $e^{2D}$，只须改变 $j$ 的星。因此条件均值至少为 $e^{-2D}q_j n/(n+\kappa)$。

从首次到末次在 $j$ 停留之间的 $n-1$ 次完整游程，连同各自其它位置的停留一并交换，权重不变。可给各游程独立连续编号以区分重复者。若末次离开 $j$ 后还到 $i$，全部 $j$ 时间都计入 $T_j^-$。否则在 $\tau_j<r_i$ 上必有至少一次完整游程到过 $i$。在这些游程中依编号选一枚，它在排列中均匀处于 $1,\ldots,n-1$。该游程之前包含的 $j$ 停留次数均值为 $n/2$，全部计入 $T_j^-$，故在该事件下所获时间均值至少为 $e^{-2D}q_j/[2(1+\kappa)]$。这证明 (3)，也处理了 $n=1$ 时只能用末段的情形。

## 弱终窗也只付一条根闭迹

用 $\mathbb E^q_{if}$ 记按桥质量归一的期望，分母取正。对于 $j\ne i$，有
$$
 \boxed{\qquad
   \mathbb E^q_{if} T_j^-
      =\frac{\kappa+2}{6q_i}\,
          \frac{\langle z_i^3\bar z_j^2\bar z_f\rangle_q}{V_q(i,f)}
      \ \le\ \frac{\kappa}{2q_i}K_q(i,j)
      =\mathbb E^q_{ii} T_j .
       \qquad}                                                     \tag{4}
$$
事实上回到 (2) 的标量阵，乘积迹是迹乘积的三分之一，故 $\int K_p(i,j)d\mu^q_{if}$ 恰是三荷矩的三分之一。用[钉点后的同号比较 (2)](../reconnect/pin.md#钉点后的同号源)，在 $i$ 固定方向，把 $j,j,f$ 三标签分成 $j,j$ 和 $f$ 两组，固定点的径向因子抵消，得到
$$
       \langle z_i^3\bar z_j^2\bar z_f\rangle_q
               \le \frac{3\kappa}{\kappa+2}
                                  K_q(i,j)V_q(i,f).
$$
最后一式用 $V_q(i,i)=q_i/\kappa$ 及 $i\to i$ 桥上的一访。$f=\delta_i$ 时 (4) 取等。

因此对任意格点集 $S$ 不含 $i$、在各 $j\in S$ 有共同星强度上界 $D$，
$$
  \Pr^q_{if}\{\tau_S<r_i\}
     \le \kappa(\kappa+1)e^{2D}
                \sum_{j\in S}\frac{K_q(i,j)}{q_i q_j}.             \tag{5}
$$
这不含 $1/V_q(i,f)$。例如给定原桥的全部真实前缀，可以对当前图任选一层隔开 $i$ 与目标集的割集，用 (5) 控制越层以后再返 $i$ 的概率。没有假定当前二荷由初图逐点上控。

## 过一片再回来

令 $A$ 为不含 $i$ 的格点集，$t\ge0$ 支在 $A$，$L_t^-=\sum_j t_j T_j^-$。沿用[末图二荷的两端比较](capacity.md#一个真实首达试验)中 $C_t$ 的定义。$L_t^-\le L_t$，因此
$$
    \mu^q_{if}(\tau_A<r_i)
       \ \ge\
    \frac{(\kappa+2)^2
          \big(\int\sum_j t_j K_p(i,j)\,d\mu^q_{if}\big)^2}
         {4q_i^2\{C_t(i,f)+\sqrt{C_t(i,i)C_t(f,f)}\}} .
$$
这是在这一次返程事件上用 Cauchy 及 (1) 得到的，分母为零时下界取零。尤其对任意依旧报告所选的对侧小片，所有读数都在给定该报告的一张余图上使用。若要得到临界可见跳跃中这类折返的正底，还要下控所选片上的末图二荷，或给出同一分量下与首达直接相关的下界。

## 一次入步以后向外折返的必要振幅

在[未动侧磁行](../largefield/exterior.md#结论)的三维最近邻零场球面、偶周期磁化率端点及该温度的周期热力学极限，固定有限 $N\ge3$，假设 W，沿 $3/2<\rho<2$ 宽二荷纪录。取主桥 $w\to F$ 的非负光滑紧支磁窗，按自身质量归一。在任一真实停法给出报告 $\omega$，只保留此前所有位置在坐标面的闭负侧且未读完的部分。当前点仍记 $i$，当前图 $q$，$h=V_q(i,F)$。正开侧取一座固定紧盒 $A$，与面有正距。要求余路在末次离开 $i$ 以前访问 $RA$ 内至少 $cR$ 个不同点，$c>0$ 固定，记为事件 $E$。例如这包含从盒外进入一座固定缩小内盒再回到 $i$ 的事件。则
$$
 \boxed{\qquad
    \lim_{\epsilon\downarrow0}\limsup_R
       \Pr\left(E,\quad
                \frac{R\sqrt{g_R}\,h}{\sqrt{q_i}}\le\epsilon\right)
                                    =0 .
       \qquad}                                                      \tag{6}
$$
特别在首次入某层的入步处，若 $i$ 未到过即 $q_i=1$。在 $Rg_R\to0$ 时，发生这种折返要求 $h/\sqrt{g_R}$ 在该事件上趋于无穷。

先要求 $F$ 支配原面向外略移后的镜像起窗 $\theta w$。写
$$
             k_j=\frac{V_q(i,j)}{h\sqrt{g_R}},\qquad j/R\in A .
$$
有 $\sup_{j/R\in A}\mathbb E k_j^2\lesssim1$。具体对任一有界报告函数 $J$，在[单前缀反射](../largefield/exterior.md#从弱式到逐格)的第一份配对中保留 $J$。右侧是单枚磁腿，反射平方有界。左侧镜像平方将两边的已付前缀接成 $w\to\theta w$ 桥，每一边按既定停法恢复。两份测试的乘积取绝对值后用两平方的平均，放开另一边的停法限制即可。于是
$$
   |\mathbb E k_j J|
       \le C\left(\int J^2 d\mu_{w,\theta w}\right)^{1/2}
       \le C'(\mathbb E J^2)^{1/2}.
$$
可先取 $J=k_j\wedge M$ 再放开。因 $q_j=1$，由[一访的矩阵 (1)](../traceaxis/active.md#一访的矩阵)有 $K_q(i,j)\le 2V_q(i,j)^2$。用 (3)–(4) 按各点求和，
$$
                 \Pr(E\mid\omega)
                    \le \frac{C h^2 g_R}{R q_i}
                               \sum_{j/R\in A} k_j^2 .
$$
在 (6) 的限制上积分，得 $O(\epsilon^2)$。

一般 $F$ 先换成支配 $F,\theta w$ 的光滑大窗 $F_*$，写 $h_*=V_q(i,F_*)$。原试验下 $h/h_*$ 过小的报告总质量至多为常数乘其门槛，由真实终端换权可知。其余部分用 $F_*$ 的结论，先让 $\epsilon$ 趋零再放开门槛。这一步仅对改大窗前相同的停法和事件作支配。

另在原报告的 $d\ge\delta>0$ 部分，由[整段返程的长度](../nullcone/revisit.md#可见跳跃中的整段)，从停点至 $r_i$ 的时间除以 $m_R$ 趋零，紧区时间的高矩允许取均值。故由 (1)，
$$
            \frac{1}{m_R q_i}\sum_{j/R\in A}
                      \mathbb E^q_{iF} K_p(i,j)
                          \xrightarrow{\Pr}0.
$$
该尺度仍大于 (6) 中越层所需的 $R$。目前未排除 (6) 允许的强响应，也未据此控制不返回所选点的零时穿越。

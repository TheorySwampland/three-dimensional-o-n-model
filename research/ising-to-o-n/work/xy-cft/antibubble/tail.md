# 实际交点的四条分支有统一的总时间下尾

**研究推导，待复核。** 三维最近邻临界自由 XY 假设[非零全格距磁极限](../normalization.md)，齐次正场取 $c_*a_s\le m\le\epsilon_0 a_s$，$g_s=a_s^2,\ X_s=s^3 g_s$。用[交点取样](affinity.md) $\mathbb P_x$，$T_i$ 是四条分支在 $i\ne x$ 的总时间，均只读到首次抵达场端。取 $x=0$。先作大环面极限。

## 结论

对每个 $\epsilon>0$ 有固定 $\alpha,t>0$，使 $r\to\infty$、$r\le s$ 时
$$
 \boxed{\quad
      \limsup_{r\to\infty}\limsup_{\rm vol}\mathbb P_x
        \left\{\sum_{\alpha r\le |i-x|_\infty\le r} T_i
                                     \le t X_r\right\}\le\epsilon .
      \quad}                                                       \tag{1}
$$
外层上极限允许任意上述场列及半径列。特别得到[交替相遇中的条件 (L)](../conductance/alternate.md)。未指定四条中哪一条长。证明把中性方向的重叠保留下来：如果相隔很远的两壳相关消失，可以直接用[一侧稳定的删圈比较](clock.md)。如果相关不消失，在交点的同一张图上额外放两枚重叠，把删圈的一个初始背景在两壳之间降为一荷的量级。

## 取内部半径

若 (1) 失效，有 $\epsilon_*>0$、$r\to\infty$ 和 $\alpha_r,t_r\to0$，坏事件 $F$ 是 (1) 中用 $\alpha_r,t_r$ 的事件，沿列有 $\limsup_{\rm vol}\mathbb P_x(F)\ge\epsilon_*$。以下内层下极限只在使其概率至少 $\epsilon_*/2$ 的体积上取。用
$$
       u=\lfloor r/L_r\rfloor,\qquad
          L_r=\min(\alpha_r^{-1/2},\sqrt r,t_r^{-1/6}).
$$
于是 $u\to\infty,\ u/s\to0$。把共同自由场端 $\star$ 补配，取物理荷 $P,P$，$P=2x-2\star$，记补配后四条开迹在 $i$ 的总时间为 $\widetilde T_i$。此试验中四条首次入场分支可按原律读。对每组固定 $C>1,\ \eta>0$，有
$$
   \limsup_{r\to\infty}\limsup_{\rm vol}
       \Pr\left(F,\quad
       \sum_{u/C\le |i|_\infty\le Cu}\widetilde T_i>\eta X_u\right)=0 .
                                                                    \tag{2}
$$
确实这段环带最终都在原环带内，$t_r X_r/X_u\le C' t_r L_r^3\to0$。由[补配的续段上界](affinity.md#从有场开迹到自由幽灵点)，额外时间的期望除以 $X_u$ 后至多 $C_C m^2/g_u\to0$。

取[内半径重叠](interior.md#实重叠的有限维矩)的 $Y_l=Y_l(f)$，$f$ 是固定非负光滑测试，支于正第一坐标半空间与 $1<|z|_\infty<2$ 的交，在其中一枚固定小盒上至少为一。固定 $t$ 的 $Y_{[e^{-t}u]}$ 联合矩趋于[无穷远二荷的实重叠](../endpoint/order.md) $X_t(f)$ 的联合矩。这里的 $X_t(f)$ 有测试函数参数，与格点盒和单位 $X_l$ 区分。记 $c(t)=E X_t(f)X_0(f)$，下分两类。

## 两壳相关消失

先设 $c(t)\to0$。用 $K_{ij}=C(P+i-j)/C(P)$。若 $r_i=|i|_\infty\ll r_j=|j|_\infty\le c_0s$，
$$
           K_{ij}\lesssim b_{r_j}/d_{r_i},\qquad
           K_{ji}\asymp b_{r_i}/d_{r_j}.                            \tag{3}
$$
上界见[有向核 (3)](annulus.md#两层背景的有向核)。后一项的下界可直接由[同层裂腿](split.md)得到。省去补在 $\star$ 的腿，两份表 $2x+j-i,x$ 的差向是 $x+j-i-\star$，由[四外腿的三角](../../switch/identity.md#四个外腿)，
$$
     |m C(2x+j-i)-C(2x-i)C(x+j)|
                                \le U C(x+j-i)\lesssim U m g_{r_i}.
$$
主项与 $m b_{r_i} U/d_{r_j}$ 同阶，取足够大倍率便可吸收误差。

令 $I_l$ 是上面小盒乘 $l$ 后的格点，取小盒稍缩，以保证抽样权在 $I_l$ 每点至少 $c l^{-3}$。取 $J_l=I_{Ll}$，$L$ 充分大固定整数。用[一侧时钟比较](clock.md)，初始背景取 $A=P,\ B=-P$，两核为 $K,K^\mathsf T$，每层的 $g$ 取 $g_{Ll}$。由[相隔两壳的有向核](annulus.md#在根圈的另一处读到不对称)及同壳行和，时钟条件 (1) 有固定小 $\beta>0$，$M$ 可依赖 $L$。时钟条件 (2) 的左边为 $K_{ij}^2$ 的平均，至多 $C g_{Ll}^2(d_{Ll}/d_l)^2$。按所需门槛 $\epsilon_*/8$ 先取大 $L$ 即可。

从大至小选有限多层 $l=[e^{-t}u]$，从 $t=0$ 起。每层的时钟速率取 $\mathbf1_{I_l}/(|I_l|g_l)$，跑固定小时间 $\lambda$。当前层已用部分对[条件 (3)](clock.md#两个位置集)的费用至多 $C_L\lambda g_l$，由同壳行和及两盒间隔。设已运行过一层 $k=[e^{-t'}u]$，$k\gg Ll$。该层费用除以 $\lambda g_l$ 后至多
$$
 \begin{aligned}
 &\operatorname{av}_{i\in I_l,j\in J_l,a\in I_k}
             \frac{K_{ia}K_{aj}+K_{ja}K_{ai}}{g_k g_l}\\
 &\qquad\lesssim_L
      \operatorname{av}_{i,a}\frac{K_{ia}K_{ai}}{g_k g_l}
        +\operatorname{av}_{j,a}\frac{K_{ja}K_{aj}}{g_k g_{Ll}}\\
 &\qquad\lesssim_L E(Y_lY_k)+E(Y_{Ll}Y_k).
 \end{aligned}                                                       \tag{4}
$$
第二行用 (3) 的反方向上下界，$r_j/r_i$ 属固定倍率。末行用[两枚重叠 (5)](shift.md#回到未移荷的重数表)，两盒不相交，所有其余位置贡献非负。式中取体积极限；固定各倍率后再送 $r\to\infty$，末行的两项趋于 $c(t-t')$ 及 $c(t-t'-\log L)$，取整差可直接由有界密度平均吸收。

因此可先选 $\lambda$ 小，按[时钟比较 (4)](clock.md#两个位置集)的下降常数确定所需层数 $n$，再把所有相邻 $t$ 的差取到充分大，使得前面全部层对任一后续层的费用之和任意小。这确保所引时钟条件 (3) 一直成立。有限图中的条件均只涉及固定点表的磁矩，取稍松的常数即可。于是按[逐层删圈](shift.md#逐层删圈)的同一积分，$n$ 足够大可使末 Laplace 读数至多 $\epsilon_*/8$。但此时层数和比例已固定，速率累积逐点至多 $C'/X_u$，全支撑在 (2) 的某一固定环带中，按 (2) 及 $F$ 的概率下界，末读数的下极限至少为 $\epsilon_*/2$，矛盾。

## 两壳相关不消失

由[重叠的二择一](../endpoint/order.md#结论)，有平方为一的不变奇随机量 $\sigma$ 和常数 $b=E[X_0(f)\sigma]>0$，满足 $c(t)\to b^2$。取
$$
         Z_N=N^{-1}\sum_{j=1}^N X_j(f),\qquad
         Z_{N,u}=N^{-1}\sum_{j=1}^N Y_{[e^{-j}u]} .
$$
则 $Z_N\to b\sigma$ 在二次矩意义下成立，直接展开平方并用 $c(t)$ 的极限即可。各 $X_j(f)$ 有一致的六次矩，由插值亦有
$$
                \lim_{N\to\infty}E(Z_N^2-b^2)^2=0 .
$$
先固定 $N$，$Z_{N,u}$ 的二次及四次矩均收敛。因此不论 $F$ 与重叠如何相关，
$$
     \liminf_{N\to\infty}\liminf_{r\to\infty}\liminf_{\rm vol}
             E[\mathbf1_F Z_{N,u}^2]\ge b^2\epsilon_*/2.             \tag{5}
$$

另一方面，对任意 $\xi>0$ 有整数 $J$，对每两个固定的 $j>k\ge1$、$j-k\ge J$，成立
$$
       \limsup_{r\to\infty}\limsup_{\rm vol}
            E[\mathbf1_F Y_{[e^{-j}u]}Y_{[e^{-k}u]}]\le\xi .         \tag{6}
$$
写 $l=[e^{-j}u],\ t=[e^{-k}u]$。在 (6) 左边加上 (2) 中总时间至多 $\eta X_u$ 的限制，不改变上极限；取 $C$ 足够大使两窗都在所用环带内。此处 $\eta>0$ 可以依赖 $j,k$，因为四次矩有界，原来舍去的部分由 (2) 及 Cauchy 给零极限。

对加限制的事件 $F'$，在两窗取 $a,b'$，半径分别为 $r_a\asymp l,\ r_{b'}\asymp t$。这些事件只读重数、和方向配对和时间。由[额外差向偶极 (5)](shift.md#回到未移荷的重数表)，
$$
         E[\mathbf1_{F'} Q_a Q_{b'}]
              =\tfrac12 K_{ab'}K_{b'a}\,\Pr_{A,B}(F'),
       \qquad A=P+b'-a,\quad B=-P+b'-a .
$$
由 (3)，在体积极限中 $K_{ab'}K_{b'a}\le C g_l g_t$，$C$ 与 $j-k$ 无关。若这一乘积至多 $\kappa g_{r_a}g_{r_{b'}}$，则除回 $g_l g_t$ 的贡献至多 $C'\kappa$。其余位置用[移荷后四迹的时间下尾 (2)](shift.md#改变两份物理荷)。先取 $\kappa$ 足够小，再选 $J$ 大使这一项的所需精度和倍率都够，最后对固定 $j,k$ 取 $\eta$ 小使 $\eta X_u\le t_0 X_{r_{b'}}$，这可由固定倍率比较办到。于是 (6) 右端的 $\xi$ 可任意给定，计入了两窗权的固定总量。上述分组可按各个位置在无限格的磁矩进行，有限图上只须留固定倍余量。

当 $|j-k|<J$ 时直接用一致二次矩。将 (6) 按全部 $j,k\le N$ 平均，先取双重上极限，再送 $N\to\infty$，最多剩下 $\xi$。令 $\xi\downarrow0$，与 (5) 矛盾。这就证明 (1)。

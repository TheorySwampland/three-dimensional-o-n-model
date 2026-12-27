# 钉住目标点后的同号矩与首达前缀

**研究推导，待复核。** 任意有限无场铁磁球面图，整数 $N\ge3$。按[球面桥](../traceaxis/active.md#普通链的绝对时间)取 $\kappa=N/2$，半径 $r_i=\sqrt{q_i}>0$ 乘到边和点腿上，$z_i=r_i(s_i^1+\mathrm i s_i^2)$，$G_q(w,f)=\langle z_w\bar z_f\rangle_q$。以下窗均非负，$\mathbb P_{w,f}^q$ 是以 $G_q(w,f)>0$ 归一的普通桥，$q$ 允许是此前任一份前缀之后的表，$w$ 允许是当时的活动单点。

## 一个点处的第一刀

先选定一点 $i$。在 $s_i=e_1$ 的条件图上写
$$
 P_q(g_1,\ldots,g_n)=
       \left\langle\prod_{a=1}^n z_{g_a}\right\rangle_{q,s_i=e_1},
        \qquad P_q(\varnothing)=1 .
$$
这里隐去根 $i$，每个 $g_a$ 都可含 $i$。$A$ 表任一这样的有序表，$P_q(w,A)$ 表前置 $w$。条件图就是在其余点加上第一实轴的场 $J_{ji} r_i r_j$，对 $s_j^1$ 计。所有 $P$ 非负。由旋转不变性及球面积分，
$$
  \left\langle\bar z_i^n\prod_{a=1}^n z_{g_a}\right\rangle_q
           =r_i^n\frac{n!}{(\kappa)_n}\,P_q(g_1,\ldots,g_n).           \tag{1}
$$
确实给定 $s_i=e$，对其余变量求条件期望，左边乘积中 $n$ 枚同号腿的条件均值为 $(e^1+\mathrm i e^2)^n P_q$。这是因为对称张量只有 $e$ 与欧氏度量两种因子，度量和两枚同号腿缩并为零。再用 $|s_i^1+\mathrm i s_i^2|^2$ 的 $\mathrm{Beta}(1,\kappa-1)$ 律。$(\kappa)_n$ 为上升阶乘。

从 $w$ 读至第一次踏入 $i$，若起点就在 $i$ 则立即停。令 $\lambda_{w,i}^q$ 是这份前缀的裸测度，不含 $i$ 的停留，不含任何终端响应，$p=q-T^-$，于是 $p_i=q_i$。则
$$
    \boxed{\qquad
      P_q(w,A)=r_i\int P_p(A)\,d\lambda_{w,i}^q .
       \qquad}                                                       \tag{2}
$$

用钉住后的图证明。若所选起点是 $i$，$z_i=r_i$ 给出零步项。否则展开其余点的边及向 $i$ 的场，沿 $w$ 的同号腿读指定配对。它不能配到 $A$ 的任何同号腿，故只能配到一个场端。每一枚来自 $i$ 的场腿是 $J_{ji}r_i e_1$，与这条路的末色缩并给 $J_{ji}r_i$。其余场插入仍在指数内。保留该路于其余点的实际时间后，按[绝对时间积分](../traceaxis/active.md#普通链的绝对时间)，每个配对接合给一个 $1/2$，与出步的边强合为 $J/2$，包括最后一次入 $i$。故只多出 $r_i$。每份余表在 $i$ 的方向仍钉住，且其配分与无场全图相同，因为只钉一个方向。配分比连同时间幂就是裸前缀密度，余腿读 $P_p(A)$，得 (2)。也可先按每条路及每枚未选的场腿展开，在有限图逐项积分。所有留下的收缩非负。

## 已经命中时的任意阶

以 $\tau_i$ 表初到 $i$ 的入步，读入点以前的表 $p=q_{\tau_i}$。由 (1)、(2) 与前缀密度 $G_p(i,f)d\lambda_{w,i}^q$，
$$
 \begin{aligned}
  \mathbb P_{w,f}^q\{\tau_i<\infty\}
       &=\frac{P_q(w,f)}{\kappa G_q(w,f)}
         =\frac{\kappa+1}{q_i}\,\mathbb E_{w,f}^q T_i,\\
  \boxed{\displaystyle
   \mathbb E_{w,f}^q\left[\left.
         \frac{P_p(f,A)}{P_p(f)}\right|\tau_i<\infty\right]
        =\frac{P_q(w,f,A)}{P_q(w,f)}
        \le\frac{P_q(f,A)}{P_q(f)} .}
 \end{aligned}                                                       \tag{3}
$$
$T_i$ 为这条路自当前起图以后的全部占时，次行要求命中概率正。若 $P_p(f)=0$ 则 $P_p(f,A)=0$，在命中律下不出现。首行的第二式用[一访 (5)](../traceaxis/active.md#普通链的绝对时间)。还可只读任一前缀筛选，在第二行等式的分子使用 (2) 中带该筛选的积分。

证明不等号。钉点后以全部 $z$ 腿为新源，生成函数
$$
               L(t)=\left\langle e^{\sum_j t_j z_j}
                                   \right\rangle_{q,s_i=e_1}
$$
是实稳定多项式的局部一致极限。确实在[独立荷源的逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中把 $\bar z$ 源固定为各点的非负实半场，$z$ 源为半场加 $t$，均计入实际半径。两类总次数相同，允许把两份源分别乘 $-\mathrm i$ 和 $\mathrm i$，第一份在上半平面，第二份从右半平面闭包取值，故得所需稳定性，实系数来自展开。$i$ 上只多一因子 $e^{r_i t_i}$。对任意已插背景 $D$，作各非负方向导数后仍有同一性质。两枚新腿 $g,h$ 给
$$
                  P_q(D,g,h)P_q(D)\le P_q(D,g)P_q(D,h).
$$
例如两变量取零处的一阶多仿射截断，由实稳定性得到此式，见[同号 Rayleigh](../tensor/field.md#有限图的单边式)。取 $D$ 从 $f$ 开始逐枚添加 $A$，$g=w$，即得 (3)。比值中的零项亦可先加严格正小边与正窗，最后取极限。

另取 $f=\delta_i$ 作**真实终点**，(3) 的前缀律即为 $\lambda_{w,i}^q$ 归一。此时
$$
  \mathbb E_{w,i}^q P_p(A)=\frac{P_q(w,A)}{P_q(w)}\le P_q(A).
                                                                    \tag{4}
$$
特别对任意 $l\ge0$ 有 $\mathbb E_{w,i}^q G_p(i,l)\le G_q(i,l)$。这里是点端桥到该点的首次访问，后面仍可再访。(4) 不直接给该响应在换成远终点后的均值。

## 末图磁行和带权三次矩

记
$$
 \begin{gathered}
   B_i^q(f,l)=\tfrac12\langle\bar z_i^2 z_f z_l\rangle_q,\qquad
   C_i^q(l)= B_i^q(f,l)/G_q(i,f),\\
   \delta_i^p(f)=G_p(f,f)-\frac{\langle z_i z_f\bar z_f^2\rangle_p}
                                                    {2G_p(i,f)} .
 \end{gathered}
$$
终点 $f$ 固定。取 $A=(l)$ 时，(3) 正给 $C_i^p(l)$ 在命中条件下的均值至多 $C_i^q(l)$，因为 (1) 给 $C_i^p(l)=r_i P_p(f,l)/((\kappa+1)P_p(f))$。令 $q_*$ 表完整读完桥的末图。给定入点报告，有
$$
   \mathbb E_{w,f}^q[G_{q_*}(i,l)\mid\mathcal H_{\tau_i}]
                                  =C_i^p(l).
$$
确实在末图再读一条 $i\to l$，两枚 $i$ 腿相同，两种接法等权。故 (3) 同时给出末图磁行在原桥命中该点时的均值。

给定起图上的候选集 $S$。对各 $i\in S$ 取到达时可知的 $0\le a_i\le1$，未命中则置零。可只保留一张或多张格面上的真首达点。则
$$
 \boxed{\begin{aligned}
   \mathbb E_{w,f}^q\sum_{i\in S} a_i
                      \frac{C_i^{q_{\tau_i}}(l)}{C_i^q(l)}
       &\le(\kappa+1)\mathbb E_{w,f}^q
                             \sum_{i\in S}\frac{T_i}{q_i},\\
   \mathbb E_{w,f}^q\sum_{i\in S} a_i
       \frac{G_{q_{\tau_i}}(i,f)^3}
            {\delta_i^{q_{\tau_i}}(f)\, C_i^q(f)}
       &\le \frac{256}{27}(\kappa+1)\mathbb E_{w,f}^q
                             \sum_{i\in S}T_i.
 \end{aligned}}                                                       \tag{5}
$$
$l$ 可按预定 $i$ 另选。分母为零的项按零计。首行用 (3) 逐点相加。第二行由[局部场的四次下界 (2)](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)
$$
       G_p(i,f)^3 \le (256/27)\,q_i\,\delta_i^p(f)\, C_i^p(f),
               \qquad 0<\delta_i^p(f)\le\sqrt{d_p(f)}
$$
立得，这里 $d_p(f)=G_p(f,f)^2-\langle|z_f|^4\rangle_p/2$。因使用 (3) 的精确命中率，(5) 无须对度数或边强作上界。

例如先读到较早一层，$q$ 为其余图，$w$ 为当时活动点，$S$ 取下一层的候选点。若 $q_i=1$ 且 $C_i^q(f)\le c$ 在 $S$ 上成立，则下一层入点 $y$ 满足
$$
  \mathbb E\!\left[
     \mathbf1_{\{y\in S\}}\frac{G_p(y,f)^3}{\delta_y^p(f)}
           \ \middle|\ \text{较早一层报告}\right]
       \le (256/27)(\kappa+1)c\
               \mathbb E\!\left[\sum_{i\in S} T_i
                      \ \middle|\ \text{较早一层报告}\right] .
$$
选取 $S$ 时只须用较早的资料。若改以候选集中**已经胜出**为条件，则 (3) 不再允许直接以 $C_i^q(f)$ 为界。此处仍保留了候选集的总占时。

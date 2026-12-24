# 钉住一个自旋给出的最优共同访问界

**研究推导，待复核。** 任意有限零场铁磁图，整数 $N\ge2$。下文取单位球面先验，每条边的作用为 $J_{xy}s_x\cdot s_y$，$J_{xy}\ge0$，记 $\kappa=N/2$。非单位的确定性半径可吸收到耦合与每根外腿中，原来在点 $i$ 的绝对时间须先除以其平方半径。没有临界或 Wick 假设。

给定 $r$ 对带编号的非负实窗 $(u_a,v_a)$，用[普通球面桥](../traceaxis/active.md#普通链的绝对时间)的实际时间 $T^a_i$，**每条桥按单实色计质量**。$\Pi_r$ 为同图指定配对的测度，只除以一次真空配分，$\mu_a$ 为第 $a$ 对单独开的桥测度，质量为 $\langle X_{u_a}X_{v_a}\rangle$。$X,Y$ 是两个正交实色，不带 $\sqrt2$，$z=X+\mathrm iY$。$I^a_i$ 是实际访问 $i$ 的指示，含端点，等于 $\mathbf1_{\{T^a_i>0\}}$。记 $(c)_k=c(c+1)\dots(c+k-1)$。则

$$
 \boxed{\begin{aligned}
   \int \prod_{a=1}^r I^a_i\,d\Pi_r
     &\le \frac{\kappa^r}{(\kappa)_r}
                \prod_{a=1}^r\int I_i\,d\mu_a ,\\
   \int \prod_{a=1}^r T^a_i\,d\Pi_r
     &\le \frac{[\kappa(\kappa+1)]^r}{(\kappa)_{2r}}
                \prod_{a=1}^r\int T_i\,d\mu_a .
 \end{aligned}}                                                     \tag{1}
$$

两项常数都在所有外腿取 $\delta_i$ 时取等。尤其两条桥的**共同访问**和**同点时间乘积**相对于各自独立样本的最优上界分别为

$$
       \frac{N}{N+2},\qquad
       \frac{N(N+2)}{(N+4)(N+6)} .
$$

后一项把[同窗的严格损失](../symmetric/loss.md)改为该文单点例子的常数。这里还允许四根外腿各用不同窗。不能在两边分别除掉有源质量后保留同一常数，单点例子的访问指标恒为一。

## 钉点后的同号源

取点 $i$ 的单位方向为第一色 $e_X$。给定这方向时，其余点正是删去 $i$ 后的铁磁图，另加纵场 $\sum_{j\ne i}J_{ij}X_j$。对非负实窗列表 $\mathbf w=(w_1,\ldots,w_k)$ 记

$$
       A_i(\mathbf w)=
          \left\langle\prod_{a=1}^k z_{w_a}\ \middle|\ s_i=e_X\right\rangle,
          \qquad A_i(\varnothing)=1.
$$

方向条件取上述明确的有限图律。有

$$
 \boxed{\begin{aligned}
     A_i(\mathbf w)&=\frac{(\kappa)_k}{k!}
             \left\langle\bar z_i^k\prod_{a=1}^k z_{w_a}\right\rangle ,\\
     0\le A_i(\mathbf b,\mathbf c,\mathbf d) A_i(\mathbf b)
        &\le A_i(\mathbf b,\mathbf c)A_i(\mathbf b,\mathbf d)
 \end{aligned}}                                                     \tag{2}
$$

其中后三组窗可重合、可为空。首式也可把 $z$ 与 $\bar z$ 对换。

为证首式，先给定 $s_i=n$。把各条 $z$ 腿的颜色向量替换为同一实向量 $w$，所得齐次 $k$ 次多项式对固定 $n$ 的正交群不变。故为 $(w\cdot n)^{k-2j}(w\cdot w)^j$ 的线性组合，系数与 $n$ 无关。将 $w$ 换为 $e_X+\mathrm i e_Y$ 时只留 $j=0$，系数即为 $A_i$。乘 $\bar z_i^k$ 恢复对 $n$ 的均匀积分，使用 $\mathbb E|z_i|^{2k}=k!/(\kappa)_k$ 即得。

次式用[两个荷源的稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)。固定 $s_i=e_X$ 时的指数生成式为

$$
 \left\langle e^{\sum_a t_a z_{w_a}}\mid s_i=e_X\right\rangle
   =e^{\sum_a t_a w_a(i)}
       \frac{Z(h/2+\sum_a t_a w_a,h/2)}{Z(h/2,h/2)},
        \qquad h_j=J_{ij}\quad(j\ne i)
$$

其中右侧 $Z$ 属于删点图，窗限制在其余点。固定反号源后，同号源的多项式逼近是实稳定且系数非负的，可在同号源上半平面内把两组源分别乘 $-\mathrm i,\mathrm i$，由两类总次数相等和边界特化即得。加非负背景和作非负线性代入保持此性质，指数的线性因子可用二项式幂逼近。因此该生成式及其任意混合偏导都是这种多项式的局部一致极限。对已有偏导 $P$ 在非负点用 $P P_{jk}\le P_jP_k$，见[同号标签的逐点比较](../../large-charge/heisenbergmark.md#逐点的上界)。从 $\mathbf b$ 开始，添加 $\mathbf d$ 只会降低随后依次添加 $\mathbf c$ 每一枚标签的比值。相乘即得次式。可先加小正耦合使图连通并令每枚窗非零，此时 (2) 首式的正性由配对展开沿路径接回 $i$ 得到，再用连续性。

## 不读根点的配对

在球面[拆点积分](../../large-charge/universalwire.md#拆点的积分规则)中保留所有编号，除 $i$ 外各点先配好。把回到 $i$ 的线在给定 $s_i=n$ 时求色，各给 $n\cdot n=1$。如果有两枚外腿已在 $i$ 外互连，则两者要么违反原指定配对，要么构成一条不访问 $i$ 的桥。在 $A_i$ 一侧，这种直接相连的两条同号腿内积为零。因此两边都只保留 $2r$ 枚外腿全都接到 $i$ 的图。在 $A_i$ 的计算中，每条腿给 $z(e_X)=1$。外腿恰在 $i$ 时视作零长段。

给定这批线，再在 $i$ 作原来的配对。先没有回线，指定配对恰有一种接法，质量系数为 $1/[2^r(\kappa)_r]$。若已有 $m$ 对接合，再添一根回线，两个新端头可互接成圈，给 $N$，或插在原有某对中，有 $2m$ 种接法。无论哪种均不改变外腿配对与访问，且删回线时唯一复原。总倍率 $N+2m$ 恰被新的球面积分分母抵消。得到精确式

$$
           \int\prod_a I_i^a\,d\Pi_r
             =\frac{A_i(u_1,v_1,\ldots,u_r,v_r)}
                        {2^r(\kappa)_r} .                          \tag{3}
$$

单桥时即 $\int I_i\,d\mu_a=A_i(u_a,v_a)/(2\kappa)$。对 (3) 逐对应用 (2) 即得访问界。还可在已有的 $l$ 对全访条件下再加 $r$ 对，保留之前所有外窗。新旧全访质量之比至多为 $\kappa^r/(\kappa+l)_r$ 乘新增各单桥的访问质量之积，只要求旧全访质量非零。

## 真实时间在钉点的分配

在 (3) 的全访条件下，对任意上述窗，给定 $i$ 外的配对线系但不读 $i$ 点配对和时间，各桥在 $i$ 处的总时间满足

$$
          (T_i^1,\ldots,T_i^r,1-\textstyle\sum_a T_i^a)
                 \sim \operatorname{Dirichlet}(1,\ldots,1,\kappa).
                                                                       \tag{4}
$$

这里仅给出**未着色**的线系与指定配对。还没有分辨回线会进入哪条桥。更一般地，若只有指定的 $l$ 条桥访问 $i$，则这 $l$ 个时间与余量适用同一结论，把 $r$ 换为 $l$。这补充了[同点总时间分布](../traceaxis/slope.md#同一点的时间分布)。

确实，局部配对全部给定以后，用 $g_a$ 表在第 $a$ 条到访桥上的接合数，$g_0$ 表在所有闭圈上的接合数。按[时间密度的单纯形分配](../traceaxis/active.md#普通链的绝对时间)，总时间表服从参数 $(g_1,\ldots,g_l,\kappa+g_0)$ 的 Dirichlet 分布。未添回线时参数为 $(1,\ldots,1,\kappa)$。每次添回线，在每个开放编号上有 $2g_a$ 种插法，闭圈有 $2g_0+N$ 的权。故以正比于各参数的概率选择一项并加一。此更新平均后保持原 Dirichlet 律，因为把某参数 $\alpha_a$ 加一后的密度相对原密度为 $t_a\sum_b\alpha_b/\alpha_a$。按固定编号顺序归纳即得 (4)。如果给出了整条步列，往往已读到回线分配，便不能使用 (4)。

于是任意 $p_a>0$，记 $p=\sum_a p_a$，有

$$
 \int\prod_a(T_i^a)^{p_a}\,d\Pi_r
      =\frac{\prod_a\Gamma(1+p_a)}{(\kappa+r)_p}
                    \int\prod_a I_i^a\,d\Pi_r ,
      \qquad (c)_p=\frac{\Gamma(c+p)}{\Gamma(c)} .
$$

这给出 (1) 的时间界及带任意正幂的最优常数。共同预算的时间与独立时间的差有两项来源，即访问损失和访问后在同一个单位单纯形内分配时间。

## 单窗极限里的零点

采用[一点同号荷源](../symmetric/root.md)的共同极限，所有 $k$ 阶 $H_k$ 除以 $H_1^k$ 后趋于 $c_k$，特别 $c_1=1$。钉点生成式按一次导数归一后有极限

$$
       Q(t)=\sum_{k\ge0}\frac{(\kappa)_k}{\kappa^k(k!)^2}c_k t^k
            =e^{a t}\prod_{j\ge1}(1+\lambda_j t),
             \qquad a,\lambda_j\ge0,\qquad a+\sum_j\lambda_j=1 .
                                                                       \tag{5}
$$

这是 (2) 的生成式沿同窗方向的实根性。归一后的非负系数多项式根斜率和趋一，故整函数族在每个紧集上一致有界。按大小取各斜率极限，尾部斜率的平方和由最大尾斜率乘总和控制，其余一次质量给出指数项。特别原来未钉的函数 $P$ 没有指数项，因为它的 $k$ 次系数至多 $\kappa^k/[(\kappa)_k k!]$，增长阶至多 $1/2$。

设 $c_2>0$。若接触比为零，则 $c_4=0$，由 (5) 知 $Q$ 是次数至多三的多项式。于是

$$
       1-\frac{\kappa+1}{2\kappa}c_2
         =\sum_j\lambda_j^2\ge \frac13 .
$$

等价地，若磁链系数满足 $\alpha\lim(b_R/g_R)>2N/[3(N+2)]$，则接触比有严格正下界。若 (1) 两桥的最优常数在 $c_2>0$ 时于极限取等，则 $Q$ 的二阶导数为一。确实其各阶导数在零点的相邻比不增，四阶等于二阶的平方迫使前四个比都等于一。故 $Q=e^t$，再由 (5) 得 $c_k=\kappa^k k!/(\kappa)_k$。本页未证明给定临界格上确有这样的取等列，也没有把一次格点接触直接换成磁四阶亏损。

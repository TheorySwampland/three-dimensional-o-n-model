# 保留原角乘子时的外端导数

**研究推导，待复核。** 接[隐藏乘子的一次转移](../leaf/hidden.md)和[双端中心化](../adaptive/contrast.md)。全程允许另选相容的正参考 $\Pi$。测试仍在真实 $P$ 上配对。包括下一批先决在内，下面给出一个准确的递推式，分开实际外端的分隔误差与更换参考造成的额外项。后者若无估计，不能用带号终点直接封口。

## 外端与分数

$P$ 为真实律，$Z$ 为保留的外端，$D$ 为有相容边缘的带号表。以下只在有限表作，$P$ 和 $\Pi$ 在实际可达的字串上均正，$D$ 也只支在这些字串。设 $B$ 为不含 $Z$ 的公用读数。除特别注明外，所有条件期望及配对均用 $P$。写
$$
   s_A=\frac{dD_A}{dP_A},\quad
     \tau_B=s_{BZ}-s_B,\qquad
        R_B=\frac{dP_{BZ}}{d\Pi_{BZ}},\qquad
                         T_B=R_B\tau_B .
$$
总把 $R_B,T_B$ 视为 $B,Z$ 的函数。设 $U$ 为下一枚报告，$\nu(u)=\Pi(U=u\mid B,Z)$。有
$$
 \begin{aligned}
       \sum_u\nu(u)R_{BU}(u)&=R_B,\\
       \sum_u\nu(u)T_{BU}(u)&=T_B-e_B,\qquad
       e_B=R_B E[s_{BU}-s_B\mid B,Z].
 \end{aligned}                                                      \tag{1}
$$
第二行只用 $dD/d\Pi$ 的相容性和 $s_{BUZ}$ 对 $P(U\mid B,Z)$ 的投影。特别是
$$
 e_B=R_B\sum_u
          (P(u\mid B,Z)-P(u\mid B))(s_{BU}(u)-s_B).
$$
所以在此处只须**真实**分隔，不须对参考 $\Pi$ 作匹配检验。若 $p(U=u\mid B)\ge\kappa_*$，且 $\|s_{BU}\|_p\le A$，$p>1$，$p'=p/(p-1)$，则对任何乘子 $a$ 有
$$
  |E[a e_B]|\le C\kappa_*^{-1/p} A
        \|a R_B\|_{2p'}\,
        \left(E\|P(U\mid B,Z)-P(U\mid B)\|_1\right)^{1/(2p')}.       \tag{2}
$$
确实对 $U$ 的最大值按共同正底估计 $p$ 次矩，条件总变差不超过二，再用三因子 Hölder。要求 $s_{BU}$ 的真实 $p$ 次矩时，不将它与[混合矩](../adaptive/contrast.md#双端测试)混为一谈。只有混合矩的情形可在上式的求和中将 $s_{BU}$ 的大值另行分出，对有上确界的 $aR_B$ 按该文 (2) 的证明处理。

## 对一个分支的两次转移

给当前任务的两代输入 $W$。设在 $P,D,\Pi$ 上给定 $B,W$ 后生成 $U$ 的核均为 $L$，再给 $Z$ 亦同。则 $s_{BUW}=s_{BW}$，而 $s_{BUWZ}=s_{BWZ}$，所以 $R_{BUW}=R_{BW}$ 和 $T_{BUW}=T_{BW}$。允许读到 $W$ 时再加更多先决 $V$；设 $G=(B,U,W,V)$。要求在 $G$ 及 $G,Z$ 上，全部局部私有记录在给出 $W$ 及相应外部记录后能对三张表按同一核生成，如[追加先决](../leaf/hidden.md#追加先决)。于是 $R_G,T_G$ 可只读 $B,Z,W,V_{\rm ext}$。

给旧真实乘子 $f$。允许选一个隐藏变量 $\xi$，使在真实律给定 $B,Z,W,\xi$ 后 $U$ 的核仍为 $L$，再给 $V_{\rm ext}$ 后亦然。令
$$
      g_u=E[f\mid B,Z,W,\xi,U=u],\qquad g_*=\sum_u L_u g_u,\qquad
                 h=\frac{\nu(U)}{L_U}g_*-g_U.
$$
那么
$$
 \begin{aligned}
     E[f(R_{BU}-R_B)]&=E[h(R_G-R_{BU})],\\
     E[f(T_{BU}-T_B)]&=E[h(T_G-T_{BU})]-E[f e_B].
 \end{aligned}                                                      \tag{3}
$$
事实上 $h$ 给定 $B,Z,W,\xi,V_{\rm ext}$ 后积分为零，故 $R_G,T_G$ 项为零。余下项对 $U$ 求和再用 (1) 得证。取 $V_{\rm ext}$ 时只需 $h$ 在上述条件下有零平均，不要求 $g_u$ 在多给 $V_{\rm ext}$ 后仍等于新的条件均值。若 $c$ 可由 $B,Z$ 读出，还可在 (3) 各项共同乘 $c$。以下取 $c$ 为一个**此前**的外端分数差。

## 整个前缀的恒等式

记某一节点的公用读数为 $F$，端点 $G$ 已经包括从本格读到两代输入所需的先决。对任意乘子 $f$ 写
$$
              \mathcal I(f;F,G)=E[f R_G(\tau_G-\tau_F)] .
$$
令 $G=(F,U_1,\ldots,U_m)$，次序为[合法前缀](../leaf/cone.md#一次补读)，冗余的 $W$ 可由末端读出。取 $B_i=(F,U_{<i})$，$F_i=(B_i,U_i)$。令 $G_i$ 是从当前候选 $U_i$ 再读至其两代输入的端点，也可带它自己的先决。将 $B_i,U_i,G_i$ 代入 (3) 计算 $h_i$。各次转移可分别选 $\xi_i$。则
$$
 \boxed{\begin{aligned}
       \mathcal I(f;F,G)
          &=\sum_i \mathcal I(h_i;F_i,G_i)-\sum_i E[f e_{B_i}]
                  +\sum_i C_i ,\\
      C_i&=E[h_i(R_{G_i}-R_{F_i})(\tau_{F_i}-\tau_F)] .
 \end{aligned}}                                                     \tag{4}
$$
要证 (4)，将左侧写成
$$
        E[f(T_G-T_F)]-E[f\tau_F(R_G-R_F)] .
$$
先在同一列 $F,U_1,\ldots,U_m$ 上将两个分数差各自望远镜。然后第二项在 (3) 的第一行共同乘旧的 $\tau_F$，第一项用第二行。在每个新的 $G_i$ 上把 $\tau_F$ 换成 $\tau_{F_i}$ 即得所写 $C_i$，符号为正。若在几次操作之间改变 $\Pi$，只要每行 (1) 所用的联合记录有相同的母边缘，且 (3) 及下一次前缀使用同一 $G_i$ 上的分数便足够。

特别地，当 $\Pi=P$ 时所有 $C_i$ 恒为零。而 $\Pi$ 改了局部预测时，直接把 $T_G-T_F$ 误当成 $R_G(\tau_G-\tau_F)$ 会多出 $(R_G-R_F)\tau_F$，它没有末端带宽的上盖。(4) 将总和中的这一误差移回各次出现的前缀，只需处理**一段内**的增量 $\tau_{F_i}-\tau_F$。它也说明为何不能在完成 (3) 后任意给 $G_i$ 新增资料再直接计算 $\mathcal I$。旧乘子 $h_i$ 与 $R_{G_i}$ 配为零，但乘了 $\tau_{F_i}$ 后，因 $\tau_{F_i}$ 读 $U_i$，这项未必为零。必须对已选的同一 $G_i$ 保留 $C_i$。

## 转换到一枚增量

还可将 (4) 的额外项分到单次增读。置 $\Delta_j=\tau_{F_j}-\tau_{B_j}$。对每个 $j$ 有
$$
 \begin{aligned}
   \sum_i C_i
      &=\sum_j E\left[
          \left(h_j R_{G_j}-\sum_{i\ge j} h_i R_{F_i}\right)
                                                         \Delta_j\right]\\
      &=\sum_j E\left[
       \big(h_j(R_{G_j}-R_{F_j})+ f(R_G-R_{F_j})\big)\Delta_j
                                                            \right]. \tag{5}
 \end{aligned}
$$
第一步用 $i>j$ 时 $\Delta_j$ 已由 $B_i,Z$ 给定，所以 $h_i R_{G_i}$ 一项为零。第二步再对 $i>j$ 用 (3) 首行乘 $\Delta_j$，在同一份 $\Pi$ 的前缀上望远镜。无需给 $f$ 任何额外可测性。由此若后续所有前缀都没有新的正反密度变化，且本次 $F_j$ 至 $G_j$ 亦无变化，则该增量的附加项即消失。反过来，在已经给出一只壳的报告后才改变条件核，即使此前边缘都不变，也不保证这一性质。

对 (5) 最后一行括号中任一权 $A_j$，取给定 $F_j,Z$ 的均值 $a_j$，再写 $\bar a_j=E[a_j\mid B_j,Z]$。则
$$
              E[A_j\Delta_j]=
       E[(a_j-\bar a_j)\Delta_j]
                 - E[\bar a_j e_{B_j}/R_{B_j}] .                   \tag{6}
$$
因为给定 $B_j,Z$ 的 $\Delta_j$ 正是 $-e_{B_j}/R_{B_j}$ 的平均意义等式。第二项可用 (2)；第一项需要 $a_j$ 在 $U_j$ 处的变动确有小量，或需进一步转移。只用 $R$ 的固定正阶矩不能在 (5) 中逐次得到这种小量。

## 与双端测试的入口和出口

若 $\Pi=P$，$G=(F,X)$，$f=f_0(X,F)g(Z,F)$，两因子模至多一，由真实联合表计算
$$
 \mathcal I(f;F,G)=
        D(f_0g)-D(f_0 E[g\mid X,F])
            -D(g E[f_0\mid Z,F])+ D(E[f_0g\mid F]).
$$
把第二、第三项的条件均值都只留 $F$，末项改为给定 $F$ 的两个均值的积，即为[双端测试](../adaptive/contrast.md#双端测试)。三处误差按[真实混合矩界 (2)](../adaptive/contrast.md#双端测试)以给定 $F$ 后 $X,Z$ 的平均条件总变差处理。若入口在 $G$ 上另加了先决，先以整组内端作 $X$，$f_0$ 只读其中原来所需的部分，仍可用同一估计。

若终点允许隐藏 $f$，只须把 $f R_G$ 投到 $G,Z$ 上。分数差 $\tau_G-\tau_F$ 已在该表上，故这是准确配对。投影所得函数未必在内外两端分解为有界积，亦未必具有上确界。对任意有界单组测试 $a(G,Z)$，有直接恒等式
$$
 E_P[a(\tau_G-\tau_F)]
      =D(a)-D(E[a\mid G])-D(E[a\mid F,Z])+D(E[a\mid F]).
$$
在混合矩和无分母子式的估计中可在整张 $G,Z$ 表上展开，不必逐个内端原子求和。事实上在每个 $F$ 条件下，令 $p,q$ 是 $P,Q$ 的未归一表，$r=p(1)>0$，$s=q(1)$，$D=(Q-P)/\delta$。写 $x$ 为 $G$ 中的新位置，$z$ 为 $Z$。若用 $p_x,p_z,q_x,q_z$ 表局部边缘，则左侧所配对的有号质量乘 $\delta$ 后恰为
$$
     q-p\frac{q_x}{p_x}-p\frac{q_z}{p_z}+p\frac{s}{r} .
$$
当 $p$ 为条件积时，这等于
$$
 \frac{sq-q_xq_z}{s}
       +\frac{(q_x-sp_x/r)(q_z-sp_z/r)}{s}.
$$
一般情形需另加
$$
       \left(p-\frac{p_xp_z}r\right)
                  \left(\frac sr-\frac{q_x}{p_x}-\frac{q_z}{p_z}\right).
$$
若有 $q_x/p_x,q_z/p_z$ 的上界，可以直接用此式。没有这些上界时，对每个 $F$ 用 $a$ 的真实条件均值作如下替换。把 $E_P[a\mid G]$ 换成只对 $z$ 按 $p_z/r$ 平均，把 $E_P[a\mid F,Z]$ 换成只对 $x$ 按 $p_x/r$ 平均，末项按两边缘积平均。三个实际一阶变化均由真实条件相关控制。替换后正是以 $a$ 配对
$$
               D_{xz} - D_x p_z/r - D_z p_x/r + D(1)p_xp_z/r^2 .
$$
在 $D=(q-p)/\delta$ 下，$q$ 部分用上面 $s\ne0$ 的两项分解，$p$ 部分只剩 $p-p_xp_z/r$。在[双端估计 (1)](../adaptive/contrast.md#双端测试)的坏 $F$ 上直接用 $D$ 的边缘绝对质量，好 $F$ 上用同一份子式和平方误差。若 $\|a\|_\infty\le1$，记 $v$ 为给定 $F$ 后 $x,z$ 的真实平均条件相关总变差，得到
$$
       |E_P[a(\tau_G-\tau_F)]|
        \le C\left[
             \frac{\mathcal N(D(P))+\mathcal N(D(Q))}{\delta}
                    +A v^{1/p'}+\delta^{p-1}A^p\right].             \tag{7}
$$
这里 $\mathcal N(D(P))$ 中的 $D(P)$ 沿用[二阶子式](../leaf/minor.md)的记号，$A$ 是当前整表的混合矩。若投影仅有高矩，先截断，尾部需另估真实分数在同一集合上的积分。上述步骤并未将带号的混合矩改成全表真实分数矩。

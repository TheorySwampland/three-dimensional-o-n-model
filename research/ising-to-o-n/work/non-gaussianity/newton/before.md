# 在低内尺度比值上截短调号半径

**研究推导，待复核。** 取[真边树](tenth.md)的三维零场最近邻铁磁单位球面、固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。记
$$
 z=s^1+\mathrm i s^2,\quad
 X_r=\sum_{v\in Q_r}\langle z_0\bar z_v\rangle,\quad
 b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
 x=\limsup_r\log_r X_r,\quad p=\limsup_r\log_r(r^3 b_r).
$$
以下不用 Wick。首先有
$$
                    \boxed{\qquad x\ge75/67 .\qquad}               \tag{1}
$$
再设 $\mathcal O$ 表示[真迹上的初图算子界 (8)](separate.md#初始算子越过原端点)，在任给多项式留盒尺度、任给负幂例外及任给小正幂的二范数上界下成立。将证明
$$
         \boxed{\qquad \mathcal O\quad\Longrightarrow\quad
                         p>1.1194 .\qquad}                          \tag{2}
$$

## 普通上指数

反设 $x<1+e$，其中 $47/42<1+e<75/67$。令 $\beta=2-e$。由 $p\le x$，有 $B_r\lesssim r^{-\beta}$。用[薄片位移](../returnpath/slab.md)代替[带权割](../splice/cut.md)中的位移估计。确实按[仅用二荷的分离价格](../returnpath/slow.md#逐处只用二荷的分离代价)，每枚有 $q\ge2$ 根外接腿的标记，分离幂可取 $q\beta/2$，薄片证明仅用
$$
                   8\beta/5>3,\qquad 3-4\beta/3<1 .
$$
于是对于任意给定的正幂下限及任意 $\omega<1$，除去任给负幂例外，任何连续接触子列的跨度若超过下限，其上必有端距至少为跨度的 $\omega$ 次幂的游程。预定点端上可先增大例外次数，再用于[两种终点](../returnpath/terminal.md#同一套指数条件)的多项式窗权。

其余[长段估计](../splice/cut.md#长段)只用双出现字的无权冲突界，故其系数在 $\omega\uparrow1$ 时仍趋于 $(8-67e)/20>0$。这里所用的磁幂为 $\beta$，由 $x<1+e$ 得到，全部所需的系数 $3-a-b_0,\ a+\beta-3$ 也严格正。另一行只用开段和原路的真实指定边。按[两种终点的三类门槛](../returnpath/terminal.md#同时处理两种终点)，任一 $0<\alpha<1$ 和 $0<\nu<\alpha(1-2e)$ 都可在接触列跨度至少为留盒基准尺度的 $\alpha$ 次幂时节省该尺度的 $\nu$ 次幂。由此仍得终窗平方估计及穿越比较。取 $\alpha=1/3$，满足
$$
                 2e<\alpha(1-2e),\qquad \alpha<1/2-e .
$$
于是近、远两项都与首达正底矛盾，即得 (1)。没有用长段之外的带权冲突估计。

## 设有初图算子界

反设有 $\mathcal O$ 且 $p\le1+e$，固定
$$
                 e=0.1194,\qquad\beta=1.8806,\qquad
                              \lambda=1.543.
$$
由[真边树稿的普通磁幂](tenth.md#普通磁幂)同样有
$$
                      p\le1+e<75/67\le x<3-\lambda .              \tag{3}
$$
这里前几项用 (1)。末项先设 $\lambda_*=3-x\le1.543$，由[慢二荷时间](../returnpath/slow.md#在普通磁纪录上比较)及 $\mathcal O$ 有 $\lambda_*\ge1.5112$。在此区间，原处的[无内边表 (2)](tenth.md#普通磁幂)仍只用 $\beta>3/2$；其它所列的 $L,D$ 求和幂条件都成立。取 $\eta\uparrow(\beta-\lambda_*)/2$ 时，$\Psi$ 的极限小于 $-0.022$。故[长腿插值的参数式 (8)](explicit.md#有初图算子界时的参数式)仍成立，以 $\lambda_*$ 代该式的 $\lambda$。该式右侧在上述区间递增，末端小于 $-0.00024$，矛盾。

按[真边树的两种费用](tenth.md#两种树费用)取 $\Phi,g,h$、游程端距对数 $\ell_i$ 和最近距离对数 $s_v$，后者上截至门槛 $t$。给定角图读两条独立未归一留盒桥 $P,Q$，选出顺 $Q$ 接触 $P$ 的全部 $\ell_i\ge t$ 的游程，共 $m$ 条。仍取 $\omega$ 充分接近一，因 $8\beta/5>3$，前节的位移结论与[有限条数](../returnpath/finite.md)同时适用。置
$$
                     \rho=1/5,\qquad\zeta=10^{-6}.
$$
两次使用[原稿的树估计 (3)](tenth.md#两种树费用)，即在每批固定的距离二进档、重合型和次序上，合计位置后的质量负对数至少为
$$
      \sum_i [A(\ell_i)+\zeta\ell_i]
               -\tfrac12\sum_v B(s_v,t)
                   -3(1/\omega-1)mt-C_0-o(1),                     \tag{4}
$$
其中 $C_0$ 与门槛及 $m$ 无关。

## 第一组保留近点增益

仍用[整棵树 (1)](arm.md#全长估计)。在其中的 $I_0$ 加入[三腿点对的估计](../returnpath/gap.md#保留门槛以下的端点费用)。取
$$
 \begin{aligned}
  \mathcal E(s,t)&=\max_{0\le y\le s}
    \left[\tfrac12\min\{h(t)-h(s),\Phi(s)-\Phi(y)\}
                             -(h(s)-h(y))\right]_+,\\
  A(u)&=2\Phi(u)-(3+\rho e+\zeta)u,\\
  B(s,t)&=(3+3\rho e)s-(1+\rho)\Phi(s)
                 -(4+2\rho)h(s)-(1-\rho)\mathcal E(s,t).
 \end{aligned}                                                       \tag{5}
$$
确实，在门槛 $t$ 以下恰有两枚编号处于同一分量时，$I_0$ 中两点间至多有一条真边，故可取所引 $I_0$ 的增益。若重合，按一处四根外臂；影响固定普通端的有界枚照旧放入 $C_0$。对至少三枚的部分，位置计数函数现在是 $J(u)=3u-\Phi(u)+\rho e u$。在 $h'>0$ 处有 $J'=3-\beta+\rho e+h'\ge2h'$，所以 $J'/6\ge h'/3$，仍能按该证明给每个编号补上 $\mathcal E$ 的余量。$I_5$ 及各真边的费用没有改变。

## 第二组只按冲突数付费

对另一份估计，以连接段两端为同一字母，按 $P$ 的访问次序作双出现字。将首尾缺连接腿的两个编号补作一个字母，改动有界处，费用计入 $C_0$。由[无权冲突界 (3)](../splice/cut.md#删除整段)，有赋号使相邻同号的边数至多 $3m/4+O(1)$。按[五次矩 (2)](../splice/five.md#两荷与一荷的合并)，给每枚规定编号的两根 $P$ 臂赋与所在连接段端腿相同的号。只需在两端都受规定且冲突的真边上另删一步。

这次若边端距为 $d$，辅助步尺度只取 $H=d\wedge R^t$。按[上截的辅助步](explicit.md#辅助步的半径上截)，选步位置数除以可选步数至多付 $C H^2$，两枚同号辅助腿在接回物理图后可付 $C_* B_H$。每个保留标记的内尺度 $R^{s_v}$ 均未超过 $R^t$，故辅助点仍与它相距至少 $c R^{s_v}$。各冲突只需支付对数代价 $et$。这笔总费用在插值后至多是
$$
        \tfrac34 \rho e\, m t+O(1)
                   \le \tfrac34 \rho e\sum_i\ell_i+O(1).
$$
这里的 $I_5$ 对 $P$ 只用单点净荷及分离费用，故除去刚计的辅助步，其余如[原来的第二组](tenth.md#两种树费用)，位置计数函数改为 $J(u)=3u-(1-\rho)\Phi(u)$。即有 (4)，取
$$
 \begin{aligned}
       A(u)&=(2-\rho)\Phi(u)-(3+3\rho e/4+\zeta)u,\\
       B(s,t)&=3s-(1+2\rho)\Phi(s)-(4+2\rho)h(s).
 \end{aligned}                                                       \tag{6}
$$

## 门槛选择及结论

分别取
$$
\begin{array}{c|c|c|c|c}
         & b &c&C&d\\ \hline
 (5)&(1+e-2\rho+4\rho e)/(1-e)&3+\rho-b&
              (1+\rho e+\zeta)/(1-e)&2-C\\
 (6)&(1+e-4\rho+2\rho e)/(1-e)&3-b&
              (1+\rho+3\rho e/4+\zeta)/(1-e)&2-\rho-C .
\end{array}
$$
于是 $A\ge dg-Ch$，$B(s,t)$ 的前三项合计至多 $b g(s)-c h(s)$。令 $k_1=(\beta-\lambda)/(\lambda-1),\ k_2=0.2$。对第一、二组分别用 $k_1,k_2$，令 $a=d-Ck$，$D_\xi=4(c-\xi)ak-(b-\xi k)^2$。代入上述数值得

| 组 | $\xi$ | $a$ 下界 | $D_\xi$ 下界 | $cd-bC$ 下界 | $b(b-d)/(cd-bC)$ 上界 |
| --- | --- | --- | --- | --- | --- |
| (5) | $0.38$ | $0.114$ | $0.064$ | $0.828$ | $0.099$ |
| (6) | $0$ | $0.140$ | $0.116$ | $0.500$ | $0$ |

第二组 $d-b>0.000010$。第一组有 $b\ge\xi,\ c\ge3\xi,\ 1-\rho\ge2\xi,\ C>d,\ bC/d<b/k_2$。因此可按[带近点增益的递推 (7)–(8)](../returnpath/gap.md#第一种系数)选择门槛。具体地，固定 $t_0<1$，若在 $[T,t_0]$ 内无法用第一组使
$$
       \max_{s\le t}B(s,t)\le A(l) \qquad (t\le l\le2),
$$
就有 $h<k_2g$ 于 $[T,t_0/K_1]$，其中 $K_1$ 可预先固定。这里第一步用 $A\ge a g$ 及 $h\le k_1g$，以后每次新最大值使用 $\xi\min(\Delta h,\Delta g)$。切换点的降幅来自 $D_\xi>0$，另一个端点的降幅来自表中末列小于 $k_2$，与原递推相同。

在这个区间内再按[没有增益项的第二组递推](tenth.md#选择门槛)，以 $U=t_0/K_1$ 截短 $l$ 的上限。因有 $b<d$，总能在 $[T,K_2T]\subset[T,U]$ 中取到第二组门槛。按[同根两桥](tenth.md#同根两桥)，先用 (4) 给前一组的游程长度对数和定出常数，再定 $t_0$，然后给后一组定出依赖 $U$ 的常数，最后定 $T$。取 $3(1/\omega-1)<\zeta/2$ 即可。由 (3) 中的 $p<x,\ 2\lambda>3$，同一证明给出矛盾，得到 (2)。

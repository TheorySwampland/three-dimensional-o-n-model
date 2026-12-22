# 一维受场块也可以任取两端

**研究推导，待复核。** 取[给定振幅的整条桥](amplitude.md#结论)的条件，这里 $A$ 只有一维，取 $f\ge0$ 非零，$t_A\to\infty$，另一块场强 $t_B\ge0$ 可以任意变化。则该文的 (1) 对一维块也成立，**两端都不要求受 $f$ 控制**。$N\ge3$ 任意固定。证明利用许多条同向的 $g\to f$ 桥，比较在第一块依次扣量与在一个二维块反序扣量。不需条件 Ising 图自身有横色。

## 一轴和一个平面

从 $B$ 截出二维平面 $C$，包含 $B$ 场轴，剩余分量不动。实轴 $X$ 在 $A$，$Y,Z$ 在 $C$，均带 $\sqrt2$。为简便记 $t=t_A,\ s=t_B$，真实场是 $tX_f+sY_f$。每个 $t,s$ 先取热力学、格距，再送 $t\to\infty$。按该场抽平方振幅
$$
         r=(a,b)=(|P_A\mathbf s|^2,|P_C\mathbf s|^2),
                  \qquad \text{其律记为 }\mathbb P .
$$
给定 $r$，这两块分别为条件 Ising 图和 XY 图，独立。$N=3$ 时 $a+b=1$。给 $g,k$ 任意非负光滑紧支窗，$g\ne0$。置
$$
         c=G(g,f)>0,\quad d=G(g,k)/c,\qquad
         p=G*f,\quad v=k/p,\qquad W=L(v)/\alpha .
$$
$L$ 为整图时钟单位的实际桥占用。用 $\nu^A_{gk}(a)$ 表在 $a$ 上带 $tX_f$ 场的普通桥，不接场端。记
$$
       M_A(g,k;a)=\int d\nu^A_{gk}(a),
             \qquad m_A(k;a)=\langle X_k\rangle_{A,a,t}.
$$
$C$ 块用 $b,s,Y$ 同样记号。要先证明
$$
                 \boxed{\quad
              \mathbb E_{\mathbb P}|M_A(g,k;a)-c d|\to0 .
                         \quad}                                      \tag{1}
$$

## 一份可对两块使用的有界误差

取无迹矩阵 $R=P_A-P_C/2$，格点张量为 $D_R(v)=m_R^{-1}\sum_x v(x/R)\mathbf s_x^{\mathsf T}R\mathbf s_x$。上标 $\circ$ 减整图真实有场均值。定义
$$
          J=\alpha^{-1}D_R^\circ(v)-t X_k^\circ+\tfrac12s Y_k^\circ,
                             \qquad H(r)=\mathbb E[J\mid r].
$$
$J,H$ 以及
$$
           t(X_k-m_A(k;a)),\qquad s(Y_k-m_C(k;b))
$$
的每个固定阶范数在格距上极限后都有与 $t,s$ 无关的上界。理由同[双场下的误差](../longitudinal/drop.md#原图的有界误差)。由[磁链](../polar/all.md#恢复全部含磁腿的词)将磁场均值平移 $(t,s)p$，张量产生的两项线性平移恰被消去，常数项由中心化消去。再在 $J-H$ 中给定 $r$ 及其中一块的方向，可用两块的条件独立分别保留两项。把 $k$ 换成 $g$ 同样成立。特别在 $\mathbb P$ 下
$$
      \operatorname{Cov}_{A,a,t}(X_g,X_k)\longrightarrow0
$$
于任一固定阶范数；$s\to\infty$ 时 $C$ 的同类协方差亦然。

在任一张 $A$ 图上读一条 $g\to f$ 桥，总扣量表 $T$，令
$$
                D_A=t[m_A(k;a)-m_A(k;a-T)] .
$$
则
$$
 \boxed{\begin{aligned}
       M_A(g,f;a)&=t^{-1}m_A(g;a),\\
       \int D_A\,d\nu^A_{gf}(a)
              &=M_A(g,k;a)-\operatorname{Cov}_{A,a,t}(X_g,X_k).
 \end{aligned}}                                                       \tag{2}
$$
第一式由一枚磁端接纵源。将 $f$ 改为 $f+u k$，对 $u$ 微分，显式端窗给 $M_A(g,k;a)$，余配分比给 $-D_A$，即得第二式，见[磁化变化式 (3)](../longitudinal/drop.md#磁化变化的二阶矩)。对 $C$ 在 $s>0$ 时两式也成立。两块的磁化均随各点半径不减，故 $D_A,D_C\ge0$。对 Ising 用 Griffiths；对 XY 把正纵源连至共同辅助点，用余弦 Ginibre 并计入实际磁腿的显式半径。这里正是使用 $f\ge0$ 的地方。

## 按相反顺序归还真实时间

先抽 $r_0=(a_0,b_0)$，在 $A$ 依次读 $j$ 条 $g\to f$ 桥，每条除以 $c$，记整份未归一测度为 $Q_j$。桥有编号，记
$$
  a_i=a_{i-1}-T_i,\quad b_i=b_{i-1}+T_i,\quad r_i=(a_i,b_i)
                        \qquad(1\le i\le j).
$$
等价地，可先按 $\mathbb P$ 抽 $r_i$，此前 $i$ 条在 $C$ 从 $b_i$ 起按 $i,\ldots,1$ 的反序扣除，以后各条仍在 $A$ 从 $a_i$ 起正序扣除，两批都每条除以 $c$。确实在振幅密度中各块配分含相应的径向幂。按已读路作平移，两块配分比望远镜消去，留下的正是 $A$ 的 $a_j$、$C$ 的 $b_0$ 两份配分和其余分量未动的配分。它们不依赖从哪一时刻开始读取。即使 $a+b=1$，平移也是在同一单纯形坐标上作，Jacobian 为一。参见[两块卷积](../longitudinal/sample.md#不读振幅时恢复整图)。

记 $P_l^A(a),P_l^C(b)$ 为相应块连读 $l$ 条 $g\to f$ 桥再除以 $c^l$ 的总质量，$P_0=1$。$r_i$ 在 $Q_j$ 下相对 $\mathbb P$ 的密度是
$$
                           P_i^C(b)P_{j-i}^A(a).                     \tag{3}
$$
对固定 $l$，两份 $P_l$ 均有一致的各固定阶矩。事实上
$$
  P_l^A(a)\le\frac{\langle X_g^l\rangle_{A,a,t}}{(ct)^l},\qquad
  P_l^C(b)\le\frac{\langle Z_g^l Z_f^l\rangle_{C,b,s}}{c^l}.
$$
第一式将全部 $X_g$ 端各接到一枚场腿，余下配对项非负。第二式在横向端中保留指定配对。用条件 Jensen 及整图磁高斯，$X_g/t$ 的各阶有界，$Z$ 的矩不随场变。在 $s\to\infty$ 时还可对 $C$ 用第一种界。

由[受场末端的边缘一致 (2)](../longitudinal/sample.md#不读振幅时恢复整图)逐条去掉末条，$P_l^A\to1$ 于 $\mathbb P$ 的一次范数，故亦于任意固定阶范数。在 $s\to\infty$ 时 $P_l^C\to1$ 同样成立。这些 $P_l$ 各只看一块，不需在该引理中同时给定两表。另由[整桥联合律](identify.md#结论)，不读振幅的 $j$ 条桥上，$W_i$ 的全部固定混合矩趋于独立同律的参考值。单桥参考均值为 $d$，记方差为 $\sigma^2$。确实单桥的分母 $c$，一次时钟给 $G(g,vp)=G(g,k)$。

令 $D_i$ 为在 $A$ 从 $a_{i-1}$ 扣至 $a_i$ 的 $D_A$，$D'_i$ 为在 $C$ 从 $b_i$ 扣至 $b_{i-1}$ 的 $D_C$，$s=0$ 时 $D'_i=0$。逐份有
$$
        H(r_{i-1})-H(r_i)
                       =\tfrac32 W_i-D_i-\tfrac12D'_i .              \tag{4}
$$
这是因为 $a-b/2$ 的变化为 $3T_i/2$。所以由非负性和 (3)，$D_i,D'_i$ 在固定 $j$ 时有一致高矩。$s\to\infty$ 时 (3) 对每个固定 $i,j$ 都趋于一，故先取上述全部上极限后，这些高矩的界还可与 $i,j$ 无关。

## 一条尚未受控的桥可以移至最前

给任意 $|F(r_0)|\le1$，每个固定 $j$ 和 $1\le i\le j$ 有
$$
      \int F(r_0)D_i\,dQ_j
          =c^{-1}\mathbb E_{\mathbb P}[F(r)M_A(g,k;a)]+o(1).        \tag{5}
$$
先投掉 $i$ 之后的各条。由上述固定 $j$ 高矩和受场末端的边缘一致，可以先截断 $D_i$ 再放开。这里的 $F$ 可以依赖 $b_0$；给定 $a_0$ 后，$b_0$ 与全部 $A$ 路条件独立，且 $D_i$ 只看 $a_0$ 和这些路。故先给 $a_0$ 取 $F$ 的条件均值即可。对第 $i$ 条用 (2)，条件协方差按其高矩及 (3) 趋零。余下恰是前 $i-1$ 条受控桥和一条 $g\to k$ 桥的联合读数。按真实路可交换性，将 $g\to k$ 移到最前，再逐条投掉 $i-1$ 条。所用[原振幅边缘一致](../longitudinal/sample.md#不读振幅时恢复整图)允许额外表的端窗任意，故不需要先控制 $M_A(g,k;a)$ 的高矩或它的逐图值。

因此为证 (1)，只需证
$$
       \lim_{j\to\infty}\limsup_{t\to\infty}\limsup_R
                   \int\left|\frac1j\sum_{i=1}^jD_i-d\right|dQ_j=0 .
                                                                    \tag{6}
$$
事实上平均 (5)，再用 $r_0$ 边缘 $P_j^A\to1$，选 $F$ 为所需误差的符号即可。下文每次先固定 $j$，无须让桥数随格距增大。

## 补场为零

此时 $D'_i=0$。关键是 $H(r_j)$ 在 (4) 求和后可能有 $j$ 阶漂移。取 $\zeta=(Y+\mathrm i Z)/\sqrt2$。由 $C$ 块的平衡荷配对，
$$
            P_j^C(b)=\frac{\langle\zeta_g^j\bar\zeta_f^j\rangle_{C,b,0}}
                                  {j!c^j}.
$$
对 $J$ 在固定 $r$ 下作条件 Jensen。因 $s=0$，$J$ 对 $C$ 块只读 $b$，与其角变量条件独立。故由 (3)
$$
 \begin{aligned}
     \int \big(H(r_j)+jd/2\big)^2dQ_j
       &\le\frac1{j!c^j}
        \left\langle \zeta_g^j\bar\zeta_f^j(J+jd/2)^2\right\rangle .
 \end{aligned}                                                       \tag{7}
$$
这里先用 $P_j^C\ge0$ 乘条件平方界，再将其读成磁词；没有把复磁词当成逐自旋的正密度。

对固定 $t$，按 $u$ 的前两阶，[全色磁链](../polar/all.md#恢复全部含磁腿的词)给
$$
      \frac{\langle \zeta_g^j\bar\zeta_f^j e^{uJ}\rangle}{j!c^j}
           \ \simeq\
      \langle e^{uJ}\rangle
       \left(\frac1c\sum_{l\ge0}(-u/2)^l
                           \langle g,G(vG)^l f\rangle\right)^j .
$$
$R$ 在 $C$ 上为 $-1/2$，不能把这两色转成 $X$，故每根正腿接一根负腿，得到一条标量链。普通指数和中心化常数都保留在共同因子中。单条括号恰为参考 $W$ 的 $-u/2$ 形式矩母函数。由 $\mathbb E J=0$、统一二阶界，(7) 给
$$
              \limsup_t\limsup_R\int (H(r_j)+jd/2)^2dQ_j
                                \le C+j\sigma^2/4 .
$$
首端 $H(r_0)$ 只有 $O(1)$ 二阶费用，因为 $P_j^A\to1$。求和 (4)，用 $j^{-1}\sum W_i$ 的极限均方误差 $\sigma^2/j$，遂得 (6)，其中 $3d/2-d/2=d$。

## 补场有界

此时只须把 (1) 的依概率结论从 $s=0$ 移回。$M_A(g,k;a)$ 作为 $a$ 的函数不显含 $s$。有界 $s$ 的两表律相对 $s=0$ 的密度为条件磁指数 $\langle e^{sY_f}\rangle_{C,b,0}$ 除以其平均，分母至少一，二阶范数由 Jensen 和整图横向高斯一致控制。故 (1) 的依概率结论不变。其均值仍由不读振幅时的整图桥质量趋于 $c d$，非负性使一次范数也收敛。

## 补场趋于无穷

(3) 使 $H(r_j),H(r_0)$ 在求过两重上极限后都有与 $j$ 无关的二阶界。此时按相反方向证明
$$
       \limsup_t\limsup_R
          \int\left|\frac1j\sum_{i=1}^jD'_i-d\right|^2dQ_j\le C/j .
                                                                    \tag{8}
$$
对 $i<l$，从 $r_j$ 出发在 $C$ 上依次扣量。先投掉编号小于 $i$ 的各桥。权为 $(D'_i-d)(D'_l-d)$，先截断，用已证高矩放开。接着给定 $C$ 的反向历史，积分第 $i$ 条，按 (2) 其中心化积分为
$$
 \frac1c\left[
       M_C(g,k;b_i)-\operatorname{Cov}_{C,b_i,s}(Y_g,Y_k)
                                      -d\,M_C(g,f;b_i)\right].
$$
其绝对值在已读反向历史下的积分趋零。两份桥质量用[二维块的任意两端 (1)](amplitude.md#结论)，可以保留此前任意固定条 $C$ 桥。协方差用高矩及 (3)。此处 $D'_l$ 只看 $C$ 的反向历史，前述二维结论在只给 $C$ 表时即够。乘 $D'_l-d$ 可先截断，未截断尾在积分第 $i$ 条以前由 $(D'_i-d)(D'_l-d)$ 的高矩控制。因而不同编号的交叉项趋零；同编号由 (4) 及非负性有共同二阶界，证得 (8)。

将 (8) 及 $W_i$ 的平均放回 (4) 即得 (6)。结合有界补场情形，对任意 $s=s(t)$ 反证时抽取有界或趋于无穷的子列，便有 (1)。

## 已有任意额外桥

回到原来的两块 $A,B$。在任意固定 $\Gamma$ 后，$A$ 余表 $a_*$ 的边缘相对于原 $a$ 律有一致的二阶密度。事实上把已有桥全部移到 $B$，则 $A$ 初表正是 $a_*$。此时相对密度为在 $B$ 上给定 $1-a_*$ 后抽取这些桥的总质量。$B$ 至少二维，用垂直于其场轴的一个分量，放大端窗并放开配对，再以 Jensen 和横向高斯给出二阶界。转块的恒等式与 (3) 相同，使用真实时间平移，适用于 $\Gamma$ 中原本混合分派给两块的桥。

因此 (1) 在给定 $\Gamma$ 的余表上仍按未归一测度依测度成立。对应的均值差由整图[不带势边缘一致](../longitudinal/positive.md#结论)趋零，负部至多为 $cd$，所以也按绝对值积分成立。最后用[整条曲线的抽取](amplitude.md#抽取完整曲线)，这次直接取新桥终窗 $k$、$w=0$，每根除以 $G(g,k)$。零窗时结论平凡。于是得到所述任意两端和任意先给整桥的全路径版本。

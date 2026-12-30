# 指定格点到任意外部同向场的真实占据幂次下尾

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。沿用[全部端角的空间比较](holder.md)的记号，以下改用较小的固定磁化盒半径。有限自由子图在 $Q_N$ 内完整，全部纵场 $h\ge0$ 支在 $Q_N$ 外。允许外部任意减边。记
$$
 \begin{gathered}
    W=W_{\lfloor N/8\rfloor},\qquad 1\le s\le N/1000,\qquad
    W\le\epsilon_0 a_s,\qquad x\in Q_{\lfloor N/40\rfloor},\\
    g_l=a_l^2=G_\infty(0,le_1),\qquad
    b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle_\infty,\qquad
    d_l=b_l/g_l,\qquad \Gamma_l=l^3 b_l ,
 \end{gathered}
$$
$G_\infty$ 是全格零场复二点，$\epsilon_0$ 固定充分小。除非特指，$Q_l(x)$ 取最大范数，$\Gamma_l$ 只按半径，不计盒的常数倍体积。

## 结论

从确定的 $x$ 到全场的实色横向路 $\mu_{xh,h}$ 总质量为 $m_x=\langle X_x\rangle_h$，$D_l$ 是其在 $Q_l(x)$ 内的绝对时间总和。则有统一的 $C,c>0$，
$$
 \boxed{\qquad
       \mu_{xh,h}\{D_s\le z\Gamma_s\}\le C W z^c,
                         \qquad 1/\Gamma_s\le z\le1 .
 \qquad}                                                          \tag{1}
$$
若计访问的不同格点数，则允许全部 $0<z\le1$。左边也可只取某组场标签，右边仍按 $W$。$m_x\gtrsim W$ 时和[体窗版本](../arm/lower.md)一样是相对幂次，外部真响应极小时只给绝对估计。

证明中在场的共同自由点 $\star$ **也作真实配对**。用[指定两端的适应删路](../arm/fixed.md)控制到 $\star$ 的整条带时间普通路。最后去掉首次到达 $\star$ 以后的一条根闭路，它在全部尺度的总剂量之和只花固定常数。

## 增广图内的输入

场边作为普通键接到 $\star$。对任意平方振幅表 $0\le q\le1$，包括 $q_\star$，写 $C_q$ 为零场增广复荷矩，$G_q(a,b)=C_q(a-b)$，$H^q_{ab}(i)=C_q(2i-a-b)$，全部读数含实际振幅。$q=\mathbf1$ 时记作 $C_1,G_1,H^1$。涉及局部点而不涉及 $\star$ 的中性表在增广图的读数，就是场强减为 $h\sqrt{q_\star}$、内部也已按 $q$ 减弱的读数。以下估计对所有 $q$ 可同时用，只在读下界时给出对 $q$ 的要求。

取 $R\le s/10$。对局部普通点 $u,v\in Q_{3R}(x)$，
$$
            0\le G_q(u,v)\le G_\infty(u,v)+W^2,\qquad
       |G_1(u,v)-G_\infty(u,v)|\le Cg_N+W^2 .                       \tag{2}
$$
见[补齐和留盒](holder.md#返回全部外角响应)。若 $a$ 到 $u,v$ 的距离分别可比于 $l,R$，$1\le l\le R$，则
$$
                         H^q_{uv}(a)\le C g_R b_l                   \tag{3}
$$
由[内区三点 (2)](../amplitude/external.md#当地的三点)。所有固定倍数范围只在局部使用。

还要两项裂腿。设 $u,w$ 到 $x$ 分别为尺度 $R,l$，$z\in Q_r(x)$，$1\le r\le c_0 l,\ l\le R$。有
$$
            C_q(u+w-x-z)\le C g_R b_l/d_r,\qquad
            H^q_{xz}(u)\le C b_R^2/d_r .                           \tag{4}
$$
确实，可先按 Ginibre 将所有振幅改为一、补齐全格。照[保留一根外腿的裂腿](holder.md#保留一根外腿的裂腿界)，以 $w$ 为共同锚点，把另一个外端从 $\star$ 换成 $u$。在 $a=x,z$ 所需的 $C_1(u+w-2a)$ 上界就是 (3)。其余输入只用 $w$ 与内部点，故第一式成立。取 $w=u$，这次用[内区中性二荷 (1)](../amplitude/interior.md#任意外场下内区的中性二荷上界)给 $C_1(2u-2a)\le C b_R^2$，得到第二式。若 $x=z$，两式直接用同点上界即可。

以 $\nu^q_{ab}$ 表增广图上一枚普通开路测度，用复单位，总质量 $G_q(a,b)$，见[实际时间密度 (4)](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)。$\nu^1_{ab}$ 略去上标。令 $f$ 是 $Q_R(x)$ 上均匀概率，$R\le S\le s/10$。对某固定 $\xi>0$ 有
$$
 \begin{aligned}
       \int D_S\,d\nu^q_{uf}
                &\le C g_R \Gamma_S(R/S)^\xi ,
                                     &&u\in Q_R(x),\\
       \int D_S\,d\nu^q_{uv}
                &\le C g_R \Gamma_S(R/S)^\xi ,
                                     &&u,v\in Q_R(x),\ |u-v|\asymp R,\\
       \int D_R^2\,d\nu^q_{ff}&\le C g_R\Gamma_R^2 .
 \end{aligned}                                                     \tag{5}
$$
距离允许作固定倍放宽。先证最后一式。对边长 $l\le R$ 的子格块 $B$，$k$ 个标记在 $B$ 中互距至少 $\delta l$ 且距两端至少 $\delta l$，$\delta>0$ 固定。割开这些接合、逐次交替赋予标记双荷，见[单链换色](../../large-charge/orderhit.md#单链的次序恒等式)，每个有序表的绝对时间乘积积分至多为
$$
                  C_{k,\delta}(g_l+G_\infty(u,v)) b_l^k .
$$
这里用[外场点态磁矩 (1)](../amplitude/external.md#混合点态矩中每单位净荷的外场费用)，两个普通标签的最近距离都至少为 $c_\delta (l\wedge |u-v|)$，重合按一。若 $B$ 尺度有界，也可用开路总质量及 $T_i\le1$。

对 $f$ 的两端平均后，分离项至多 $C_{k,\delta} g_l b_l^k$。对非分离构形用[重访分格](../amplitude/occupation.md#允许重访)，具体地以各点绝对时间作权，若独立抽取 $k$ 点满足分离条件的概率小于一半，则必有一座边长约 $\delta l$ 的子格块承载固定正比例质量，比例只依赖 $k$。于是对充分大整数 $M$ 作 $M^3$ 等分，取 $\delta=1/M$，若 $P(l)$ 是各格内时间和的 $k$ 次矩积分之和，则
$$
              P(l)\le C_k P(l/M)+ C_{k,M}(R/l)^3g_l\Gamma_l^k .
$$
取 $\rho>D_2,\ p>2\Delta$，再取 $k$ 使 $k(3-\rho)>3+p$，最后使 $C_k M^{3+p-k(3-\rho)}<1/2$。由尺度比较及几何求和，$P(R)\le C g_R\Gamma_R^k$，取整可用相邻有界多个等大的 $M$ 幂格块覆盖。Hölder 给出最后一式。

前两式只需一访 $\int T_i\,d\nu^q_{uv}=H^q_{uv}(i)/2$。在 $Q_{C R}(x)$ 内，按到两端的最近距离 $l$ 分档，另端距离在 $t\ge l$ 档。用 (3) 付 $C b_l g_t$，$l=1$ 包含同点。两端相隔 $\asymp R$ 时 $t\asymp R$，有一端按 $f$ 平均时，对 $i$ 和平均端同时求和，一档至多付 $C l^3 (t/R)^3 b_l g_t$。两者合计均至多 $C g_R\Gamma_R$。在更远的 $t\gg R$ 档，由 (4) 第二式，每点至多付 $C b_t^2/d_R$，整档至多为 $C g_R\Gamma_t b_t/b_R$。由 $b_t/b_R$ 和 $\Gamma_t/\Gamma_S$ 各有严格正幂衰减，求和即得 (5) 前两式。

## 从固定点到共同自由点

令 $L$ 为充分大固定整数，$R_j=\lfloor s/L^j\rfloor$，$1\le j\le k$，末级至少为固定的充分大数。断言存在固定 $\lambda>0$、$0<\theta<1$ 使
$$
           \int\exp\left(-\lambda\sum_{j=1}^k D_{R_j}/\Gamma_{R_j}\right)
                                       d\nu_{x\star}\le W\theta^k . \tag{6}
$$
以下逐项给出[零场递推 (2)–(10)](../arm/fixed.md#当前图与一个环带)在该图所需的改动。$y$ 取 $\star$，$A_i=G_q(i,\star)$。$A_i$ 沿删路逐份不增。初值 $A_i(\mathbf1)=m_i$。在增广图的删路过程中，$\star$ 处也可能损失预算，所有这些状态都在 (2)–(5) 的适用范围内。

该递推里 $d_i(q),d_*(q),e_{jm}(q)$ 的差 $G_\infty-G_q$ 及 $H^\infty-H^q$ 分别改用
$$
                   G_1-G_q,\qquad H^1-H^q .
$$
这些差非负且随删路不减。每个初值为零。后面用 $f_j$ 表 $Q_{R_j}(x)$ 上均匀概率。

* **当级移腿。** 在 $R=R_j$ 的环带内，若 $E(q)$ 充分小，仍有[环带两式 (2)](../arm/fixed.md#当前图与一个环带)。在初始二点的下界上只另损 $O(g_N/g_R)$，上界由 (2) 给出。初始 $H^1_{ff}$ 与分离构形的下界只需保留在大部分的环带点，且每个好点只要求大部分分离点对。这由撤场后[保留软端占据](../arm/transfer.md#保留软端占据)得到，具体地先对全格三点下界在所有环带点及两枚普通腿上求和，丢失的总量至多是 $C(g_N/g_R)^{1/2}g_R\Gamma_R$，用全格二阶矩及逃出 $Q_N$ 的质量估计。这里实际只需对三者的平均损失很小，可把初始少数坏环带点一并删掉。对每个留下的环带点，分离点对中只损失任意小比例，足够用于[环带移腿](../arm/fixed.md#在环带里移到指定根)。其中的好行单点下界用[有限图自环](../amplitude/point.md#有限图自环)，零场图已含 $\star$，只用窗内好行和二点行平方和，(2) 仍给这些上界。好行振幅下界从 $G_q(i,f)\le\sqrt{q_i}\,G_1(i,f)$ 得到。其余 Wick 及背景交换逐字用于增广零场，局部三点上界用 (3)，含 $\star$ 的因子仍是实际的 $A_i$。因三点的分离下界只需当级总损失小，可先固定阈值，再取 $L$ 大。
* **保护后代窗。** 对 $r=R_m,\ m>j$，用 $l=\lfloor\sqrt{rR}\rfloor$ 的中间点时，[损失率证明 (5)](../arm/fixed.md#在大环带保护近端的损失率)中的局部四点和三点分别用 (4) 的两式。$|G_1(x,w)-G_1(f_m,w)|$ 按 (2) 多出 $C(g_N+W^2)$，除以 $g_l$ 后为 $O((l/s)^{q'})$，任意 $0<q'<2\Delta$。这至多是 $C(r/R)^{q'/2}$，故仍可选固定正幂 $\tau$。
* **检查费用。** [适应速率比较 (6)](../arm/fixed.md#检查条件的平均费用)只用到当前图的三类上占据，恰为 (5)。例如 $d_*$ 的增量用 $D_R$ 乘 $1-e^{-t D_S/\Gamma_S}$ 后取积分，再对前者用二阶矩，对后者的平方用 $t D_S/\Gamma_S$。幂次可统一缩小。
* **初值。** [质量递推 (7)](../arm/fixed.md#各级质量的相对递推)的 $A$ 改为 $W$。初始误差 $U_j(\mathbf1)=0$，且 $|m_{f_j}-m_x|\le C W L^{-j\eta}$，由[端角响应 (1)](holder.md#结论)，令 $\tau\le\eta$。这也是需要外场支撑在完整盒以外的地方。

于是取该递推的同一组小常数，最后固定 $L$ 充分大，(8)–(10) 的归纳给 $S_{k+1}\le W\theta^k$。对有界速率使用该文 (6) 证明中的比较，得 (6)。

## 在共同自由点停下

在 $x\to\star$ 普通路的**首次**到达 $\star$ 时停下，不读在这里的停留。此前，从 $x$ 到最后一个普通点 $a$ 的部分连同其在 $a$ 的末次停留，投影到原图恰有测度
$$
                           h_a\,d\mu_{xa,h}.
$$
事实上从 $a$ 到 $\star$ 的最后一步给 $h_a/2$，此前各步与时间密度取复单位即普通实路的两倍。此前没有削弱 $\star$，各张余图的增广零场配分正是原图相应的纵场配分。未读部分是一条增广余图的 $\star\to\star$ 路，按复单位的质量恰为一。因此对 $a$ 求和就给 $\mu_{xh,h}$，没有另乘依赖路径的权。

给定前段，设 $D'_r$ 是未读部分在 $Q_r(x)$ 的消耗。按一访及[同点二荷 (1)](../amplitude/face.md#任意外场的六个半空间与二荷上界)，
$$
              \mathbb E[D'_r\mid\text{前段}]
                 =\tfrac12\sum_{i\in Q_r(x)} H^q_{\star\star}(i)
                 \le C W^2 r^3 d_r .
$$
这里 $q$ 是前段留下的表，$q_\star=1$。故
$$
          \sum_j\mathbb E[D'_{R_j}/\Gamma_{R_j}\mid\text{前段}]
                  \le C \sum_j W^2/g_{R_j}\le C'
$$
一致有界。按 Jensen，(6) 中给定前段后，尾段的指数权至少为 $e^{-\lambda C'}$。去掉尾段给
$$
       \boxed{\qquad
          \int\exp\left(-\lambda\sum_{j=1}^k D_{R_j}/\Gamma_{R_j}\right)
                                  d\mu_{xh,h}\le C W \theta^k .
       \qquad}                                                     \tag{7}
$$
最后取 $k=\lfloor c_2\log(1/z)\rfloor$。$c_2$ 固定充分小，则 $z\Gamma_s\ge1$ 保证所用半径至少为所需的固定数，有界尺度另用总质量。在 $D_s\le z\Gamma_s$ 上，指数费用至多 $C z(s/R_k)^3\le C$，得到 (1)。这些估计也适用于任意正场强度的极限，只须保留所读的有限图内响应及时间测度。

(7) 还给多级下尾。除去质量至多 $C W e^{-c k}$ 的路径，$\sum_j D_{R_j}/\Gamma_{R_j}\ge c k$。这里读到的是同一条路的起点邻域，不能把每一次进入新盒都当成未削弱图上的指定格点。

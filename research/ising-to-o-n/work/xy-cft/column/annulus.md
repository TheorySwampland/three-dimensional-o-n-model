# 不先假设柱曲率的单根判据

**原格推导，待复核。** 三维最近邻铁磁 XY 在零场自由态的磁化率端点 $\beta_\chi$。只假设[非零全格距磁极限 W](../normalization.md)。$a_s^2,b_s^2$ 分别为全格轴距 $s$ 的一、二荷二点。U 指[有限自由环中固定剂量的纵场检验](../winding/replace.md#正场混合压强与任意多同号腿的硬端替换)，H 指[标准柱相对角曲率一致有界](../../os/vector/twist.md#把三维环带压到一个标准柱体)。

[原单根比较](../screening/single.md#单根条件)用零场点积作右端，在 W、H 下与 U 等价。下文只测方环上的一枚首入点，右端保留两个真实硬端造成的横向压低。这个改动允许在反推 U 的过程中先推出 H。

## 检验

写 $Q_n=[-n,n]^3\cap\mathbb Z^3$。取 $s\ge4,N\ge4s$，普通点集为
$$
                  \Omega=Q_N\setminus Q_s .
$$
$Q_s$ 及 $Q_N$ 外各固定于第一轴正向，分别给普通点传入内端 $v$ 和外端 $u$。每条跨界边给邻点一份等于该边强度的场。允许删弱普通边和跨外边界的边，强度在 $[0,\beta_\chi]$ 内。仅要求 $Q_{3s}$ 内完整，包含传入内端的全部边。读数使用单位圆。等价地可将外部任意振幅削弱吸收到边和场。令
$$
 h=u+v,\qquad
 K_h(i,j)=\langle Y_iY_j\rangle_h,\qquad
 F_s=\operatorname{unif}
         \left(Q_{\lfloor 5s/2\rfloor}
                    \setminus Q_{\lfloor 3s/2\rfloor}\right).
$$
$X=\cos\theta,Y=\sin\theta$。$F_s$ 是一枚预定的体窗。

用 $A(s)\ge1$ 记所有上述图和所有 $x\in\partial Q_{3s}$ 所需的最小常数，使
$$
        \boxed{\qquad
         K_h(x,v)\le A(s)\frac{K_h(x,F_s)}{a_s}.
        \qquad}                                                     \tag{1}
$$
有限 $s$ 时常数有限。左侧至多是 $m_x=K_h(x,h)\le1$，右侧核可沿完整环内一条有限格路留出下界，因总邻强和逐点场有界，且每一步的铁磁横向连接率有固定正下界。具体可用[相邻核和三角不等式](../arm/prune.md#一次删除)。

则有
$$
        \boxed{\qquad
                     \sup_s A(s)<\infty
                         \quad\Longleftrightarrow\quad\mathrm U .
        \qquad}                                                     \tag{2}
$$

## 先停在指定根

(1) 若成立，则同一式对任意 $x\in \Omega$、$|x|_\infty\ge3s$ 都成立，允许两侧同乘 $x$ 的非负端权。因从 $x$ 到 $v$ 的[真实横向路](../arm/vacuum.md#记号与抽路)必经 $\partial Q_{3s}$，在首次进入处 $y$ 立即停下，不读此次停留。将已读振幅削弱吸入边与场，仍满足检验的完整性，$y$ 处振幅为一。用 $d\alpha_h$ 记带场前缀权，不含余路质量，$p$ 为当前振幅。则
$$
 K_h(x,v)=\int K_{p,h}(y,v)\,d\alpha_h,\qquad
 K_h(x,F_s)=\int K_{p,h}(y,F_s)\,d\alpha_h .                         \tag{3}
$$
第二式同样因为整座体窗在面内。两端选择以前的步因子相同，真空配分比逐步相消，见[横路任意到达的换端](../wire/front.md#任一小窗)及[首入重拼](../erasure/entrance.md#首次进入时重拼)。$K_{p,h}$ 的边、场和读数都含当前振幅，这对 $F_s$ 和内端传入点不改变读数。对余路用 (1) 即得所说推广。没有作退场比较。

## 一次求和给 H

取 $N=4s$，不作任何削弱，记内外两固定端曲率为 $T^\circ_s$。对 (3) 所得的 (1) 按外标签 $u$ 求和。由 Ward，
$$
       T^\circ_s=K_h(u,v)
          \le \frac{A(s)}{a_s}K_h(u,F_s)
          \le \frac{A(s)}{a_s}m_{F_s}
          \le \frac{A(s)}{a_s}W_{\lfloor s/4\rfloor}.              \tag{4}
$$
$W_l$ 表 $Q_l$ 外全正的中心磁化。末步只需在每个观测点周围加一道全正壳。

若 $\mathcal T_R$ 有无界纪录 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$，取 $s=\lfloor R/32\rfloor$，则
$$
             T\le C T^\circ_s,\qquad
       W_{\lfloor s/4\rfloor}\lesssim a_s(1+T)^\theta,\quad
                                        \theta<1/2 .               \tag{5}
$$
第一式把标准柱一端按直径 $s$ 分成有界多片。[两标签分片](../../lee/series.md#串联与分片)对每片与另一整端作比较，将该片补强到以片内一点为心的 $Q_s$，整端补强到对应 $Q_{4s}$ 外，并补足原格普通边。由[相位单调性](../../lee/phase/rayleigh.md#标签相位与重定向)及硬端分隔，每项至多 $T_s^\circ$。也见[从环到标准柱](../surface/warm.md#撤掉中间场并分割一张柱面)的同类分片。第二式由[非高斯的一臂改善](../charge/soft.md#一臂与软场)在 $\lfloor s/40\rfloor$ 应用及正规变化。即使用[体积一臂](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)的 $\theta=1/2$ 也足够。

因此无界纪录将迫使
$$
      A(\lfloor R/32\rfloor)\gtrsim T^{1-\theta}.
                                                                    \tag{6}
$$
另加[单侧齐次磁化输入](projection.md#用有限场改善单臂)，由同文 (6) 在半径 $\asymp s$ 用 $j=\lfloor R/T^{1/3}\rfloor$，得任意 $\epsilon>0$ 下
$$
       A(\lfloor R/32\rfloor)
                      \gtrsim_\epsilon T^{1-\Delta/3-\epsilon}.
$$
这两项下界只需 (1) 覆盖一个更小的类。即 $N=4s$，普通边只因 $\partial Q_{3s}$ 首达之前的顶点振幅而削弱，外场作相应改变。事实上只须在原来无削弱的完整环中按 $\mu_{uv,h}/T_s^\circ$ 取样，在达到 $\partial Q_{3s}$ 的一刻，(1) 对某个不消失的概率部分成立。因为 (3) 中分母的积分可直接用全量，而分子只需这部分。若有一致常数，即得 H。

## 去掉外端给原单根比较

用 (1) 于[原单根问题](../screening/single.md#单根条件)的任一有限图。把它嵌入充分大的 $Q_N$，补入的边取零，外端完全隔断。内端硬钉后，$Q_s$ 不再是普通点，所留图正是本页的一份检验图。对 $|x|_\infty>3s$，有
$$
          m_{Q_s}(x)=K_v(x,v)
              \le A(s)K_v(x,F_s)/a_s
              \le C A(s)G(x,\operatorname{unif}(Q_{3s}))/a_s .
$$
最后先撤纵场，再补回 $Q_s$ 及其邻边，$G$ 是原图零场点积。用 $F_s$ 的密度上界及核非负即可。若 $x$ 另带实际振幅，同乘两边。因而原比较常数 $M_1(s)\le C A(s)$。有界半径可直接依该文的有限半径说明。$\sup A<\infty$ 已由上节给 H，再用[原单根等价](../screening/single.md#单根条件) (3) 得 U。

## 从 U 返回真实正场

此方向先由 U 取得 H。U 先给 [H](../surface/warm.md#一次足够小的正场压强给标准柱曲率)，再给[零场普通桥的命中常数](../screening/layer.md#条件和结论) $\sup_r\Lambda_L(r)<\infty$，这里 $L$ 固定充分大。

以半径 $r=\lfloor c s\rfloor$ 的格盒 $B$ 覆盖 $\partial Q_{2s}$，$c>0$ 充分小且固定。共 $O_c(1)$ 座，所需的全部固定倍邻域均在无场完整环内，$Q=10B$ 为同心十倍盒，$f_B$ 为其均匀概率，支于 $F_s$ 的支撑内。令 $l$ 是 $Q$ 的边长，$\Gamma_l=l^3 b_l$。取 $s$ 足够大。从 $x$ 到 $v$ 的横向实际路全部穿过这张面。按[保护后的命中式 (5)](../screening/layer.md#只在受保护的零场图用命中比较)及[实际全场一访 (7)](../wire/field.md#任意弱腿到实际全场)，
$$
 \begin{aligned}
   \mu_{xv,h}\{\gamma\cap B\ne\varnothing\}
     &\le C\Lambda_L(r)\Gamma_l^{-1}\int T_Q\,d\mu_{xv,h}\\
     &\le C\Lambda_L(r)\Gamma_l^{-1}\int T_Q\,d\mu_{xh,h}\\
     &\le C\Lambda_L(r)\frac{m_{f_B}}{a_l^2}K_h(x,f_B).
 \end{aligned}                                                       \tag{7}
$$
$T_Q$ 是路的实际时间。首式只需两枚指定端在保护盒外。所引证明先抽所有场路，在它们避开保护盒时对每一份余图用零场命中界，故端 $x$ 不必属于场。次式只扩大全场终点的取法，背景始终是 $h$。两次保护均由 H 和局部完整无场保证，见[保护条件](../wire/field.md#曲率假设的范围)。

H 给 $m_{f_B}\lesssim a_s$，且 $a_l\asymp_c a_s$。对 (7) 求和，用 $\sum_B f_B\le C_c F_s$，得到 (1) 且 $A(s)\lesssim 1+\Lambda_L(\lfloor c s\rfloor)$。这证明 (2)。

本判据需要固定比例的中层核在同一份带场图中控制一根指定的内端响应。把右边提前改成零场核会使 (4) 的 Ward 求和失去磁化上界。现有论证尚未在 W 下证明 (1) 的一致常数。

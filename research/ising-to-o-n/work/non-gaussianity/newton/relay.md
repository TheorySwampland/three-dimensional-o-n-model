# 跨越普通磁尺度的损失只按实际振幅下降计费

**研究推导，待复核。** 在[固定远腿的有向传递](directed.md)中，用同一枚远窗贯穿所有尺度。结果之一是不必假设 W，在磁盒和的上指数等于二时，二荷时间的上指数也等于二。若假设 W，则有只用内端宽二荷纪录和外端普通磁比较的区间估计。

## 结论

三维最近邻零场铁磁单位球面模型，固定整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。写 $z=s^1+\mathrm i s^2$，
$$
 \begin{gathered}
    G(i,j)=\langle z_i\bar z_j\rangle,\quad g_R=G(0,R e_1),
    \quad X_R=\sum_{i\in Q_R}G(0,i),\quad a_R=X_R/R^3,\\
    b_R^2=\langle z_0^2\bar z_{R e_1}^{\,2}\rangle,\quad
               q_R=b_R/g_R,\quad k_R=\kappa(1/R)\asymp X_R/R^2 .
 \end{gathered}
$$
$k_R$ 是[递减频谱量](slice.md#判据)，此处仅需可比性、递减及该页的小下降判据。固定 $3/2<\rho<3$，$C_0,C_1<\infty$。二进半径 $1\le r\le s$ 满足
$$
        b_h\le C_1(r/h)^\rho b_r\quad(1\le h\le r),\qquad
                                 a_s\le C_0 g_s .
$$
则对每个 $\epsilon>0$ 存在有限 $C_\epsilon$ 使
$$
 \boxed{\qquad
           \frac{q_s}{q_r}\gtrsim_\epsilon
                 (r/s)^\epsilon (k_s/k_r)^{C_\epsilon} .
       \qquad}                                                      \tag{1}
$$
若假设 W，即自身方差定标的所有子列极限的磁四点都满足 Wick 式，则可将振幅比的幂降至一，
$$
 \boxed{\qquad
       \frac{q_s}{q_r}\gtrsim_\epsilon (r/s)^\epsilon k_s/k_r,
       \qquad
       \frac{b_s}{b_r}\gtrsim_\epsilon (s/r)^{1-\epsilon}
                                               (g_s/g_r)^2 .
       \qquad}                                                      \tag{2}
$$
两式等价，因为内端的[普通增长](../twoplane/regular.md)和外端假设分别给 $k_r\asymp r g_r,\ k_s\asymp s g_s$。所有常数只依赖固定参数、模型和 $\epsilon$。例如取 $0<\epsilon<1$，(2) 已在 W 下去掉[一次转移截断](truncation.md)中的内端代价，并留下距离增益。

特别对
$$
       x=\limsup_R\log_R X_R,\qquad
       p=\limsup_R\log_R(R^3 b_R)
$$
有不要求 W 的推论
$$
                      \boxed{\quad x=2\ \Longrightarrow\ p=2 .\quad} \tag{3}
$$
这加强了[初图算子的下界](limit.md)。它还不排除 $p\le x<2$。

## 厚壳起步也可走长步

记 $A,P_R,D_R,W$ 为[有向传递](directed.md#同一张表上的传递)的记号，$W$ 在该页指位于 $10s e_2$ 附近的概率窗。固定终点以后不再改变这个窗。下文称 $a_R\le C_* g_R$ 为普通磁条件，$C_*$ 预先取到覆盖两个端点和所取中间节点。

在第一步 $r\to R$，$D_r$ 可以改成该页[厚壳起步](directed.md#任意内端厚壳的起步)的 $S_r$。为允许此处尚无小亏损，说明只要 $m=\log_2(R/r)$ 大于固定常数，则任意 $|E'|\ge |D_R|/2$ 有
$$
           P_R(E')\gtrsim 2^{-2m}q_r.                               \tag{4}
$$
给定 $i\in S_r$，四标签三角给
$$
  A(i,f_{R,E'})
   \ge\frac1{|D_R|}\sum_{j\in E'}
      \left(\sqrt{G(i,j)}-
            \sqrt{G(0,j)}\sqrt{G(i,W)/G(0,W)}\right)^2 .
$$
右端以 $c (r/R)^2g_R$ 为下界，一致于 $i,E'$。证明不需要限制 $i$ 的方向。若无此界，取 $R/r\to\infty$、右端除以该单位趋零的列。可取 $i/r\to v\ne0$，且沿子列 $G(0,\lfloor R y\rfloor)/g_R$ 在穿孔空间的紧集上连同定标一阶格差收敛到径向实解析核 $G_*$ 和它的导数。这用[分离格差](../continuation/visits/lattice.md#分离处的格点差分)与[极限的空间旋转](../../continuity/endpoint.md#方差单位和场)，所需 $a_R\asymp g_R$ 由普通磁条件保证。这里只看离开原点的密度，允许协方差在原点有质量。由普通轴值固定倍率比较，$G_*>0$，$G_*(e_1)=1$，且由[轴向尺度比较](../../continuity/prediction.md#逐点的尺度比较)在无穷远趋零。

$\omega=(G(i,W)/G(0,W)-1)R/r$ 一致有界，由距外窗正比 $s$ 的一阶格差得到。取 $\omega\to\omega_*$。在 $D_R/R$ 上先将根号差乘根号和，再用格差收敛，则
$$
    \frac{R}{r g_R}
        \left(G(i,j)-G(0,j)G(i,W)/G(0,W)\right)
         =-v\cdot\nabla G_*(j/R)-\omega_*G_*(j/R)+o(1).
$$
右边主项的零集不可能有正体积。否则解析性给全穿孔空间恒等，取正反点可知 $\omega_*=0$，径向性又使核为常数。用格点计数逼近体积，平方在任意至少半数格点上平均有统一正底，与所取列矛盾。代回[约分式 (4)](directed.md#用有向反平均值约分)，用 $P_r(S_r)\gtrsim q_r$ 得 (4)。有界 $r$ 也可直接从一枚固定非零轴点 $i$ 起步，因[弱腿下界 (6)](../reconnect/product.md#任意两尺度的二荷下界)给 $A(0,i)\gtrsim G(0,i)^{-1}\langle z_0^2\bar z_i^2\rangle>0$，只需固定常数。若 $s/r$ 有界，(1)、(2) 均由内端固定倍率比较即得。

## 选步

下文对数取底二。记 $i=\log_2 r,\ n=\log_2 s,\ L=n-i$。取固定整数 $m_0$ 充分大，使[长步 (1)](directed.md#同一张表上的传递)和起步 (4) 对步长至少 $m_0$ 均可用。选 $M\ge4m_0$。给任一张含两端点、且各点均满足普通磁条件的指标表。只须处理 $L>M$。

从当前指标 $j$ 走向表中下一点时，只考虑离 $j$ 至少 $m_0$、且到 $n$ 或等于零或至少 $m_0$ 的后继。在可走的步长不超过 $M$ 时，取其中最大的步长。若都超过 $M$，取最小步长。相邻两步的长度和大于 $M$，故步数 $J\le 2L/M+2$。每步长度记 $m$。把以下各步按长步收费，其余用短步。

* 第一步。
* $m>M$ 的步。
* 末点处 (5) 型[磁亏损](directed.md#短步只需一枚真点)大于该页 $\epsilon_M$ 的步。

记收费长步的长度和为 $T$。从末点的整个小盒开始，倒序使用长步与短步。每一步给出前一处至少半数的子集，故可以继续倒推。首步使用 (4)，末端有[反射上界 (3)](directed.md#末端反射)。得到
$$
              \log_2(q_r/q_s)\le 2T+C_*' J+C .                     \tag{5}
$$
这里 $C_*'$ 可依赖普通磁条件的常数及几何参数，与 $M,n,i$ 无关。$\epsilon_M$ 可以很小，不影响 $C_*'$。

## 无需 W 的预算

由[轴向平坦判据](slice.md#判据)，可先固定 $C_*$，再对每个 $M$ 取 $\tau_M>0$ 充分小、$j_M$ 充分大，使
$$
       j\ge j_M,\qquad
       \log_2(k_{2^{j-1}}/k_{2^j})\le \tau_M
$$
蕴含该处普通磁条件和所需 $d_{2^j}\le\epsilon_M$。这里左边的阈值 $\tau_M$ 只用于频谱下降，右边的 $d_{2^j}$ 是 (5) 型磁亏损。确实若下降趋零则相对二点收敛到牛顿核，故普通磁比较常数可先取定。该判据处理各有限分量的矩输入时采用 [Qiu 注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31) 与 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2) 在非负块权二次倾斜后的单轴符号。此处需要的是相对频谱平坦所给的自身方差单位亏损，无须 [D’Ambrosio 定理 1.4](https://hexagonmath.org/pdf/2612.07484v1#page=3) 另设的 $R^{-5}$ 盒方差正极限或其选态条件。

把所有满足上面条件的内部指标列入表。未入表的总数
$$
                    B\le j_M+\tau_M^{-1}\log_2(k_r/k_s).
$$
每步 $m>M$ 的内部位置除两头各至多 $m_0$ 个外都未入表，因为选择的是最早的可走后继。其余按长步收费的步，至多有首末两步，长度各至多 $M$。因此 $T\le B+2m_0J+2M$。在 (5) 中先按 $\epsilon$ 取 $M$ 充分大，得 (1)。

当 $x=2$，取任意 $0<\alpha<2$，在 $X_s/s^\alpha$ 的二进历史纪录可取 $X_s=s^{2-o(1)}$。的确从一列达到上指数的半径向前取最大值即可。由 $X_s\ge2^\alpha X_{s/2}$ 知 $g_{s/2}\gtrsim_\alpha a_s$，再用 $g_{s/4}\lesssim a_s$ 及轴向对数凸性得 $g_s\gtrsim_\alpha a_s$。在 (1) 取 $r=1$，$k_s=s^{-o(1)}$，故 $q_s\gtrsim_\epsilon s^{-\epsilon-o(1)}$。由于 $s^3g_s\asymp X_s$ 且 $p\le x$，得到 (3)。

## W 下的预算

在 W 下所有充分晚的 $R$ 都有固定窗亏损 $d_R\le\epsilon_M$，由任意序列的场紧性、矩收敛和方差正底即知。固定小常数 $0<\alpha<1$，只把 $[i,n]$ 上 $2^{-\alpha j} X_{2^j}$ 相对 $i$ 以来的向上纪录加入表，另加 $n$。每个内部点均有普通磁条件，由上一节的半壳论证即可，$C_*$ 可依赖 $\alpha$。对任一步 $j\to j+m$，
$$
 \log_2\frac{X_{2^{j+m}}}{X_{2^j}}\le
    \begin{cases}
       \alpha m+C_1'& (m>M),\\
       2m+C_2' & (m\le M).
    \end{cases}
$$
第二行只用 $X_R\asymp R^2 k_R$。第一行在去掉首尾各 $m_0$ 个指标后，中间没有纪录。故期间的 $2^{-\alpha l}X_{2^l}$ 由 $j$ 至 $j+m_0$ 的最大值控制。两端固定步数的外推用第二行，故 $C_1'$ 与 $M$ 无关。第一步与不满足亏损门槛的早期短步按长步收费时，其长度和至多为只依赖 $M,\alpha$ 的常数。因此
$$
    (2-\alpha)T
       \le 2L-\log_2(X_s/X_r)+C_\alpha J+C_{\alpha,M}
       \le \log_2(k_r/k_s)+C'_\alpha J+C'_{\alpha,M}.
$$
代入 (5)。因 $X_s\ge X_r$，有 $0\le\log_2(k_r/k_s)\le2L+C$。先令 $\alpha$ 充分小，使 $2/(2-\alpha)$ 超出一的代价至多为 $\epsilon L/2+O(1)$，再令 $M$ 充分大，得 (2)。

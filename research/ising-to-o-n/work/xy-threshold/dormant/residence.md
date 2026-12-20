# 单臂驻留时间把荷二盒和压回共访量

三维最近邻零场铁磁 XY，取自由立方盒热力学极限，固定
$\beta_\chi\le\beta\le\beta_m$。写 $z_x=e^{{\rm i}\theta_x}$，
$U_x=\cos(2\theta_x)$，距离取最大范数。沿用[两壳检测](hardy.md)的记号
$$
 \begin{gathered}
   G(x)=\langle z_x\bar z_0\rangle,\quad
   K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
   A(x)=a_{2x-0}=\lim_{|b|\to\infty}
            \langle z_x^2\bar z_0\bar z_b\rangle/G(b),\\
   Y_R=\sum_{Q_R}K,\qquad V_R=1+\sum_{Q_R} A^2,\qquad
   g(r)=G(r e_1),\quad k(r)=K(r e_1),\quad r_i=2^i,\\
   w_i=r_i^3 k(r_i),\qquad
   M_i=\max_{0\le j\le i}2^{-\tau(i-j)}\sqrt{w_j}
                       \qquad (0<\tau<1/2).
 \end{gathered}
$$
这里 $A$ 是普通无限单臂的一访概率。以下为研究推导，待复核。

## 结论

全闭温带都满足
$$
                \boxed{\qquad Y_R\asymp V_R\longrightarrow\infty .\qquad}       \tag{1}
$$
因而[二值检测和直线报告](hardy.md#结论)不需要任何额外的增长条件。尤其允许报告强度随距离降至 $c/\sqrt{Y_{1+|x|}}$。真空与两种单源的单轴二值报告在任意内窗之外仍两两互奇。无向直线报告即使最后只留共同正交变换下的轨道，远端一荷的归一化变差仍无界。

有以下更局部的结论。给定 $D\ge1$，称 $i$ 合格若 $M_i\le D\sqrt{w_i}$。对任意固定 $0<c<C<\infty$，
$$
   \boxed{\qquad
     A(x)\asymp\sqrt{K(x)}\asymp\sqrt{k(r_i)}
                \qquad (c r_i\le |x|\le C r_i,\ i\text{ 合格}).
   \qquad}                                                           \tag{2}
$$
对任意两个合格指标 $i\le j$，
$$
      \boxed{\qquad
          \frac{\sqrt{k(r_j)}}{g(r_j)}
             \ \le\ C_D\frac{\sqrt{k(r_i)}}{g(r_i)} .
      \qquad}                                                        \tag{3}
$$
常数可依赖固定温度、$\tau,D$ 和所用的固定倍数。没有要求相邻合格指标间距有界。

## 从完整单臂留下的真空读取奇矩

记 $\eta$ 为[第一色单源振幅律](axis.md)，根在 $o=0$。从 $o$ 出发走带时间的普通无限臂，$T_x$ 为全程在 $x$ 的实际时间，$p_x=\sqrt{1-T_x}$。给定臂后另取一份边强 $\beta p_xp_y$ 的自由真空，角为 $\theta'_x$，写 $U'_x=\cos(2\theta'_x)$，$K^p_{xy}$ 为相应荷二二点。在 $\eta$ 下有联合分布等式
$$
                      (U_x)_x\ \stackrel{\rm law}=\ (T_x+p_x^2 U'_x)_x .
                                                                         \tag{4}
$$
事实上先固定有限图和两端 $o,b$。在第一色实配对展开中读完整开链，包括终点的最后一份时间。与[前段读第二色振幅](axis.md#沿第一色臂读取第二色振幅)相同，任意一组插入的 $(\sin\theta_x)^{2m_x}$ 都不碰链的配对，时间积分在剩余圆周矩前恰留下各 $p_x^{2m_x}$。走完整链已无剩余外腿，故剩余角服从真空，$1-2p_x^2\sin^2\theta'_x=T_x+p_x^2 U'_x$。固定两端先送体积、再送 $b$ 远去，按[迟到返回与完整时钟](../../os/vector/suffix.md#时间密度)联合极限中的 $p$ 正是实际剩余半径。该温带自由态与偶周期态相同，给定臂的剩余态由[确定的非均匀削弱](../remaining.md#确定的不均匀削弱)辨认为上述真空。也可只对固定有限组 $U$ 取矩的极限。

剩余真空的奇数次联合矩全零，由共同转角 $\pi/2$ 即得。其二次矩为 $K^p_{xy}/2$，介于零与 $K(x-y)/2$ 之间。因此
$$
 \begin{aligned}
     \mathbb E T_x &=\eta U_x=A(x)/2,\\
     \mathbb E T_xT_y
       &\ge \eta(U_x U_y)-K(x-y)/2,\\
     \mathbb E T_x T_y T_z
       &\le \eta(U_x U_y U_z)
         =\tfrac18\sum_{\rm cyc} a_{2x+2y-2z-o}.
 \end{aligned}                                                        \tag{5}
$$
末行的不等式来自展开后另有三项
$\mathbb E[T_x p_y^2 p_z^2 K^p_{yz}]/2$ 及其轮换。等式在
$2\langle X_o X_b U_x U_y U_z\rangle/G(b)$ 中直接按总荷筛选，$X_v=\cos\theta_v$，两根普通腿必须同号。注意第二行给二次矩的**下界**，第三行给三次矩的**上界**。

## 厚壳总时间的三次矩

记 $S_i=\{x:c r_i\le |x|\le C r_i\}$，固定 $0<c<C$。下证不要求合格性的
$$
       \mathbb E\left(\sum_{x\in S_i} T_x\right)^3
                      \le C' r_i^{9/2} M_i^3 .                         \tag{6}
$$
取 $R=r_i$。对 $S_i$ 中直径至多 $\min(c,1)R/8$、互距至少 $l=2^j\ge1$ 的三点，由[三标记交换 (7)](../../large-charge/threemark.md#三个局部标记与一根远腿)送远端得
$$
 a_{2x+2y-2z-o}
 \le C' k(\lfloor l/8\rfloor)
       \left[\sqrt{k(\lfloor l/8\rfloor)}
                      +\max_{u\ne v} A(u-v)\right] ,
$$
其中 $v$ 为标记，$u$ 为根或另一标记。该交换只需用 $G(u-b)\le C'G(b)$ 估计含远端的二点，对固定三点可用固定平移极限。也可沿 $b=2^n e_1$ 且 $2^{5n/2}g(2^n)$ 创历史纪录的子列送走，保证原文的盒和假设，见[两壳检测 (2)](hardy.md#取有足够信号的尺度)。

由该文 (2) 的近腿上界 $A(l e_1)\le C'l^{-3/2}M_j$，及位置比较、$M_j\le(R/l)^\tau M_i$，式 (5) 给
$$
          \mathbb E T_x T_y T_z
             \le C'l^{-9/2}(R/l)^{3\tau} M_i^3 .                      \tag{7}
$$
$k(\lfloor l/8\rfloor)$ 的固定倍率由 $M_j$ 同样控制，最小几层用 $k(1)>0$。近腿上界对整个闭温带的适用性见[温区估计 (4)](budget.md#所有内壳同时付费)。

现在对非负的 $T_x$ 用[三标记递推](../../large-charge/nearleg.md#保留混合链的总质量)。具体取 $0<\epsilon<3/2-3\tau$，足够大的固定二次幂 $L$。对边长 $d=L^h\le\min(c,1)R/8$ 的嵌套半开格子 $B$，记 $T(B)=\sum_{x\in B\cap S_i}T_x$，
$F(d)=\sum_B\mathbb E T(B)^3$。在 $T(B)>0$ 时独立按 $T_x/T(B)$ 抽三点，若互距均至少 $l=d/L$ 的概率小于一半，则有直接子格质量至少为 $T(B)/162$，因为距抽中点小于 $l$ 的集合至多接触 $27$ 个子格。否则合格三元组的乘积和至少为 $T(B)^3/2$。于是由 (7)
$$
 F(d)\le 162^3 F(d/L)+C_L R^3 d^{3/2}(R/d)^{3\tau}M_i^3
                      \qquad(d\ge L).
$$
取 $162^3\le L^\epsilon$，底层 $F(1)\le C'R^3$ 且 $M_i\ge R^{-\tau}\sqrt{k(1)}$。迭代到所许最大边长，放大因子至多 $(R/d)^\epsilon$，几何求和给 $C'R^{9/2}M_i^3$。最上层只需固定个格子，再用幂平均即得 (6)。

## 远近两壳强迫二次矩

在合格的 $i$ 上，任意固定倍数内 $K(x)\asymp k(r_i)$ 且 $G(x)\asymp g(r_i)$。事实上 $M_i$ 控制 $k$ 往小距离的每个固定倍数，$k$ 的轴向对数凸性把比较传到任意固定较大距离。随后由[横向辅助点 (9)](../../large-charge/pointmirror.md#利用两个横向辅助点控制荷比)即可从 $K$ 的比较得到 $G$ 的比较，与[两壳检测 (4)](hardy.md#被选尺度的局部比较)相同。近腿上界和位置比较给 $A(x)\lesssim\sqrt{k(r_i)}$，尚需反向。

以下写 $G_x=G(x)$，$G_{xy}=G(x-y)$，$A,K$ 同理，$H_{yo}(x)=\langle z_x^2\bar z_y\bar z_o\rangle$。由[六点交换及普通四点下界](hardy.md#保留两壳间的主项)和[二次谐波矩 (3)](signal.md#单源振幅的二点核)，
$$
 \begin{aligned}
    4\eta(U_xU_y)&=a_{o+2y-2x}+a_{o+2x-2y}\ge a_{o+2y-2x},\\
    G_{xy}a_{o+2y-2x}
          &\ge K_{xy}(G_x-G_y)-A_{xy}H_{yo}(x).
 \end{aligned}                                                        \tag{8}
$$

给定任意常数 $h\ge1$，取 $R=r_i$，
$$
  E=\{x:2hR\le |x|\le3hR\},\qquad
  F=\{y:BhR\le |y|\le 2BhR\}.
$$
按[预测的逐点比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，可固定 $B$ 足够大，使 $E\times F$ 上
$G_x\ge 8G_{xy}+2G_y$，因为 $G_x\ge g(\lceil9hR\rceil)$。
由[逐腿反射 (1)](../../large-charge/pointmirror.md)和合格性，
$$
   \frac{H_{yo}(x)}{G_{xy}}\lesssim\sqrt{k(R)},\qquad
   A_{xy}\le a_*=A(\lceil hR\rceil e_1).
$$
于是 (5)、(8) 给
$$
       \mathbb E T_x T_y
           \ge c_1 k(R)-C_1 a_*\sqrt{k(R)}.                           \tag{9}
$$
若 $a_*\ge c_1\sqrt{k(R)}/(2C_1)$ 已得所需。否则令 $Z=\sum_{E\cup F}T_x$，则
$$
 \mathbb E Z^2\gtrsim R^6 k(R),\qquad
 \mathbb E Z\lesssim R^3 a_*,\qquad
 \mathbb E Z^3\lesssim R^9 k(R)^{3/2},
$$
分别由 (9)、(5)、(6) 得到。代入
$(\mathbb E Z^2)^2\le\mathbb E Z\,\mathbb E Z^3$，仍给 $a_*\gtrsim\sqrt{k(R)}$。把 $h$ 取到大于 $3C$，由同侧位置比较得到 (2) 的全部下界。

## 任意两个合格尺度的比值

令 $R=r_i,\ S=r_j$，$i\le j$ 均合格，取
$2R\le |x|\le 3R$ 和 $BS\le |y|\le 2BS$，$B$ 为上述固定常数。两个厚壳上 (6) 给总时间的二阶范数上界分别为 $C R^3\sqrt{k(R)}$ 和 $C S^3\sqrt{k(S)}$。所以对均匀选取的 $x,y$ 平均，
$$
     \mathop{\rm Avg}_{x,y}\eta(U_xU_y)
        \ \le\ \mathop{\rm Avg}_{x,y}
              \big[\mathbb E T_xT_y+K_{xy}/2\big]
        \ \lesssim\ \sqrt{k(R)k(S)}.                                \tag{10}
$$
这里是对实际总时间用 Cauchy–Schwarz。若直接对两壳自旋和作该估计，通常会留下两个累积的 $Y$。

另一方面由[两壳近腿上界 (6)](hardy.md#被选尺度的局部比较)，
$H_{yo}(x)\lesssim\sqrt{k(R)}g(S)$。该处关于 $K,G$ 的尺度比较及 $M$ 的控制在这里已具备，亦可由 (2) 直接核对其选取条件中 $M_i\lesssim r_i^{3/2}A(r_i e_1)$ 和 $M_j$ 的对应式。该近腿估计本身没有用对 $A$ 的幂次下界。故 (8) 给每对
$$
    4\eta(U_xU_y)\ \ge\
          c\, k(S)\frac{g(R)}{g(S)}-C\sqrt{k(R)k(S)}.
$$
与 (10) 比较即证 (3)。

## 盒和与检测

以 $\alpha_i=r_i^{3/2}A(r_i e_1)$ 表示一访读数。由壳比较和近腿上界，
$$
      V_{r_n}\asymp 1+\sum_{i\le n}\alpha_i^2
          \lesssim 1+\sum_{i\le n} M_i^2
          \lesssim 1+\sum_{i\le n}w_i\asymp Y_{r_n}.
$$
在不合格指标上，$w_i<D^{-2}M_i^2$。把 $M_i^2$ 的最大值放大为和，取 $D$ 足够大，这些 $w_i$ 的总和不超过全部 $w_i$ 的一半，对每个截止 $n$ 成立。余下各项由 (2) 控制为 $C_D\alpha_i^2$。即得反向，非二进半径用单调性和 $Y_{2R}\lesssim Y_R$。由[普通臂的平方和](../../embedding/association/arm-square.md)有 $V_R\to\infty$。这就证明了 (1)，代入[两壳检测](hardy.md)得报告结论。

这里还可把可用的报告强度放宽。设 $L:[1,\infty)\to[1,\infty)$ 不减、$L(2v)\le C L(v)$，且
$$
                  \int_1^\infty \frac{dv}{v L(v)}=\infty .
$$
二值报告的条件均值系数或无向直线报告的密度系数只要至少为
$c/[Y_{1+|x|} L(Y_{1+|x|})]^{1/2}$ 即可。例如可取 $L(v)=\log(2+v)$。事实上合格指标中去掉 $A(r_i e_1)<r_i^{-7/4}$ 的项只损失有限的 $\alpha_i^2$ 总和。对剩余指标的 $\alpha_i^2$ 部分和加一记为 $P_n$。已有 $P_n\asymp Y_{r_n}$，故 $P_n/P_{n-1}$ 一致有界。于是
$$
   \sum_{i\ge1}\frac{P_i-P_{i-1}}{Y_{r_i}L(Y_{r_i})}
                 \ \gtrsim\ \int_{P_0}^{\infty}\frac{dv}{vL(v)} .
$$
这就是[检测器最后的级数条件](hardy.md#完成检测)。

以上估计仍然用同一条内部轴或同一个方向参照。它们没有把这种报告从[弱的逐边径向通道](equivalence.md)中构造出来，也没有判定中间温区是否为空。

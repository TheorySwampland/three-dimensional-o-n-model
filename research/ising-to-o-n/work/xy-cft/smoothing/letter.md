# 跨窗切口只需面积阶的第一谐波回答

**研究推导，待复核。** 取[双切自由环的匹配实验](report.md#匹配检验)及[齐次随机表](../separated/palm.md#一枚根及局部速度)。给定真实 Laplace 型报告后，一张原格薄面不再分隔，因为有横跨薄面的磁窗。以下在每个切口只增加两张相邻格层的第一谐波二值问询，再加严格低于面积阶的同类问询，得到总变差趋零的近似分隔。两道切口的全部检验只用给定原始报告和两份前缀以后，两个**单点自旋分量**的条件协方差。无任意侧表、最坏外角或高次谐波。

## 匹配表与量级

以磁格距 $a$ 为单位前的物理坐标工作，磁场读数用
$$
       \Phi_a(f)=z_a a^3\sum_x f(ax)s_x,\qquad
              s_x=(\cos\theta_x,\sin\theta_x).
$$
取全格自由态在 $\beta_\chi$ 的一个非零收敛列，二点无接触且为幂律，$1/2<\Delta<1$。则
$$
                           a z_a\longrightarrow0.                   \tag{1}
$$
事实上写 $L=\lfloor1/a\rfloor$，$X_m=\sum_{|x|_\infty\le m}E(s_x\cdot s_0)$。由[磁单位换算](../normalization.md#只需要哪一种唯一性)及二点位移测度收敛，$z_a^{-2}\asymp a^3 X_L$ 且 $X_{\lfloor tL\rfloor}/X_L\to t^{3-2\Delta}$，每个固定 $t>0$ 成立。用[自由态下界 (2)](../../infrared/scale.md#结论与临界点)，得 $\liminf X_L/L\ge c t^{2\Delta-2}$，送 $t\downarrow0$ 即得 (1)。没有使用全格距正则变化。

固定 $s>0,A\ge128$，在有限自由环 $Q_{4As}\setminus Q_{s/2}$ 上取原格 XY。端状态 $P,Q$ 是 $[s,2s]$ 及 $[As,2As]$ 间的完整立方格环。$D$ 为格心及宽度的观测设计，$Y$ 为 $J_s$ 中的全部真实报告。每份有
$$
           Y_j=\sum_x c_{jx}s_x+\xi_j,\qquad
               p(\xi)\propto e^{-\sqrt{1+|\xi|^2}} .
$$
系数依设计而定，支撑半径至多 $Cr$，$r$ 为本次报告尺度。固定 $s,r$ 后送 $a\downarrow0$，单窗 $\sum_x|c_{jx}|\le C_r z_a$。噪声相互独立。$D$ 可以是确定的表，也可以是[匹配检验](report.md#匹配检验)所用 Poisson 表。后一情形给定 $D$ 后再作全部构造，最后取平均。对任一对记录 $E,F$，记
$$
   d(E,F\mid Y,D)=E\big\|\mathcal L(E,F\mid Y,D)
          -\mathcal L(E\mid Y,D)\otimes\mathcal L(F\mid Y,D)\big\|_{\rm TV},
$$
总变差取事件概率之差的上确界。需要控制的是 $b_s^\circ=d(P,Q\mid Y,D)$。

## 两道附加问询

在两端之间选两道立方格切口，例如半径 $4s,8s$ 处，均切断相邻格层间的键。要求两端、两道切口的各间距远大于窗宽，$s/r$ 充分大即可。每次问询一枚指定点、指定实分量的二值回答
$$
        \Pr(\sigma=\pm1\mid s_x)=\tfrac12(1\pm\alpha s_x^k),
                 \qquad k=1,2,\qquad 0<\alpha<1.                    \tag{2}
$$
$\alpha$ 固定。给定全部自旋和问询计划，所有回答相互独立，与原始报告噪声也独立。两个切口计划相互独立，给定设计后都独立于自旋和原始报告。

* 对每条跨边、每一实分量，取均值 $2\beta_\chi/\alpha^2$ 的独立 Poisson 次数。每次在两端各问一次同一分量。即[同坐标消边](../exit/collision.md#一次只问一个实坐标)的原始问询。
* 对横跨切口的每个磁窗 $j$，令 $L_j=\sum_{x\text{ 在内侧}}c_{jx}s_x$ 为其内半信号，$d_j$ 为这些系数的绝对值之和。取 $m_a=\lceil z_a/a\rceil$ 个独立样点，按 $|c_{jx}|/d_j$ 抽取，允许重复。每个样点问两分量各一次。$d_j=0$ 时略过。令
$$
       \widehat L_j^k=\frac{d_j}{m_a\alpha}
         \sum_{\ell=1}^{m_a}\operatorname{sgn}(c_{j x_\ell})\sigma_{\ell,k}.
$$

两份记录 $U,V$ 各自保留本切口的全部计划和回答。跨边问询期望数是 $O_s(a^{-2})$，每个跨窗的补充问询数由 (1) 为 $o(a^{-2})$。若全格距已正规变化，也可取 $m_a=\lceil a^{-2\Delta-\epsilon}\rceil$，$0<\epsilon<2-2\Delta$。对任一固定 $s,r$，两类合在一起的期望次数仍是面积阶。超出足够大常数倍面积的试验可以停下，例外概率在先送格距的次序下趋零。

## 近似切口

有原格不等式
$$
 \boxed{\quad
  b_s^\circ\le d(U,V\mid Y,D)+
      \frac{C_\alpha}{\sqrt{m_a}}E_D\left(\sum_{j\text{ 跨窗}} d_j^2\right)^{1/2}.
       \quad}                                                       \tag{3}
$$
第二项在固定检测环、固定 $r$ 下由 (1) 趋零。这里 $E_D$ 只对原表的几何取平均。整个 $U,V$ 只用切口周围宽度 $O(r)$ 的自旋，因此 $d(U,V\mid Y,D)$ 本身至多为这两条厚带完整原格自旋之间的平均条件总变差。

**证明。** 给定自旋，$\widehat L_j$ 无偏，均方误差至多 $2d_j^2/(m_a\alpha^2)$。构造辅助联合律，先照原样取自旋、问询计划和全部回答，再生成报告，但在每个跨窗中将 $L_j$ 换成 $\widehat L_j$。两道切口没有共同跨窗。噪声势 $\sqrt{1+|\xi|^2}$ 的 Hessian 算子范数至多一，一阶导数的均值为零，所以平移 $v$ 所需的相对熵至多 $|v|^2/2$。给定自旋及问询后加总各窗，再用 Pinsker，两份完整联合律的总变差至多为 (3) 第二项的常数倍。此比较没有按最坏的报告值取上界。

在辅助律中，把每道切口的跨边问询只保留每条边、每分量两端同为正或同为负的两个次数，**不保留尝试总数**。跨窗的补充问询则完整保留。记降级后两份记录为 $U',V'$。由 Poisson 分类，成功次数的两个均值为
$$
       \frac{\beta_\chi}{2\alpha^2}
                    (1\pm\alpha s_x^k)(1\pm\alpha s_y^k).
$$
指数项逐边消去全部跨边，幂次项各只含一端。跨窗补充问询只看内侧，给定其数值后该跨窗的报告似然只看外侧。因此给定 $Y,D$ 后，辅助律满足
$$
                         P-U'-V'-Q
$$
的 Markov 分隔。具体地，给定 $U'$ 后左侧与含 $V'$ 的右侧独立，给定 $V'$ 后相反。各切口数值只出现在其相邻两片的因子中。故在辅助律下 $d(P,Q\mid Y,D)\le d(U',V'\mid Y,D)\le d(U,V\mid Y,D)$。由[条件变差的连续性](../pressure/sparse.md#二固定精度的移植)，完整联合律变化 $\delta$ 只使每个 $d$ 变化至多 $6\delta$。这给出 (3)。最后一句的上界在原律下由独立局部通道收缩直接得到。

## 只检验前缀条件磁化

在原律下给定 $Y,D$ 及两份完整计划。任意预排顺序中分别记两列回答为 $U_i,V_j$，所问自旋分量为 $S_i,T_j$。设
$$
 \begin{aligned}
   \mathcal F_{ij}&=\sigma(Y,D,\text{计划},U_{<i},V_{<j}),\\
   K_{ij}&=\operatorname{Cov}(S_i,T_j\mid\mathcal F_{ij}),\\
   W&=\sum_{i,j} \alpha^4 K_{ij}^2 .
 \end{aligned}
$$
下面两个结论都是在原始真实报告下计算，**不使用**替换半窗后的辅助律。首先有
$$
          d(U,V\mid Y,D)^2\le C_\alpha E W.                          \tag{4}
$$
更强地，对任意充分小的 $\delta>0$，
$$
          d(U,V\mid Y,D)^2\le
                           C_\alpha\big(\Pr(W>\delta)+\delta\big).     \tag{5}
$$
故若对每个 $\delta>0$，
$$
              \lim_{s/r\to\infty}\limsup_{a\downarrow0}
                                  \Pr(W>\delta)=0,                    \tag{6}
$$
对所要求的检测环一致，则得[匹配检验 (2)](report.md#匹配检验)。无需直接固定任一侧的原自旋角。每个附加报告只给当前被问的一处分量乘因子 $1+\alpha\sigma s_x^k$。

事实上完整计划与原报告给定后，两份计划对另一端的回答没有额外信息。具体地，给定 $Y,D$ 后计划律是乘积，给定两份计划后，任一侧的回答边缘只看本侧计划。因此 $d(U,V\mid Y,D)$ 等于给定两份计划后的条件总变差平均。此时第 $i,j$ 个回答的条件联合概率与其边缘乘积之差，在 $(u,v)\in\{\pm1\}^2$ 恰为
$$
                             uv\,\alpha^2 K_{ij}/4 .
$$
各条件边缘都在固定严格正区间。两次用互信息链式公式及相对熵的二次上界，再用 Pinsker 即得 (4)。

对 (5)，可按[两份单向揭露与停时](../risk/pair.md#两个单向揭露过程)取二值表，详列如下。令 $p_{ij}=\Pr(U_i=1\mid\mathcal F_{ij})$、$q_{ij}=\Pr(V_j=1\mid\mathcal F_{ij})$，一侧前缀可延到整列。置
$$
 D_1^2=\sum_i\max_j|p_{i,n+1}-p_{ij}|^2,\qquad
 D_2^2=\sum_j\max_i|q_{m+1,j}-q_{ij}|^2,
$$
$m,n$ 为两列长度。给出第一列整表，按顺序读第二列。$p_{i,j+1}-p_{ij}$ 是二元条件联合概率的修正项除以 $V_j$ 的边缘概率。故在这次揭露中其漂移绝对值至多 $C_\alpha \alpha^2 |K_{ij}||q_{m+1,j}-q_{ij}|$，扣漂移后条件方差至多 $C_\alpha\alpha^4K_{ij}^2$。交换两列同理。记两个方向的鞅差后缀和以 $D_1,D_2$ 的同样范数计为 $M_1,M_2$，于是逐路径
$$
    D_1\le M_1+C_\alpha\sqrt W D_2,\qquad
    D_2\le M_2+C_\alpha\sqrt W D_1 .
$$
在 $W\le\delta$ 时可吸收后两项。第一方向按列累计 $\alpha^4 K_{ij}^2$，若计入本列会超过 $\delta$，则在该列前停止。第一列整表已给，所以这是合法停时。由鞅等距和 Doob 界，$\mathbb E[\mathbf1_{W\le\delta}M_1^2]\le C_\alpha\delta$，另一方向也成立。故 $E[1\wedge D_1^2]\le\Pr(W>\delta)+C_\alpha\delta$。最后在已知第二列的情形逐次问第一列，与只给原报告时的预测比较，每次相对熵至多 $C_\alpha|p_{i,n+1}-p_{i1}|^2$，各跳幅有统一界。用[有界跳跃的截断](../risk/letter.md#跳跃的截断)得到 (5)。

(3) 解除了跨窗带来的体积阶真角记录。尚须在给定原报告与前缀后实际压低 (6) 中的二点响应。固定无报告的普通二点幂，未给出这一条件估计。

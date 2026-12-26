# 正耗散到五阶与四分量上的无迹检验

**研究推导，待复核。** 在[可预测外腿](../overlap/feedback.md#任意可预测速率)的三阶漂移抵消后，还能多取一阶。只给四阶累积量的平方加一份非负的三阶能量，就会消掉所有不定号交叉项。与[共同核](killing.md)合用，四分量时可在初始四阶的一对无迹对称部分、弱报告下五阶的一对无迹对称部分之间作选择。代价是后者的外腿含一个受控的随机线性修正。

## 常速报告

令 $q\in\mathbb R^n$、$U\in\mathbb R^m$ 有界，$(U,q)$ 与 $(-U,-q)$ 同律。用常速报告 $dY_s=q\,ds+dW_s$，条件矩加下标 $s$。记
$$
 \begin{gathered}
    m_s=\mathbb E_s U,\qquad C=\operatorname{Cov}_s(q,q),
                 \qquad A=\kappa_s(q,q,q),\\
    U_s=U+b_s q,\qquad
    g=\operatorname{Cov}_s(U_s,q),\qquad b_0=0,\quad b_s'=g,\\
    H=\kappa_s(U_s,q,q),\quad
    J=\kappa_s(U_s,q,q,q),\quad
    L=\kappa_s(U_s,q,q,q,q).
 \end{gathered}
$$
$b_s$ 为 $m\times n$ 阵，解的是给定报告后的线性方程。下文每份平方对输出的 $m$ 个坐标求和，范数为 Frobenius 范数。涉及矩阵迹时省略输出指标，例如
$$
      P=\operatorname{tr}(C H^2)
                :=\sum_{a=1}^m\operatorname{tr}(C H_a^2),
       \qquad D=\langle J,C_1 J\rangle
                :=\sum_{a,i,j,k,l} C_{il}J_{aijk}J_{aljk}.
$$
$C_1$ 作用在输出以后第一枚坐标。若用 $\mathcal D$ 表漂移率，则
$$
   \boxed{\quad
   \mathcal D\big(|J|^2+3P\big)
        =|L|^2-3D-9\operatorname{tr}(C^2H^2)
                             -6\operatorname{tr}(C H C H).
           \quad}                                                  \tag{1}
$$
右边扣去的三项均非负，最后一项用 $C^{1/2}H C^{1/2}$ 的平方范数。

### 交叉项

只写一个输出。后验创新记作 $dB$。按[条件累积量微分](../overlap/filter.md#三阶漂移中的抵消)及[外腿反馈 (1)](../overlap/feedback.md#任意可预测速率)，
$$
  dg=H(dB),\qquad dC=A(dB)-C^2 ds,\qquad
          dH=J(dB)-(C H+H C)ds .
$$
对 $J$，创新项是 $L(dB)$，漂移为
$$
  \mathcal D J_{ijk}
      =-\!\!\sum_{(p,l,r)=(i,j,k),(j,k,i),(k,i,j)}
             \sum_x\big(C_{px} J_{xlr}+A_{plx} H_{xr}\big).
$$
事实上把三枚 $q$ 和 $U_s$ 分成两组，$U_s$ 单独一组的项由 $b_s'=g$ 消去，其余正好是所列六项。置 $Z=\sum_{i,j,k,x}J_{ijk} A_{ijx} H_{xk}$，得
$$
 \begin{aligned}
   \mathcal D|J|^2&=|L|^2-6 D-6Z ,\\
   \mathcal D P&= D -3\operatorname{tr}(C^2 H^2)
                            -2\operatorname{tr}(C H C H)+2Z .
 \end{aligned}
$$
第二行中的 $D$ 来自两份 $dH$ 的乘积，$2Z$ 来自 $dC$ 各与一份 $dH$ 的乘积。求和即证 (1)。

## 预测的积分

固定 $t>0$，$r=t-s$，令
$$
     Q_s=r|g|^2+\tfrac12r^2|H|^2
                   +\tfrac16r^3\big(|J|^2+3P\big),\qquad
     I_0=t|g_0|^2+\tfrac16t^3 |J_0|^2 .
$$
则 $Q_0=I_0$，反号对称使 $H_0=0$。对每个停时 $\tau\le t$ 有
$$
 \boxed{\begin{aligned}
  \mathbb E\big[|m_\tau|^2+
          \operatorname{tr}(b_\tau C_\tau b_\tau^\top)+Q_\tau\big]
    &=\mathbb E\left[\int_0^\tau |g|^2\,ds+Q_\tau\right]\\
    &\le I_0+\tfrac16\mathbb E\int_0^\tau(t-s)^3 |L_s|^2 ds .
 \end{aligned}}                                                     \tag{2}
$$
首式是[可预测外腿 (1)](../overlap/feedback.md#任意可预测速率)逐输出求和。次式用
$\mathcal D |g|^2=|H|^2$，$\mathcal D |H|^2=|J|^2-4P$，再用 (1) 有
$$
   \mathcal D Q=-|g|^2-\tfrac72 r^2 P
         +\tfrac16 r^3\big[|L|^2-3D-9\operatorname{tr}(C^2H^2)
                                     -6\operatorname{tr}(CHCH)\big] .
$$
固定有限维、固定 $t$ 时各矩与 $b$ 有确定的界，故任意停时可用。

## 真实带的检验

取三维临界零场最近邻铁磁单位球面图，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。假定 W，在[带外窗](../overlap/outside.md#结论)的 $3/2<\rho<2$ 宽二荷纪录共同子列上有两种或更多磁质量。采用该文 $r=1$ 的 $S,t$ 和预定带外两侧窗 $U_R$，把这一个实色换成全部 $N$ 色组成的向量 $U$。$q$ 为带内 $\sqrt2 s_i$ 的全部分量。所引稿的[初值及末预测](../overlap/outside.md#真预测的方差)给
$$
        t|g_0|^2=o(1),\quad
        \liminf_R\mathbb E|m_t|^2>0,\quad
        \sup_R\mathbb E|m_t|^4<\infty .
                                                                    \tag{3}
$$
在 $J,L$ 的输出指标与第一枚 $q$ 的内部指标上用无迹对称投影 $P_1$，位置保持不变。若 $N\ge5$，对 $L$ 用
$$
        \mathcal N(L)^2=|P_1 L|^2+|\mathcal A L|^2 ,
$$
$\mathcal A$ 只对五个内部指标作全反对称化。若 $N=3,4$，置 $\mathcal N(L)=|P_1 L|$。存在常数 $a_0,c,C>0$ 使任意固定 $0<a\le a_0$ 时，对所有充分大的 $R$，至少有以下一项成立。

* 初图满足
$$
                         t^3 |P_1 J_0|^2\ge c a .
                                                                    \tag{4}
$$
* 以至少 $c$ 的概率，有停时 $\tau\le t$，在 $[0,\tau]$ 上同时有
$$
 \boxed{\begin{aligned}
   \int_0^\tau (t-s)^3\mathcal N(L_s)^2 ds&\ge c a ,\\
   \sup_{s\le\tau}\left(
      |m_s|^2+\operatorname{tr}(b_s C_s b_s^\top)+Q_s+|b_s|^2/t
                           \right)&\le C a,\\
   \sup_{s\le\tau}\max_{i\in S}|Y_i(s)|&\le C\sqrt{t\log R}.
 \end{aligned}}                                                     \tag{5}
$$
即使四分量时，(4)–(5) 也都只需要一对给定位置指标的无迹对称部分。两式中的 $q$ 指标按全部带内位置及全部内部轴求和。初始 $J_0$ 的磁腿预先确定，$L_s$ 的磁腿则按前述反馈选择。

确实，按[无迹投影 (4)](killing.md#以位置为指标的高阶检验)有
$$
                  |J_0|^2\le c_N |P_1 J_0|^2,\qquad
                  |L_s|^2\le c_N\mathcal N(L_s)^2 .
$$
前式中初始的全反对称部分由逐轴反号为零，因为其非零分量要求四个不同内部指标。后式只用后四处位置与颜色的共同交换，允许不变的输出指标含带内有号线性组合。

若 (4) 不成立，预先取 $c$ 充分小，则 $I_0\le a$。用 $\tau$ 表五阶**全范数**的 $(t-s)^3$ 权平方积分第一次达到 $a$ 的时刻与 $t$ 的较小者。由 (2) 有 $\mathbb E |m_\tau|^2\le 2a$，故
$$
         \mathbb E |m_t|^2
            \le 2a+(\mathbb E |m_t|^4)^{1/2}
                                       \Pr\{\tau<t\}^{1/2}.
$$
由 (3) 得 $\Pr\{\tau<t\}$ 有一致的正下界。把 (2) 用到 $\tau$ 前任意停时，按首次超出 $C a$ 的时刻停止，以及
$$
             |b_s|^2\le t\int_0^s |g|^2\,dv
$$
和 (2) 的首式，得到 (5) 第二行的例外概率至多 $O(1/C)$。提高 $C$ 即可保留正概率的 $\{\tau<t\}$。场强上界由有界信号、布朗最大值和位置数的多项式上界得到。最后必要时再减小 $c$，结论成立。

(5) 的五阶量允许逐时同时检查 $(t-s)|g|^2$、$(t-s)^2|H|^2$ 及 $(t-s)^3|J|^2$ 的门槛。虽然无迹投影减少了需要估计的分量，上述公式还未排除这份响应或 (4)。

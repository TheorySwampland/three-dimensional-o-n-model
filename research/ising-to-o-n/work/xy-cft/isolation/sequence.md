# 把布朗增精度改为按空间块依次进行

**条件推导，待复核。** 取[完整白噪声](white.md)的平坦版本或[完整球面](sphere.md)的共形版本，三维，$1<q=2\Delta<3/2$。下文不要求各处同时增精度。在一个对数尺度内，允许每块仅更新一次，从而避免一对远块在同一级反复相乘。这个变更只涉及求外微分原函数用的辅助布朗路径，实际报告律和[四级增广](extend.md)均不变。

## 掩膜与判据

取有界可测区域，或半径 $H$ 的三维球面，$\mathcal H$ 是双分量的空间 $L^2$，$\mathcal V$ 为体积加一。固定任意只依赖独立标记的有限段设计。第 $i$ 段只在某个空间集合给定增量 $u_i$，记该集合的正交投影为 $P_i$。各 $P_i$ 对易且
$$
                       \sum_{i=1}^m u_i P_i=I .
$$
以 $\tau$ 表用时，$\mathcal T=\sum_i u_i$，$P_\tau$ 为所在段的投影，$T_\tau=\int_0^\tau P_r\,dr$。取信号 $X$ 和独立柱布朗运动 $B$，
$$
        Y_\tau=T_\tau X+\int_0^\tau P_r\,dB_r,\qquad
        C_\tau=\operatorname{Cov}(X\mid Y_\tau),\qquad
        \partial_\tau J_{s,\tau}=P_\tau C_\tau J_{s,\tau},\quad J_{s,s}=I .
                                                                    \tag{1}
$$
在未观测方向上 $C_\tau$ 仍取信号的后验协方差。路径中始终给定设计。另加任意多个独立纯噪声坐标时可在时间一内单独揭开，在 (1) 的系数中补零。

令
$$
        M=\sup_{0\le s\le t\le\mathcal T}\|J_{s,t}\|_{\rm op},
                      \qquad a(B_0)=\Pr\{M>B_0\}.
$$
对任意 $1<r<p<\infty$，$\delta=1/r-1/p$，任意 $B_0\ge1$、$\sigma>0$ 及支于有限维子表的光滑多项式增长 $j$ 形式 $\omega$，$1\le j\le4$，有某有限扩展表上的原函数 $\eta$ 使
$$
  \boxed{\begin{aligned}
        \|\eta\|_r
           &\le C W^C B_0^j\|\omega\|_p+\sigma ,\\
        \|\omega-d\eta\|_r
           &\le C W^C B_0^{j+2}
                  \big(\|d\omega\|_p+a(B_0)^{\delta/2}\|\omega\|_p\big)
                                                     +\sigma ,
      \qquad W=1+\mathcal V+\mathcal T .
  \end{aligned}}                                                     \tag{2}
$$
各范数按真实静态报告取值，无关给出的增精度顺序。随机设计以下只用有限个顺序，扩展表可共同选取。与[同时增加版本](white.md#不计坐标数的截断)相比，这里必须考虑各连续子段，因为 $P_\tau C_\tau$ 可能不对称。若 (1) 的 $M$ 具有所需的固定高阶矩且至多按 $W$ 的多项式增长，可直接由下文取无截断的 (2)，没有例外项。

## 有限表的同伦

先取由设计所有集合共同细分的有限维正交坐标。可使它们包含任意指定的有限输入，只需加入全部交集上的限制后作正交化。在这个基中每个标量坐标有自己的时钟 $T_{\tau,i}\in[0,1]$。整个过去对信号的充分统计是 $Y_\tau$，因当前精度在各坐标是确定的。给定终值 $y$ 后，路径
$$
            A_\tau(y,\beta)=T_\tau y+
                          \big(\beta_i(T_{\tau,i})\big)_i
$$
正用各自的独立标准布朗桥。记 $m_\tau$ 为信号的后验均值。在每段上创新
$$
       w_\tau=Y_\tau-\int_0^\tau P_r m_r(Y_r)\,dr
$$
是沿各自时钟的标准布朗运动，且反向由
$Y_\tau=w_\tau+\int_0^\tau P_r m_r(Y_r)\,dr$
确定。此处 $m_\tau(y)$ 由似然
$\exp(y\cdot X-X^\top T_\tau X/2)$
的归一平均给出，故 $D m_\tau=C_\tau$，包括尚未揭开的方向。有限表上速度光滑且至多线性增长，证明同[平方指数信号](third.md#信号无界时直接使用真实路径)。在各段交接处连续连接即可。

由 $A(y,\beta)$ 取上述创新，与独立的同一时钟布朗运动按角度 $\theta$ 作正交旋转，再由反向方程恢复路径，取终点 $f(\theta,y)$。这与[创新旋转](innovation.md#路径的左右两个映射)一样，从恒等到独立于 $y$ 的常值映射，且每个角度的真实边缘均保持。对连续路径增量 $v$，
$$
           D Y_t^w[v]=v_t+
                  \int_0^t J_{s,t}P_s C_s v_s\,ds .
$$
在每个固定角度，$v=\partial_\theta w$ 是独立于 $w$ 的同一时钟布朗运动，于是
$$
        U_t=\partial_\theta Y_t^w=\int_0^t J_{s,t}\,dv_s,\qquad
        \|\operatorname{Cov}(U_t\mid w)\|_{\rm op}
                                             \le \mathcal T M^2.    \tag{3}
$$
第一式给定 $w$ 后作分部积分，第二式只用 $0\le P_s\le I$。

在任一固定 $\tau$，真实报告可由完整单位白噪声降级。由[单位盒后验张量](block.md#任意有限组单位盒)，
$$
       \big\|\|C_\tau\|_{\rm HS}+\|\nabla C_\tau\|_{\rm HS}\big\|_p
                                  \le C_p\mathcal V_1^{C_p} ,
                                                                    \tag{4}
$$
其中 $\mathcal V_1$ 是覆盖区域的单位球数加一。此处约定平坦区域可用 $C\mathcal V$ 个单位球覆盖，球面 $H\ge2$ 时自动成立。按两枚或三枚单位球的位置求和，$\nabla C_\tau$ 正是第三中心矩张量。格外稀疏的平坦域可在 (2) 中直接将 $\mathcal V$ 换为 $\mathcal V_1$。这给 $W$ 控制的任意固定阶矩，无需对整个高斯向量长度取矩。

令 $P_*$ 表每个固定阶矩至多为 $W$ 的固定幂的非负量。在 $M\le 2B_0$ 的路径上，由 (4)、积分变分式及 $T_\tau\le I$ 有
$$
     \sup_t\|\partial_y Y_t^w\|_{\rm op}\le B_0 P_*,
                 \qquad \|\partial_y M\|\le B_0^3 P_*.
$$
第二式对任意子段使用
$\int_s^t J_{r,t} P_r\nabla C_r[\partial_y Y_r^w]J_{s,r}\,dr$
再取上确界，允许弱导数。对 $\partial_\theta M$ 同样用 (3) 在积分后得到 $B_0^3P_*$。确切地给定 $w$，$\nabla C_r[U_r]$ 的任意固定阶 Hilbert–Schmidt 矩范数至多为 $C_p\sqrt{\mathcal T}\,B_0\|\nabla C_r\|_{\rm HS}$，再对 $r$ 积分。将 $U_{\mathcal T}$ 收缩到形式上时也只需 $C_{p,j}\sqrt{\mathcal T}\,B_0$ 乘该形式的范数，见[单槽高斯收缩](white.md#不计坐标数的截断)。

在 $\chi(M/B_0) f^*\omega$ 上作[截断外微分](innovation.md#截断外微分)，取 $\chi$ 在 $[0,1]$ 等于一且在 $[2,\infty)$ 外为零。逐项使用以上估计并平均顺序，得有限表版本 (2)。如果直接用 $M$ 的高矩，则可按 Hölder 支付 $\omega$、$d\omega$ 以外的同伦费用。为从全表矩传到有限扩展表，也可先在全表 $\{M\le B_0\}$ 分层估计，再按下节作有限表截断。

## 取白噪声极限

对共同细分后的有限维投影 $P_n\uparrow I$，按[全表后验](white.md#全表中的单个算子)，固定 $\tau$ 时
$$
 C_\tau^{(n)}=P_n\mathbb E[C_\tau\mid P_n Y_\tau]P_n+
                \operatorname{Cov}(P_n m_\tau\mid P_n Y_\tau).
$$
因投影与全部时钟对易，$P_n Y_\tau$ 正好是有限实验。由 (4)、条件期望鞅收敛和时间积分，有
$\int_0^{\mathcal T}\|C_\tau^{(n)}-C_\tau\|_{\rm HS}\,d\tau\to0$
于一阶均值。积分方程的连续依赖在有界积分范数上对所有子段一致，故 $M^{(n)}\to M$ 依概率。以 $2B_0$ 为有限表的截断值即可得到 (2)。若 $M$ 有充分高矩，则截断支撑上有限表的固定较低阶矩在 $n$ 充分大时也有同一多项式界，先选 $B_0$ 充分大使截断外微分的余量小于 $\sigma/2$，再选相应投影以实现余下误差。这给出无例外项的版本。

[压回指定有限表](project.md#归一化的截断平均)只使用最终静态报告，故 (2) 可代替完整白噪声同伦的相应估计。特别若 $\mathcal T$ 是球半径 $H$ 的多项式，且 $M$ 的每个固定阶矩也仅按 $H$ 的多项式增长，即可用于[完整球面的双侧比较](sphere.md)。后者仍需另外的原始报告屏蔽。

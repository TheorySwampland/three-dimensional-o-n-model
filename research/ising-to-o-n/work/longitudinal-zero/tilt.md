# 两个倾斜方向系的有限窗长波

三维零场最近邻单位球面铁磁，$N=2,3,4$，任意固定 $0<\beta<\infty$。设 $\nu$ 为磁化 $me_X$ 的平移遍历 Gibbs 态，$m>0$。本页同时证明纵向长波消失以及[全部局部读数定理](local.md#定理)，不用有序态长波的一维性、单点球谐正性、无穷路径或有限窗条件重构。核心是在稀疏观测之后继续作径向分部积分。

用[任意有限窗联合自由场](../continuity/local-wave.md)记 $[F]$ 为中心化长波向量，取牛顿核协方差系数为内积。有限窗读数均允许固定的 $L^2$ 逼近，半径 $b\ge1$ 的误差在长波范数上至多付 $C\sqrt b$ 倍。沿用[两组角变量](low.md#两个方向系)的维数，$N=2,3,4$ 时两组维数分别为 $(1,1),(1,2),(2,2)$。

## 选取倾角

取任意横轴 $Y$，固定 $0<c<1$，$d=\sqrt{1-c^2}$。将
$$
                     U=cX+dY,\qquad V=dX-cY
$$
分别作为第一组 $P$、第二组 $Q$ 的实轴。余下各组若有虚轴，则从与 $X,Y$ 正交的轴中取一根，彼此也正交。令
$$
     r_i=|Ps_i|^2,\qquad
     Ps_i=\sqrt{r_i}\,e^{\mathrm i\theta_i},\qquad
     Qs_i=\sqrt{1-r_i}\,e^{\mathrm i\phi_i}.
$$
一维方向仍记作角 $0,\pi$。由[同向正场逼近](../continuity/face.md)，在有限图上给定 $r$ 后，两组都是非负实轴场的 Ising 或 XY，因为 $e_X=c e_U+d e_V$。所以[两组角变量](low.md#两个方向系)的全部单调性仍成立。振幅的 FKG 格条件对任意两组非负实轴场都适用，鬼边耦合随各组半径递增。因此在 $r$ 上再乘任意正连续单点权，仍有振幅正关联。

## 条件余量

写 $C_R=[0,R)^3\cap\mathbb Z^3$，$S_R(F)$ 为该盒上 $R^{-5/2}$ 归一的中心化和。按[稀疏二元观测](sparse.md)用
$$
                P(r)=1/4+r/2,\qquad p=t^2/R^2,\qquad R=2^n .
$$
给定自旋，各点独立以 $p$ 抽中，抽中后以 $P(r_i)$ 为成功概率。后验记作 $\mu_\omega$，定义
$$
 \begin{aligned}
     D_{R,t}(F,H)&=\mathbb E\operatorname{Cov}_{\mu_\omega}
                                      (S_R(F),S_R(H)),\\
     d_{R,t}(F)&=\sqrt{D_{R,t}(F,F)},\qquad
     d_*(F)=\limsup_{t\to\infty}\limsup_{R\to\infty} d_{R,t}(F).
 \end{aligned}
$$
有
$$
                d_*(F)=0\quad\Longleftrightarrow\quad
                            [F]\in \operatorname{span}[r].             \tag{1}
$$
事实上由成功指示除以 $p$ 估计 $P(r)$，得 $d_{R,t}(r)\le 2/t$。对 $F$ 减去在 $[r]$ 上的投影，余量的条件期望对固定 $t$ 在二阶趋零。这里[稀疏观测的证明](sparse.md)对目标只使用它与单点信号各盒坐标的联合高斯极限及二阶矩收敛，均由[局部极限定理](../continuity/local-wave.md)给出。信号的任意源次高斯界用[单点多项式支配](../embedding/polynomial.md)。故 $d_*(F)$ 恰是该投影余量的范数乘单位盒的牛顿能量平方根，证明 (1)，包括 $[r]=0$。

定义中先取 $R$ 后取 $t$。由全方差，$d_{R,t}(F)$ 不超过原律下 $S_R(F)$ 的二阶范数，所以固定支撑近似误差仍可一致控制。固定平移的盒和之差按同一上界趋零。对有限窗多项式 $A(r)$，给定记录使用 $C\sum_{i\in D}r_i\pm A$ 的正关联，得到 $d_*(A)=0$，如[振幅多项式](low.md#两个方向系)的方差比较。由逼近对任意固定窗连续振幅也成立。

## 径向分部积分在后验下仍适用

取任意一组作第一组，令 $u=r$ 或 $1-r$。记该组角词 $F=\cos(p_0\cdot\alpha)$，$p_0$ 为有限支撑整数列。取
$$
 C_{ij}=\sqrt{u_i u_j}\cos(\alpha_i-\alpha_j),\qquad
 B_{ij}=\sqrt{(1-u_i)(1-u_j)}\cos(\zeta_i-\zeta_j).
$$
后验在每个点的额外权 $w_i(u_i)$ 只可能为 $1,1/4+u_i/2,3/4-u_i/2$。固定每份记录，在有限图上作[中性词证明](low.md#任一方向系的中性词)的径向分部积分，再传至 $\nu$ 的后验。因附加权，等式多出一项，
$$
 N\operatorname{Cov}_{\mu_\omega}(u_i,F)
     =\beta\sum_{j\sim i}\operatorname{Cov}_{\mu_\omega}
                          ((1-u_i)C_{ij}-u_i B_{ij},F)
        +\operatorname{Cov}_{\mu_\omega}(L_i(u_i),F),
 \qquad L_i(u)=2u(1-u)\partial_u\log w_i(u).
$$
每个 $L_i$ 的 Lipschitz 常数有共同上界 $C$。因给定 $u$ 后 $F$ 的均值递增，与 $Cu_i\pm L_i(u_i)$ 应用振幅正关联，得
$$
          |\operatorname{Cov}_{\mu_\omega}(L_i(u_i),F)|
                         \le C\operatorname{Cov}_{\mu_\omega}(u_i,F).
$$
因此[中性词证明](low.md#任一方向系的中性词)对 $D_{ij}^+$ 的上界只须将 $N/\beta+12$ 改成 $(N+C)/\beta+12$。截掉 $1-u_i$ 的小值和降低有限组耦合的论证完全保持，因为条件角度律没有变化，振幅仍正关联。

具体地，先对 $U_\epsilon=\min(1,(1-u_i)/\epsilon)C_{ij}$ 有
$$
       |D_{R,t}(U_\epsilon,F)|
                 \le C_\epsilon d_{R,t}(u_i)d_{R,t}(F).
$$
先送 $R$ 再送 $t$，再送 $\epsilon\downarrow0$，得两点读数的零交叉余量。接着按[有限降耦及路径乘积 (3)–(4)](low.md#任一方向系的中性词)，对有限个边的任意重复乘积同样得到零交叉余量。所有不等式在每份后验上使用，只有固定窗的截断和差商近似在平均后由原律的二阶界传递。若 $p_0$ 为中性，按同文的定向路径展开，取出非负振幅乘 $F$ 的那一项，再去掉振幅，可得
$$
             d_*(F)=0,\qquad [F]\in\operatorname{span}[r].             \tag{2}
$$
中性在 XY 指总荷为零，在 Ising 指总荷为偶数。此步对两个方向系都成立。乘任意取值于 $[0,1]$ 的连续递增振幅 $A(u)$ 仍成立。确实固定后验中条件方差不增，条件均值的方差用 $A+c\pm Ac$ 的正关联比较，其中 $c$ 为角词的条件均值，最后平均后用 $d_*(A)=d_*(F)=0$。

## 先确定自旋，再消去总荷

对每一组，两个固定点的组内点积由 (2) 得长波在 $\operatorname{span}[r]$。取边长 $b$ 的盒内自旋平均 $M_b$，所以 $[|P M_b|^2]$ 和 $[|Q M_b|^2]$ 也都在其中。第一份展开为
$$
               |P M_b|^2=c^2m^2+2cm(\bar U_b-cm)+|P(M_b-me_X)|^2 .
$$
末项二阶范数由[自旋高斯支配](../continuity/ergodic.md)为 $O(b^{-1})$，故长波范数为 $O(b^{-1/2})$。另一组同理。于是
$$
              [U],[V]\in\operatorname{span}[r].
$$
这两个向量张成 $[X],[Y]$ 所张的空间，而 $[Y]\ne0$ 且 $[X]\perp[Y]$，由[自旋 Ward 下界](../continuity/ergodic.md#五格点-ward-下界)及横向反号即可知。故
$$
                   [X]=0,\qquad \operatorname{span}[r]=\mathbb R[Y].  \tag{3}
$$

任取一组，记实、虚坐标为 $T,W$，一维时 $W=0$，其均值分别为 $m_*>0,0$。令 $F+\mathrm i H=\exp(\mathrm i p_0\cdot\alpha)$。XY 取共轭后总荷 $n\ge0$，Ising 取 $n\in\{0,1\}$ 表示奇偶。实部
$$
            J_b=\operatorname{Re}\big((\bar F_b+\mathrm i\bar H_b)
                                       (\bar T_b-\mathrm i\bar W_b)^n\big)
$$
是中性词乘递增振幅的有限和，故 $[J_b]\in\mathbb R[Y]$。一阶展开得
$$
         J_b=m_*^n\bar F_b+n m_*^{n-1}\nu(F)(\bar T_b-m_*)
                              +o_{L^2}(b^{-1/2}).
$$
确实 $\nu H=0$，$\bar F_b-\nu F,\bar H_b$ 有界且由遍历性在四阶趋零。自旋平均误差的四阶范数是 $O(b^{-1/2})$，二次余项二阶范数为 $O(b^{-1})$。因第一阶修正已在 $\mathbb R[Y]$ 中，乘长波误差界 $C\sqrt b$ 后得
$$
                 [\cos(p_0\cdot\alpha)]\in\mathbb R[Y]
                 \quad\text{对两组的任意角词}.                       \tag{4}
$$
特别由 (1)，这些角词的 $d_*$ 也为零。

## 两组的乘积和反号

在每份后验中用[两组乘积的方差比较](low.md#两组的乘积)。对 $F=\cos(p\cdot\theta)$、$H=\cos(q\cdot\phi)$ 和取值于 $[0,1]$ 的振幅单项式 $A(r)$，有
$$
             d_{R,t}(AFH)^2\le 4\left(
                       d_{R,t}(A)^2+d_{R,t}(F)^2+d_{R,t}(H)^2\right).
$$
该比较只用两组条件独立、余弦词的非负关联及两组均值相反的单调性，不要求总荷为零。由 (1)、(3)、(4) 得 $[AFH]\in\mathbb R[Y]$。以振幅多项式和方向字符作 $L^2$ 逼近，对两组的虚轴分别按反号平均。可知对任何在所有横轴中**除 $Y$ 外的每根基轴单独反号**下不变的局部读数，都有 $[F]\in\mathbb R[Y]$。一维方向系没有虚轴，全部字符本来就是实数。

最后对任一局部多项式沿一组正交横轴逐根取奇偶。没有奇轴或只有一根奇轴的部分，选 $Y$ 为该奇轴或任选一根，即落在上段范围内。至少两根横轴都为奇的部分有零长波。$N=4$ 用[两次横向反号 (4)](../os/vector/shear.md#两次横向反号)，$N=3$ 用[三分量的两色比较](../os/vector/low.md#三四分量的两色比较)中的有限图四腿上界，再用同一条件符号论证。这里只用该处由平面荷稳定性得到的四腿比较。$N=2$ 没有两根横轴的情形。因此全部读数都只剩横轴的张成空间。用[局部 Ward 泛函](direct.md#记号和低次输入)确定系数，固定窗内按二阶逼近，再用[局部场联合极限](../continuity/local-wave.md)及[有界读数全矩](../continuity/factorial.md)，即得所述结论。

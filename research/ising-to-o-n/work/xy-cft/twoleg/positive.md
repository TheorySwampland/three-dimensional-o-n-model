# 任意复低能态在小方片内的量子迹距离

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，不要求 W。使用[真角读数的板核 (3)](../charge/harmonic.md#两次使用不同基底)、[逐环条件秩](segment.md)及[真实平面的平方根表示](../../ising-ii/plane.md#平面平方根态的局部实现)。取全格自由穷竭的时间零面律 $\pi$，在 $L^2(\pi)$ 上真空 $\Omega=1$，$T$ 为一步真实条件转移。它保正、保常数、自伴，且谱在 $[0,1]$ 中。$\Pi$ 表中面格点集，$D_r=Q_r\cap\Pi$。写 $P_{D_r^c}$ 表给定中面除去 $D_r$ 后其余真角的条件期望。

## 结论

令 $1\le r\le R$ 为格半径。任取 $\|\psi\|_2=1$ 的复波函数，
$$
                     \langle\psi,(1-T)\psi\rangle\le B/R .
$$
记 $\rho_r(\psi)$ 为 $D_r$ 内的量子约化密度，迹归一。存在固定 $\delta>0$ 使
$$
 \boxed{\quad

             \|\rho_r(\psi)-\rho_r(\Omega)\|_1
                         \le C(1+B)^{1/2}(r/R)^\delta .
      \quad}                                                        \tag{1}
$$
第二范数是迹范数。每个 $0\le A\le I$ 的片内量子算子均有
$$
             |\omega_\psi(A)-\omega_\Omega(A)|
                         \le C(1+B)^{1/2}(r/R)^\delta ,
$$
故这里的绝对连续估计可取真空系数一。对 $\mathbf1_{[0,B/R]}(-\log T)=\mathsf P$，任意片内量子收缩 $A$ 有
$$
      \|\mathsf P(A-\omega_\Omega(A))\mathsf P\|
                              \le C(1+B)^{1/2}(r/R)^\delta .        \tag{2}
$$
这由 (1) 对 $\mathsf P$ 的任一单位向量及数值半径不小于范数的一半得到。所有估计均对真实格距成立，方片中心任意。更弱的支持要求也可用，例如 $A$ 只读 $D_r$ 的一部分。

## 只给面圈时隔开孔内和整壁

固定 $r\ll a\ll d\ll R$。记
$$
       X=s_{D_r},\qquad Z=s_{D_{a-1}\setminus D_r},\qquad
       Y=s_{\Pi\setminus D_{a-1}},\qquad S=s_{\partial Q_a}.
$$
$S$ 含与 $Y$ 共用的边沿，不碰 $Z$。用总变差范数为模至多一的测试上确界。对某个 $\gamma>1/2$，
$$
       E\|\mathcal L(X\mid Z,S)-\mathcal L(X\mid Z)\|_{\rm TV}
                                  \le C(r/a)^\gamma.                \tag{3}
$$
这一步只给 $Z$，相较于[给定整张孔外面](raw.md#结论)允许损失幂次。这里不直接撤去 $Y$。

说明无 W 的估计。取任意 $|F(X,Z)|,|G(S,Z)|\le1$，令 $M=a/r$，$M$ 充分大。在[真角后的远端比较 (8)](../mask/exterior.md#远处截断)中，内环改取以 $\ell=\lceil r M^\xi\rceil$ 为半径单位的二至八倍环，外环单位为 $a$，取 $a/16$ 至 $a/4$ 之间的环，$\xi>0$ 充分小。两份独立白计划用各自单位乘 $M^{-\xi/2}$ 作自然格长。较小一个也至少为 $cM^{\xi/2}$，故[原格指数分隔 (1)](stationary.md#计划与结论)在两环上均有效。[双环协方差 (4)](../mask/buffer.md#白表与一条协方差恒等式)的两项余量任意快降于 $M$。对内、外白根分别用 $a_\ell,a_a$ 作单点单位，这里的 $a_j=\sqrt{G_\infty(0,j e_1)}$。在[两根插值 (6)–(7)](raw.md#给出两张不同位置的报告)的步骤中，两根相隔 $\gtrsim a$，不留桥回避，直接用 $E|C_{ij}|\le C a_a^2$。两侧各自按本地尺度计数，距已知真角的权幂仍小于一。归一后有
$$
         E|\operatorname{Cov}(F,G\mid Z)|
             \le C_N M^{-N}+ C_\beta M^{C\xi}(a_a/a_\ell)^\beta ,
$$
其中 $\beta<1$ 可充分接近一。具体地，精度乘两环体积分别至多 $C M^{C\xi}a_\ell^{-2}$ 和 $C M^{C\xi}a_a^{-2}$，两端根的高矩与中间两根协方差的高矩乘积给 $C M^{C\xi}a_\ell^2a_a^2$ 及上述距离权，抽中间核的 $\beta$ 次幂按普通二点估计正好再给 $(a_a/a_\ell)^\beta$。由[原格尺度 (1)](design.md#单步的原格输入)，可先选 $\beta$ 再取 $\xi$ 足够小，使衰减严格快于 $M^{-1/2}$。

最后由[条件秩 (1)](segment.md#条件联合律)，在 $Z$ 给定后以 $X,S$ 为两端，作任意有限分箱。在[行空间单位基](segment.md#允许按已有报告选择测试)的证明中将最后的二阶三角改成一阶。每个从 $Z,S$ 选定的有界测试的条件预测差一阶范数，是取 $F$ 为其差的符号后的协方差平均。故只多 $O_N(1+\log M)$ 倍和 $O_N(M^{-N})$ 的误差，任意负幂可预先扩大。递增分箱，条件联合律与条件边缘积之距即 (3) 左侧；两端的顺序可交换。可减小 $\gamma$，同时令它小于[小接线幂](../smoothing/pin.md#小接线到远壳的严格幂次)。

## 两端用同一个非负波函数

先取 $0\le\phi\in L^2(\pi)$，$\|\phi\|_2^2=m\le1$，$\langle\phi,(1-T)\phi\rangle\le B/R$。记 $\theta=T^d\phi$，以 $\pi_3$ 表全格三维律。定义质量至多一的非负测度
$$
   dQ=\phi(s_{\Pi-d e_3})\,\phi(s_{\Pi+d e_3})\,d\pi_3 .
$$
整面分隔给 $Q$ 在零面的边缘为 $\theta^2\pi$。谱演算给
$$
     0\le m-Q(1)\le 2Bd/R,\qquad
                     \|\theta-\phi\|_2^2\le Bd/R .                 \tag{4}
$$
在整个局部盒 $Q_a$ 上有
$$
            \|Q_{Q_a}-m(\pi_3)_{Q_a}\|_{\rm TV}
                     \le C\big[(a/d)^\gamma+Bd/R\big]=:\epsilon_0. \tag{5}
$$
确实，对 $Q_a$ 上任意 $0\le F\le1$，若 $a\le d/8$，则
$$
        QF\le m e^{C(a/d)^\gamma}\nu F,\qquad
              \pi_3 F\le e^{C(a/d)^\gamma}\nu F ,
$$
其中 $\nu$ 是两端半权的同一自由时间板。两式是[任意真角读数的板核 (3)](../charge/harmonic.md#两次使用不同基底)对 $\phi$ 和真空的应用。曲率只用 $Q_a$ 至端面距离和[小接线](../smoothing/pin.md)，未要求 $F$ 只在中面。有限横截面的真实层转移在平稳层概率表示中与板核酉等价。先对有界连续局部端函数和连续 $F$ 传至全格，用 $Q_a$ 的紧角空间上的有限测度支配放开 $F$，再用端函数的二阶逼近，端函数在乘积内的误差由 Cauchy 控制。由两份共同上盖和 (4) 的总质量差即得 (5)。这里 $\phi$ 的支撑可在整张无限面上。

记 $q_z(x)=\pi(X\in dx\mid Z=z)/dx$，$dx$ 为方片 Haar 乘积概率。对 $\pi$ 和 $Q$，给定 $Z,S$ 后 $X$ 的条件核相同，且再给 $Y$ 后也不变。确因端层全在 $Q_a$ 外，给定完整盒壁后内外独立，$Z$ 是内事件。故
$$
 \begin{aligned}
   \|Q_{XZY}-q_Z\,dx\,Q_{ZY}\|_{\rm TV}
      &\le \int\|\pi_3(X\in\cdot\mid Z,S)-q_Z\,dx\|_{\rm TV}\,dQ_{ZS}\\
      &\le C\big[(r/a)^\gamma+\epsilon_0\big].
 \end{aligned}                                                      \tag{6}
$$
首行意为将 $Q$ 在 $(Z,Y)$ 的边缘配上核 $q_Z\,dx$。末步用 $Z,S$ 同在 $Q_a$ 内、被积量至多二以及 (3)、(5)。$\pi$ 有同样估计，可删 $\epsilon_0$。

## 回到整面向量和量子约化

令 $p_{zy}(x)=\pi(X\in dx\mid Z=z,Y=y)/dx$，$v_{zy}=\sqrt{p_{zy}}$，$w_z=\sqrt{q_z}$，令 $t(z,y)=\sqrt{E_\pi[\theta^2\mid Z,Y]}$。有限能量给所需密度的正版本。按每个外侧面角 $(z,y)$ 在 $L^2(dx)$ 读取，(6) 的平方根比较给
$$
     \int \|\theta(\cdot,z,y)v_{zy}-t(z,y) w_z\|_2^2\,d\pi_{ZY}
                          \le C\big[(r/a)^\gamma+\epsilon_0\big].  \tag{7}
$$
这里用了 $\theta\ge0$。按[真实面平方根态 (4)](../../ising-ii/plane.md#平面平方根态的局部实现)，向量 $\theta$ 在方片上的约化密度为 $\theta v_{zy}$ 的一维投影按 $\pi_{ZY}$ 的积分，未归一。把它换成 $t w_z$，由 (7) 和秩一算子的迹范数三角不等式，代价至多 $C[(r/a)^\gamma+\epsilon_0]^{1/2}$。所得约化正是 $|w_z\rangle\langle w_z|$ 按 $Q_Z$ 的积分，由 (5) 可换成按 $m\pi_Z$ 积分，代价 $\epsilon_0$。最后由 (7) 对真空的版本，回到 $m\rho_r(\Omega)$。因 (4)，同样的约化比较对 $\phi$ 成立。以上在整个方片上测迹范数，没有限制量子算子的矩阵核。

## 复向量

写 $\psi=\phi_1-\phi_2+\mathrm i\phi_3-\mathrm i\phi_4$，取实部和虚部各自的正负部分。每个分量非负，范数至多一。由
$$
       \langle f,(1-T)f\rangle
                =\tfrac12 E|f(s_\Pi)-f(s_{\Pi+e_3})|^2
$$
知其能量仍不超过 $B/R$。$|\psi|$ 也有同样性质。记 $\theta_j=T^d\phi_j$，以 $t_j$ 表 (7) 对应的函数，令
$$
          g=t_1-t_2+\mathrm i t_3-\mathrm i t_4,\qquad
                   E_0=(r/a)^\gamma+(a/d)^\gamma+Bd/R .
$$
由 (4)、(7) 和二阶三角不等式，
$$
     \int \|\psi(\cdot,z,y)v_{zy}-g(z,y) w_z\|_2^2\,d\pi_{ZY}
                                                   \le C E_0 .     \tag{8}
$$
这一步不能只由四个正向量的方片态相减得到，因未控制它们的混合矩阵元。这里保留了共同的近端向量 $w_z$。

由 (8)，$\rho_r(\psi)$ 距 $|w_z\rangle\langle w_z|$ 按 $|g|^2\pi_{ZY}$ 的积分的迹范数至多 $C\sqrt{E_0}$，在 $E_0\le1$ 时使用。按同一式对每个外侧条件取内向量范数，$|g|^2\pi_{ZY}$ 和 $|\psi|^2\pi$ 的 $ZY$ 边缘的变差至多 $C\sqrt{E_0}$。后者的 $Z$ 边缘由 (4)–(5) 对 $|\psi|$ 的版本，与 $\pi_Z$ 相差至多 $C\sqrt{E_0}$。因此回到真空的 $w_z$ 混合，最后再用真空的 (7) 即得总迹范数上盖 $C\sqrt{E_0}$。当 $E_0>1$ 直接用二。取 $a\asymp r(R/r)^{1/3}$ 和 $d\asymp r(R/r)^{2/3}$，不足固定倍率时用平凡界，证明 (1)，例如可取 $\delta=\gamma/6$，$\gamma<1$。

本证明得到的向量逼近是 (8)。若要另得 $\|\psi-P_{D_r^c}\psi\|_2=o(1)$，可以再检验
$$
            \int |g(z,y)|^2\|v_{zy}-w_z\|_2^2\,d\pi_{ZY}=o(1).
$$
真空的 (7) 只保证去掉 $|g|^2$ 后的小量。不能将给定 $Z,Y$ 时的真空壁角律直接换成两端重权后的壁角律。这个额外的全向量命题未包含在 (1) 或 (2) 中。

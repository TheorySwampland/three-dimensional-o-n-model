# 单轴线性权下的三点符号检验

沿用[平方权检验](witness.md)的三维有序态、近邻球面铁磁和长方体 $A,B,D$。这里改用**线性**观测。结论只涉及两个格点，除了每点至多一个 $O(1/R)$ 的仿射因子，最多只须再在一个测试端点乘一次 $1-\delta V_j$。全体因子都在同一个线性坐标上严格正且对数凹。证明不需要从多点平方重构符号。

令
$$
 V=cX+dY,\qquad c=N^{-1/2},\quad d=\sqrt{1-c^2},\qquad q=V^2,
$$
其中 $X$ 沿磁化，$Y$ 为横向。取 $N\ge4$。令 $\alpha$ 为 $[q]$ 沿 $[V]$ 的投影系数，
$$
 \alpha=\frac{\langle[q],[V]\rangle}{\|[V]\|^2},\qquad
 b_*=\|[q]-\alpha[V]\|^2 .
$$
方括号用[单点多项式的联合长波](../polynomial.md)。下文直接检验 $b_*=0$，它比只检验 $a_L=0$ 还要求一个向量关系。事实上
$$
 b_*\ge \|[q]\|^2\,
             \frac{c^2 a_L}{c^2 a_L+d^2 a_T},\qquad [q]\ne0.             \tag{1}
$$
因为[横向无迹部分消失](../../os/vector/shear.md)，$[q]=2cd[XY]$，与 $[X]$ 正交。$[XY]$ 不为零，由[旋转 Ward 检验](harmonic.md#转动与投影)和[二次球谐的严格正性](../charge-axis.md)，其转动导数均值是 $\nu(X^2-Y^2)>0$。横向系数 $a_T$ 也严格正，故 (1) 是在 $[Y]$ 方向作一次 Cauchy 得到的。

## 判据

固定任意 $0<\delta<1/2$。若 $b_*>0$，则存在固定 $t,\gamma>0$，对每个充分大的二进 $R$，有 $i\in A_R$、$j\in B_R$、符号表 $\epsilon_x\in\{-1,1\}$ 和 $s\in\{0,\delta\}$，使得
$$
 \boxed{\quad
 \operatorname{Cov}_{\nu^W}(V_i^2,V_j)\le -\gamma/R,\qquad
 W=(1-s V_j)\prod_{x\in D_R}
       \left(1+\frac{t\epsilon_x}{R}(V_x-\nu V_0)\right).
 \quad}                                                               \tag{2}
$$
特别地，若对任一固定 $\delta$ 能排除这些反例，就同时有 $a_L=0$ 和 $[XY]$ 与 $[Y]$ 共线。将 $\nu$ 换成充分小同向正场的大周期格仍可保留 (2)，常数减半即可，因权的支撑在固定 $R$ 下有限。所有附加权都满足[线性投影对数凹权下的 Lorentzian 收缩](../../ising-ii/lorentz.md#任意分量数的协方差支配)的适用条件。该收缩没有直接给出 (2) 中协方差的符号。

## 只改动单个端点

在 $D_R$ 内，给定自旋后独立取符号 $\epsilon_x$，条件概率是 $(1+t\epsilon_x(V_x-\nu V_0)/R)/2$。记后验为 $\mu$，对观测的平均为 $\mathbb E$。对 $i\in A_R,j\in B_R$ 令
$$
 C_{ij}=\operatorname{Cov}_\mu(q_i,V_j),\qquad
 D_{ij}=\operatorname{Cov}_\mu(q_i,q_j),\qquad
 C'_{ij}=\operatorname{Cov}_{\mu^{1-\delta V_j}}(q_i,V_j).
$$
记 $a_j=\mu^{1-\delta V_j}(V_j)$。展开中心化后的最后一项给
$$
 \mu(1-\delta V_j) C'_{ij}
   =(1+\delta a_j)C_{ij}-\delta D_{ij}.
$$
因此
$$
 C_{ij}-\tfrac\delta2 D_{ij}
   =\tfrac12(1-\delta a_j) C_{ij}
     +\tfrac12\mu(1-\delta V_j) C'_{ij}.                              \tag{3}
$$
两权都在 $[(1-\delta)/2,(1+\delta)/2]$ 内。单端点改动避免了两个后验归一化常数的相关问题。

## 宏观分离的两个窗

记 $S_C$ 为[二值弱观测](witness.md#二值弱观测)中的 $R^{-5/2}$ 归一化中心化和。对 $V$ 作观测，该文 (5)、(6) 仍成立。信号上界由 $1/R$ 改为 $2/R$，似然重叠中的 $O_t(R^{-1})$ 不变。次高斯界和联合高斯极限用于 $V$ 与 $q-\alpha V$。因此
$$
 \left|R^{-5}\sum_{ij}\mathbb E C_{ij}\right|\le C/t,\qquad
 \limsup_R\left|R^{-5}\sum_{ij}\mathbb E D_{ij}-b_* I_{A,B}\right|
          \le C/t,\qquad
 I_{A,B}=\int_A\int_B\frac{dx\,dy}{4\pi |x-y|}>0 .                     \tag{4}
$$
这里与下文各和都在 $A_R\times B_R$ 上。第一式对 $S_B(V)$ 用后验方差上界，对 $S_A(q)$ 用无条件方差上界。第二式先在两边换成 $q-\alpha V$，使用其观测后均值的二阶范数趋零，再以第一式的估计方式换回。

取 $t$ 充分大，(3) 左边求和取期望乘 $R^{-5}$ 后上极限至多 $-\delta b_* I_{A,B}/4$。故若 $b_*>0$，对所有充分大二进尺度有
$$
 \boxed{\quad
 \frac1{|A_R|\,|B_R|}\sum_{ij}\mathbb E
             \big[(C_{ij})_-+(C'_{ij})_-\big]\ge c_\delta/R .
 \quad}                                                               \tag{5}
$$
其中 $x_-=\max(0,-x)$。于是至少一个端点选择满足 (2)。这里 (5) 的平均取自真实的弱观测分布，未将符号表误当成独立公平符号。


## 只测两个一次坐标

在相同条件下，还可以把 (2) 中的协方差换成
$\operatorname{Cov}_{\nu^W}(V_i,V_j)$。这时容许两个端点各自再加**至多一个** $1+\sigma\delta V$ 因子，$\sigma\in\{-1,1\}$。甚至只需下列六种选择，按左、右端列出附加因子中的系数，
$$
 (0,0),\quad (\delta,0),\quad(-\delta,0),\quad
 (0,\delta),\quad (0,-\delta),\quad(\delta,-\delta).
$$

为证此，固定观测结果下的 $\mu$，令 $S=V_i,\ T=V_j$，以 $C_{st}$ 表示按 $(1+sS)(1+tT)$ 倾斜后的 $S,T$ 协方差。本节仅在下标中用 $t$ 表示端点因子系数。置 $e$ 为上述六个协方差的负部最大值。则
$$
 \operatorname{Cov}_\mu(S^2,T^2)\le C_\delta (C_{00}+2e).             \tag{6}
$$
事实上 $|C_{00}|\le C_{00}+2e$。记
$B=\operatorname{Cov}_\mu(S^2,T)$，$D=\operatorname{Cov}_\mu(S,T^2)$。只有第一端点改变时，
$$
 \mu(1+sS) C_{s0}
   =\big(1-s\mu^{1+sS}(S)\big) C_{00}+s B .
$$
使用两符号即得 $|B|\le C_\delta(C_{00}+2e)$，对 $D$ 同理。最后取 $s=\delta,t=-\delta$。记 $w=1+s S,v=1+t T$，$Z=\mu(wv)$。直接展开
$$
 Z^2 C_{st}=Z\mu(wS\,vT)-\mu(wS\,v)\mu(w\,vT).
$$
将每个左右乘积的均值写成均值之积加协方差，全部均值乘积相消。$\operatorname{Cov}_\mu(S^2,T^2)$ 的系数恰为 $-Z\delta^2$。其余各项均包含 $C_{00},B,D$ 中的一个，且所有因子一致有界。由 $Z\ge(1-\delta)^2$ 和 $C_{st}\ge-e$ 得 (6)。

以 (6) 对两窗求和再平均。根据后验估计 (5)（[弱观测](witness.md#二值弱观测)中用 $V$ 作信号），$R^{-5}\sum_{ij}\mathbb E C_{00}$ 的绝对值至多 $C/t^2$，这里 $t$ 又是观测强度。由 (4) 第二式，固定足够大的 $t$ 就有
$$
 \frac1{|A_R|\,|B_R|}\sum_{ij}\mathbb E e_{ij}
                         \ge c_{\delta,\nu}/R .
$$
故 $b_*>0$ 会迫使两个一次坐标在上述弱仿射权下出现远距负协方差。不能把这一结论同[严格纵横差](gap.md)混用，后者对未倾斜图给的是纵向协方差的上界。


## 固定相反的两个端点

还可以在观测前就确定两个端点的符号，无须取负部。用上节的记号，$C_{\delta,-\delta}(i,j)$ 仍为按 $(1+\delta V_i)(1-\delta V_j)$ 倾斜后的一次坐标协方差。记 $p_\pm=1\pm\delta\,\nu(V_0)$。则
$$
 \boxed{\quad
 \lim_{t\to\infty}\limsup_R
 \left|R^{-5}\sum_{i\in A_R,j\in B_R}\mathbb E C_{\delta,-\delta}(i,j)
            +\frac{\delta^2 b_* I_{A,B}}{p_+p_-}\right|=0 .
 \quad}                                                               \tag{7}
$$
因此纵向振幅非零会使固定一正一负的两个仿射权给出严格负的平均远距协方差，量级至少 $1/R$。以下解释为何条件均值的微观误差乘上横向核后仍可略去。

### 加权的局部误差

取垂直于 $X,Y$ 的单位轴 $Z$，记
$$
 K^\epsilon_{ij}=\mu(Z_iZ_j),\qquad
 b_i^\epsilon=|\mu(V_i)-\nu(V_0)|+|\mu(V_i^2)-\nu(V_0^2)|.
$$
横核非负，在观测后再任意要求 $V$ 的有限窗事件也有非负的未归一化横核。确实，给定除 $Z$ 以外的坐标后，$Z$ 的符号为零场铁磁 Ising，先在正纵场有限图证明，再传递至局部极限即可。最后一步可先对任意非负连续函数用此事实，再由测度正性扩到 Borel 事件。

对每个固定 $t$，有
$$
 \sup_{i\in D_R}\mathbb E (b_i^\epsilon)^2=o(1),\qquad
 R^{-5}\!\!\sum_{i,j\in D_R}\!\!
 \mathbb E K^\epsilon_{ij}
       \big(b_i^\epsilon+b_j^\epsilon+K^\epsilon_{ij}\big)=o(1).
                                                                    \tag{8}
$$
先看首式。可把远于 $i$ 固定距离 $l$ 的观测替换成该区全部真实自旋，这只增加对局部读数的预测能力。给定外部，内部至多 $O(l^3)$ 个弱观测对原条件律的密度比在 $e^{\pm C_t l^3/R}$ 之间。先送 $R$ 再送 $l$，用平移不变性和[纯态的尾平凡性](../../continuity/glue.md)得首式。

为证余项，沿用[弱观测的高频估计](witness.md#二值弱观测)，信号为 $x_i=(V_i-\nu V_0)/R$。取固定 $l_0=l_0(t)$ 保证高频重叠有该处的一致指数矩。令 $E=\{\|P_{l_0}x\|\le M\}$，$D_\epsilon=\mathbb E_\nu\mathcal L_x(\epsilon)$ 为真实观测相对于公平独立符号的密度。取 $\kappa>0$，分出
$$
 K^g_{ij}=\mathbf1_{\{D_\epsilon\ge\kappa\}}
                    \mu(Z_iZ_j\mathbf1_E),\qquad
                 0\le K^g_{ij}\le K^\epsilon_{ij}.
$$
于是固定 $M,\kappa$ 后，
$$
 \begin{aligned}
 R^{-4}\sum_{i,j\in D_R}\mathbb E (K^g_{ij})^2
 &\le\kappa^{-1}\mathbb E_{\nu\otimes\nu}
 \left[\mathbf1_E\mathbf1_{E'}
   \left(\sum_{i\in D_R} Z_i Z'_i/R^2\right)^2
        \prod_{i\in D_R}(1+t^2 x_i x'_i)\right]\\
 &\le C_{t,M,\kappa}.
 \end{aligned}                                                       \tag{9}
$$
第一步消去一次观测分母，对另一分母用 $\kappa^{-1}$，再对公平符号求积。第二步用 $1+u\le e^u$，低频重叠在截断下至多 $M^2$，高频部分取二阶指数矩即可。$Z$ 的独立副本重叠有统一四阶矩，由[次高斯重叠的行列式估计 (5)](rank.md#高频观测的消去)对整个空间投影并取足够小的固定参数得到。

另一方面，由非负性、$\Pr(D_\epsilon<\kappa)\le\kappa$ 和 $S_D(Z)$ 的四阶矩上界，
$$
 R^{-5}\sum_{i,j\in D_R}\mathbb E(K^\epsilon_{ij}-K^g_{ij})
 =\mathbb E\left[S_D(Z)^2
       \mathbf1_{\{D_\epsilon<\kappa\}\,\cup\,E^c}\right]
 \le C\sqrt{\kappa+\nu(E^c)}.
$$
故在 (8) 第二式中，把所有 $K^\epsilon$ 换成 $K^g$ 的代价至多是上述小量的固定倍。对 $K^g$ 的平方项用 (9)，对含 $b_i^\epsilon$ 的项用 (9) 和 Cauchy，得到 $C_{t,M,\kappa}\sup_i\|b_i^\epsilon\|_2$ 的上界。先送 $R$，再令 $M$ 增大和 $\kappa$ 减小即得 (8)。

### 消去归一化误差

对任意固定的两条二次以下多项式 $u,v$，有
$$
       |\operatorname{Cov}_\mu(u(V_i),v(V_j))|\le C_{u,v} K^\epsilon_{ij}.
                                                                    \tag{10}
$$
事实上在 $\mu$ 下再乘两端各至多一次 $1\pm\delta V$，一次坐标协方差的绝对值由 Lorentzian 收缩至多为新横核，后者由非负性至多是原横核的固定倍。再用本节前的单端和双端展开，双端展开可对等式两边取绝对值，便给出 (10)。

记 $w_i=1+\delta V_i,v_j=1-\delta V_j$，
$$
 F_i=w_i\left(V_i-\frac{\nu(w_i V_i)}{p_+}\right),\qquad
 B_j=v_j\left(V_j-\frac{\nu(v_j V_j)}{p_-}\right).
$$
二者的后验均值分别为 $O(b_i^\epsilon)$、$O(b_j^\epsilon)$，未倾斜均值恰为零。以 $Z_{ij}=\mu(w_i v_j)$ 记分母，逐项展开
$$
 C_{\delta,-\delta}(i,j)
 =\frac{Z_{ij}\mu(F_i B_j)-\mu(F_i v_j)\mu(w_i B_j)}{Z_{ij}^2}
 =\frac{\operatorname{Cov}_\mu(F_i,B_j)}{p_+p_-}
     +O_\delta\left(K^\epsilon_{ij}
            (b_i^\epsilon+b_j^\epsilon+K^\epsilon_{ij})\right).
$$
第二步先减去两边均值之积，纯均值项抵消，每个余项至少带一个跨点协方差。用 (10)、$Z_{ij}\ge(1-\delta)^2$ 及 $|Z_{ij}-p_+p_-|\le C(b_i^\epsilon+b_j^\epsilon+K^\epsilon_{ij})$ 即得。由 (8) 可在两窗的归一化双和中去掉误差。两多项式的二次项系数为 $\delta,-\delta$，故再用 (4) 和对 $S_C(V)$ 的后验方差界，得到 (7)。

# 所有固定中性读数的同一个首方向

研究推导，待复核。三维最近邻自由 XY，$\beta_\chi$，不用 W。设 $U=E_{0,e_1}-EE_{0,e_1}$，$D(R)=\|P_R U\|_2$。由[实际键的相对幂](power.md)，以下各式的单位在每个固定倍率上可比。存在 $\xi>0$，对每个固定半径 $s$ 和支在 $Q_s$ 的内部 $O(2)$ 不变实读数 $V$ 有线性泛函 $\Lambda$，使
$$
 \boxed{\qquad
      \|P_R(V-EV-\Lambda(V)U)\|_2
                 \le C_s R^{-\xi}D(R)\|V\|_\infty .
       \qquad}                                                       \tag{1}
$$
$\Lambda(U)=1$，平移及立方对称不变。对每个**非零**的有限支撑中性整数表 $p$，
$$
                  \boxed{\qquad \Lambda(\cos(p\theta))>0 .\qquad}     \tag{2}
$$
因此在真键外，任意固定荷数、固定长度的中性余弦也有同一个严格正的首项方向。此处不要求已经有一个全格距热场。

## 把最坏尺度退到不动场

取 $d_+<\rho_0<3$，再取 $0<\xi<\xi'$，使 $\rho_0+\xi'<3$ 且 $\xi'$ 严格小于[统一首层间隔](../../../ising-to-o-n/work/xy-cft/oddgain/band.md)。对 $\|V\|_\infty\le1$ 取[逐档正交化](line.md)里的 $c_k,b_k$，改用 $V-EV$ 及 $U$，$P_k=P_{2^k}$，$D_k=D(2^k)$。起始 $k_*$ 只要 $2^{k_*}\ge100(s+1)$。仍有
$$
         |c_{k+1}-c_k|\le C b_k,\qquad
                 b_l D_l\ge b_k D_k\quad(l\le k).                  \tag{3}
$$
后者是取所有 $c$ 的最小距离再用投影嵌套。

若 $2^{\xi k} b_k$ 无界，沿读数可变的反例列取此前最大值 $k\to\infty$。子列上 $Y_{2^k}\to P_*$。由[极限轨道的内端](orbit.md#每条极限轨道的两端)，以下可选趋于无穷的整数 $m=m(k)$ 足够慢，使
$$
      \sup_{m\le j\le C_* m}
            \operatorname{dist}(Y_{2^{k-j}},F)\to0,\qquad m=o(k)
                                                                    \tag{4}
$$
对预定任一 $C_*>1$ 成立。具体先固定 $m$ 逼近对应的有限个负时间，再增大 $m$。

在 $k_*\le l\le k-m$ 中取 $2^{\xi' l} b_l$ 最大的 $l$。由 (3) 及 $D_k/D_{k-m}\gtrsim 2^{-\rho_0 m}$，此最大值至少为
$$
           c 2^{\xi' k} b_k 2^{-(\xi'+\rho_0)m}\longrightarrow\infty .
$$
原来 $k$ 的最大性又给上界 $2^{\xi' k} b_k 2^{-(\xi'-\xi)(k-l)}$，故 $m\le k-l\le C_*m$，取充分大的固定 $C_*$。由 (4) 可令 $Y_{2^l}$ 趋于不动场。此时[主方向分离的反证](line.md#固定场中的矛盾)直接适用，取 $\xi'$ 代 $\xi$，$N_i=1$，起始矩和差分由固定支撑有界性给出。该证明在最大档以前只用 $D_u/D_l\lesssim 2^{\rho_0(l-u)}$，到最大档处才用不动场及首标量定标，两项均由[全尺度结论](power.md)取得。故得矛盾。

于是 $b_k\le C_s2^{-\xi k}$。由 (3)，$c_k$ 有极限 $\Lambda(V)$，尾差仍是同一上界。用单调投影及倍程比较补齐中间半径，得到 (1)。在原格上取一个不动场收敛列，与一对固定互离的外磁窗相配即可读出这个系数。选两枚径向窗，则由[两腿首项](unit.md)、二阶矩和物理上趋于零的位移，$\Lambda$ 在平移与立方群下不变。

## 反过来指定一枚非零荷表

在[局部改路](plant.md#从固定角表到指定真键)中还可以交换 $p$ 和真键。这里只需外测 $q$ 的支撑与 $p$ 不交、总绝对荷数有界。对每个 $\delta>0$ 有
$$
     \operatorname{Cov}(E_{0,e_1},C_q)
           \le C_{\delta,p}\operatorname{Cov}(C_p,C_q)^{1-\delta}.
                                                                    \tag{5}
$$
沿用[边界可见项](../solid/routing.md#只保留边界可见的-fourier-项)，起始小盒留出含 $p$ 的一层余量。对余下的 $h$，$p$ 非零处有 $b_v=0$、$h_v=0$。这一次用普通图整数流 $DP=h-p$，禁式中的界取 $b_v+|p_v|$。由同一闭路选择可行，次数上界只在常数项增加 $O(l\|p\|_1)$。在 $\mathcal L$ 内用
$$
       S_p\prod_{f\in H_l}\cos(P_f d_f\cdot\alpha).
$$
混合方向均被禁式消去。全正与全反剩下的积分为
$$
          2^{-|H_l|}\mathcal L(S_h+S_{2p-h})
                       =2^{-|H_l|}\mathcal L(S_h).
$$
末步只须在 $p_v\ne0$ 的一点积分。故余弦多项式展开和原来的阶乘截断给 (5)。

对两枚归一外窗的实点积 $W_R$ 求和，右端多付 $C g_R^{-\delta}$。沿不动场列，由 (1) 及 $U$ 的严格正首项，$\Lambda(C_p)\ge0$。若为零，则
$$
      cD(R)\le\operatorname{Cov}(U,W_R)
           \lesssim_{\delta,p}g_R^{-\delta}
                                    (R^{-\xi}D(R))^{1-\delta}.
$$
因 $g_R\gtrsim R^{-3/2}$、$D(R)\gtrsim R^{-3}$，取 $\delta$ 充分小即矛盾。这证明 (2)。

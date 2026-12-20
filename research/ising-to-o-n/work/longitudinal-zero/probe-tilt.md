# 一个正函数给出的全纯散度试验

[对称两端矩阵](probe-stop.md#对称的两端矩阵)容许在全纯次数上的任意对称改动。这里把改动限于一个正函数。所得速度每个系数仍带规定的二分号。二阶上界只用真实次数律上的正量，不需要除以某个可能为零的波函数系数。对每个点附加任意非负实数次数也包含在内。

## 倾斜的路径核

沿用[两根相位轴](phase.md)和[探针散度](probe.md)的第一套坐标。第一轴的场为 $2h_i$，第二轴为 $2k_i$，边强度为 $2B_{ij}$，全为非负。次数表 $n=(q_i,p_i)_i$，$\nu_i=q_i+p_i$。单项式模方为 $W(n)$，$E=e^A$ 的系数为 $e(n)$，实际次数律为 $\mathbb P(n)=W(n)e(n)^2/\mathcal Z$。以 $\delta_i$ 表示增加一次 $q_i$。

取正函数 $H(n)$，要求
$$
        \tau_j(n)=\frac{H(n)}{H(n+\delta_j)}-1\ \ge0 .
$$
对游走 $\pi$，$d(\pi)$ 为包含起止点的访问次数表，作为增量时只加在第一轴上。写
$$
 \begin{aligned}
 K_{ij}(n)
      &=\sum_{\pi:i\to j}
          \left(\prod_{\text{沿路边}} B_{ab}\right)
          \frac{H(n+d(\pi))}{H(n)}
                   \prod_a\frac1{(\nu_a+2)_{d_a(\pi)}},\\
 T_{ij}(n)&=\tau_j(n)K_{ij}(n),\qquad
          g_i(n)=\sum_j h_j K_{ij}(n).
 \end{aligned}                                                       \tag{1}
$$
$K$ 在本页始终指该次数核。包括零长路，反向给出 $K_{ij}=K_{ji}$。$H$ 的比值至多一，故固定图上其级数由[全纯次数递推](fock.md#只读总次数的速度)的阶乘估计一致支配。由末步递推，
$$
         (\nu_j+2)(1+\tau_j(n))K_{ij}(n)
             =\mathbf1_{\{i=j\}}+\sum_k B_{jk}K_{ik}(n+\delta_j).
                                                                    \tag{2}
$$
特别地 $T$ 也一致有界，无需要求 $\tau$ 单独有界。

## 两项误差

下文将次数函数作为单项式基下的对角算子，$\partial_j$ 是第一轴全纯偏导。取[对称改动 (4)](probe-stop.md#对称的两端矩阵)中的 $U_{ij}=K_{ij}E$ 于异侧，同侧取零。这里及下式次数函数与向量相乘都是逐系数相乘。所得精确速度为
$$
 \boxed{\quad
  \eta_i V_i
      =g_i E+\sum_{j:\eta_j=\eta_i} T_{ij}\partial_j E
             +\sum_{j:\eta_j=-\eta_i}\partial_j^*(T_{ij}E).
            \quad}                                                   \tag{3}
$$
故 $\eta_iV_i(n)\ge0$ 且
$$
   \sum_i D_i^*V_i=P,\qquad
   \mathcal Z^{-1}\sum_n W(n)e(n)\eta_i V_i(n)
                   =m_i=\mathbb E\,\Re x_i.
$$

为证 (3)，先把 $\eta_i V_i=M_i^*E-\sum_{j:\eta_j=-\eta_i}D_j^*(K_{ij}E)$ 中所有降次项合并。$M_k^*$ 作用于次数 $n$ 时取 $(q_k+1)/(\nu_k+2)$ 乘 $n+\delta_k$ 的系数，故由 (2) 得
$$
 \bigg(M_i^*E+\sum_{j:\eta_j=-\eta_i}\sum_k B_{jk}M_k^*(K_{ij}E)\bigg)(n)
       =\sum_{k:\eta_k=\eta_i}(K_{ik}(n)+T_{ik}(n))
                                  (q_k+1)e(n+\delta_k).
$$
保留 $T_{ik}$ 的一项。对另一项使用
$$
       (q_k+1)e(n+\delta_k)=h_k e(n)+\sum_j B_{kj}e(n-\delta_j).
$$
由 (2)，对每个异侧 $j$ 且 $q_j>0$，这里的边和在 $e(n-\delta_j)$ 前给出
$$
        \sum_k B_{kj}K_{ik}(n)=(\nu_j+1)
                (K_{ij}(n-\delta_j)+T_{ij}(n-\delta_j)).
$$
减掉原来的升次项后只剩 $T_{ij}$ 一项。同侧和异侧的场项合为 $g_i E$，证毕。

## 不用系数比的上界

令 $\alpha$ 允许对两种颜色任意增加次数，写
$$
 T_{ij}^+(n)=\max_{\alpha\ge0,\ |\alpha|_1\le2}T_{ij}(n+\alpha),
 \qquad
 \Lambda_j=1+h_j+k_j+\sum_l B_{jl}.
$$
则有绝对常数 $C$ 使
$$
     \boxed{\qquad
       \frac{\|V_i\|^2}{\mathcal Z}
          \le C\,\mathbb E_{\mathbb P}
                  \left[\left(g_i(n)+\sum_j\Lambda_j T_{ij}^+(n)\right)^2\right].
          \qquad}                                                    \tag{4}
$$
右侧是整个方括号的二阶矩。

给出逐项证明。对固定的 $i$，记 $t_j=T_{ij}$，$t_j^+=T_{ij}^+$。先看 (3) 中的同侧和。用
$\partial_j E=h_j E+\sum_k B_{jk}M_k E$，在 $n$ 的各项只出现 $e(n)$ 和 $e(n-\delta_k)$。平方展开，交项中的两个 $e$ 相乘用两平方的平均控制。在含 $e(n-\delta_k)^2$ 的项中将求和变量改为 $n-\delta_k$，用 $W(n)\le W(n-\delta_k)$ 及 $t_j(n)\le t_j^+(n-\delta_k)$。故这一范数平方除以 $\mathcal Z$ 以
$\mathbb E_{\mathbb P}[(\sum_j\Lambda_j t_j^+)^2]$ 为上界。

对于异侧和，用
$[\partial_j,\partial_l^*]=\mathbf1_{\{j=l\}}(\nu_j+q_j+2)$，得
$$
 \begin{aligned}
 \bigg\|\sum_{j:\eta_j=-\eta_i}\partial_j^*(t_j E)\bigg\|^2
     ={}&\sum_{j,l:\eta_j=\eta_l=-\eta_i}
                \langle\partial_l(t_j E),\partial_j(t_l E)\rangle\\
       &+\sum_{j:\eta_j=-\eta_i}
           \langle t_j E,(\nu_j+q_j+2)t_j E\rangle .
 \end{aligned}
$$
首和使用
$(\partial_l(t_j E))(n)=t_j(n+\delta_l)(\partial_l E)(n)$。同样展开、移位，所需的 $t_j$ 至多平移两次。两个微分分别给 $l,j$ 的场和边强度，故首和除以 $\mathcal Z$ 仍有同一上界。

在末和处理 $q_j$ 时，用
$$
   q_j e(n)=h_j e(n-\delta_j)+\sum_k B_{jk}e(n-\delta_j-\delta_k).
$$
乘 $W(n)e(n)t_j(n)^2$ 求和，两 $e$ 之积再按同样的方法处理，只需至多两次平移。所得上界为
$\mathcal Z (h_j+\sum_k B_{jk})\mathbb E_{\mathbb P}[(t_j^+)^2]$。
$p_j$ 用第二色相同。因为 $\Lambda_j\ge1$，末和除以 $\mathcal Z$ 也由上述二阶矩的固定倍数控制。合并 (3) 三项即得 (4)。所有移位都在未归一的系数和上完成，包含 $e(n)=0$ 处可能出现的代价。

## 非负的附加次数

若各点预先指定 $a_i\ge0$，取
$$
              H(n)=\prod_i\frac{(2)_{\nu_i}}{(2+a_i)_{\nu_i}} .
$$
则 $\tau_i=a_i/(\nu_i+2)$，$K$ 为把 (1) 中的所有 $\nu_i+2$ 改成 $\nu_i+2+a_i$ 后去掉 $H$ 比值的核。因而 $T^+=T$。还可再把 $H$ 乘以 $\prod_i(1+c_i)^{-q_i}$，$c_i\ge0$。这使每次访问再付一个 $(1+c_i)^{-1}$，同时把 $\tau_i$ 换成 $c_i+(1+c_i)a_i/(\nu_i+2)$，仍有 $T^+=T$。这时 (4) 直接只需一个作用于非负源的次数核，
$$
          \frac{\|V_i\|^2}{\mathcal Z}
                    \le C\,\mathbb E_{\mathbb P}
                        \left[\left(\sum_j K_{ij}
                                     (h_j+\Lambda_j\tau_j)\right)^2\right].
$$
增加附加次数能压低长路贡献，但要在相应点加入新的正源。若没有附加次数也没有几何衰减，(3) 只剩 $g_i E$，回到原来的次数速度。

## 用递推截断场项

可以对任意给定正数表 $a_i$，把 (3) 的第一项截到 $g_i\le a_i$，同时保留精确散度。存在逐点最小的、满足下列条件的 $H$，
$$
       H\ge1,\qquad H(n+\delta_j)\le H(n),\qquad
               g_i(n)\le a_i\ \text{ 对每个 }i,n .
$$
这个最小解由正递推给出。以下 $r$ 为迭代步数，置 $H_0=1,F_{i,0}=0$，令
$$
 \begin{aligned}
  F_{i,r+1}(n)&=
        \frac{h_i H_r(n+\delta_i)
                    +\sum_j B_{ij}F_{j,r}(n+\delta_i)}{\nu_i+2},\\
  H_{r+1}(n)&=\max\left(1,\max_i F_{i,r+1}(n)/a_i\right).
 \end{aligned}                                                       \tag{5}
$$
两列依 $r$ 递增，且在两种次数的每个坐标上都不增。写
$$
         b_i=\frac{h_i+\sum_j B_{ij}a_j}{a_i}.
$$
因 $F_{j,r}\le a_j H_r$，每一步有
$$
        H_{r+1}(n)\le\max\left(1,\max_i
                      \frac{b_i}{\nu_i+2}H_r(n+\delta_i)\right).
$$
因此 $H_r(n)$ 的一致上界为
$$
        \prod_i\prod_{l=\nu_i+2}^\infty\max(1,b_i/l);
$$
只有有限个因子不同于一，直接按上式归纳即证。于是可取点态极限 $F_i,H$。对 $F_i$ 作首步迭代，余项由该上界和路径阶乘消去，给出 $F_i(n)=H(n)g_i(n)$，这里用的就是 (1) 的同一核。若有其它符合条件的 $\widehat H$，则 $\widehat H$ 与 $\widehat F_i=\widehat H\widehat g_i$ 满足 (5) 第一行的等式和第二行向上的不等式，逐步比较即得最小性。

特别在 $H(n)>1$ 处必有至少一项 $g_i(n)=a_i$。取 $a_i=1$ 时，由 (3) 的逐项正性与一阶公式，
$$
          \mathbb E_{\mathbb P} g_i^2\le\mathbb E_{\mathbb P}g_i\le m_i .
                                                                    \tag{6}
$$
这不要求场强有一致上界。

须区分 (5) 所截的量与 (4) 后面那一项。前者以固定场 $h$ 作源，沿路更新当前次数。后者即便去掉上邻最大值，$\sum_j\Lambda_j\tau_j(n)K_{ij}(n)$ 也须在整条路中固定**起始**次数 $n$ 所给的 $\tau_j(n)$。把它在首步后改成 $\tau_j(n+\delta_i)$，一般不保持等式。

另有一类便于处理上邻的选择。若 $H$ 是单项式 $z^n$ 关于一个非零有限正测度的积分，且其所有坐标 $z$ 在 $[\varepsilon,1]$ 内，$\varepsilon>0$，则
$$
                       T^+_{ij}\le \varepsilon^{-4}T_{ij}.
$$
确实 $H(n)-H(n+\delta_j)$ 逐坐标不增，因差写成积分时多乘非负的 $1-z_{j,1}$。同时 $H(n+\alpha)\ge\varepsilon^{|\alpha|_1}H(n)$。由 $\tau_j$ 的分子分母分别比较，及 (1) 每条路的分子分母分别比较，各损失至多 $\varepsilon^{-|\alpha|_1}$。尚未证明 (5) 产生这样的矩表示。

## 在内带上

对[两根相位轴的柱样本](phase.md#在自由柱上)，在每套坐标各自使用 (4)。以 $C_i^L(n)$ 表示其左轴的 $g_i+\sum_j\Lambda_jT_{ij}^+$，$C_i^R$ 类似。固定中心若有该页的异常，则对任意两套正函数都必须有
$$
  \overline{\sum_{i\in I}\rho_i
       \left(\mathbb E_{\mathbb P^L}[(C_i^L)^2]
                 +\mathbb E_{\mathbb P^R}[(C_i^R)^2]\right)}
            \ \ge\ c' n^2\gamma .
$$
此处 $n$ 是柱距离，横线按剩余半径环境取平均。允许给定环境后再可测地选择函数。两笔代价都只在内带按 $i$ 求和，但 $C_i$ 的定义仍读整图的 $j$。这也说明只选常数附加次数而将新增正源忽略，不能由 (4) 获得排除异常的结论。

若两侧都用 (5) 的 $a_i=1$，则由 (6) 和[柱上两端响应总量](phase.md#在自由柱上)，这里的 $C_i$ 可以只保留 $\sum_j\Lambda_j T^+_{ij}$，下界常数作固定缩小即可。更精确地，按 (3) 置
$$
                 B_i=\eta_i V_i-g_i E .
$$
仍有
$$
   B_i(n)\ge0,\qquad
   \mathcal Z^{-1}\sum_n W(n)e(n) B_i(n)\le m_i,\qquad
   \overline{\sum_{\text{两轴}}\sum_{i\in I}
                        \rho_i\|B_i\|^2/\mathcal Z}
                  \ge c'' n^2\gamma .
$$
最后一式用 $\|V_i\|^2\le2\|g_i E\|^2+2\|B_i\|^2$。因而异常时，即使已把实际场项截到一，两个移位项也必须承担足够大的二阶代价。这一截断还未给出这两项与 (6) 同阶的上界。

还可只在内带截断。给定任意 $1\le d_n=o(b_n)$，内带上取 $a_i=d_n$，其余各点取大于不倾斜时 $g_i(0)$ 的有限数。用 $\phi_i(\omega)$ 表示不倾斜时的 $g_i(\omega)$，则 $\phi_i$ 对所有次数递减，且 $g_i\le\phi_i$。在任何表上 $H(\omega)>1$ 必有内带的某个 $j$ 满足 $g_j(\omega)=d_n$。因 $H$ 对两轴次数均不增，若某个 $T_{ij}^+(\omega)>0$，必有 $H(\omega)>1$。于是 (4) 的移位代价下界还能写作
$$
 \overline{\sum_{\text{两轴}}\mathbb E_{\mathbb P}
    \left[
       \mathbf1_{\{\max_{j\in I}\phi_j(\omega)\ge d_n\}}
       \sum_{i\in I}\rho_i
          \left(\sum_j\Lambda_j T_{ij}^+(\omega)\right)^2
    \right]}\ \ge\ c''' n^2\gamma .
$$
式中以 $\omega$ 记次数表。理由是 (6) 右侧改为 $d_n m_i$ 后，按[柱上的响应界](phase.md#在自由柱上)对内带求和仍为 $o(n^2\gamma)$。这里的触发点 $j$ 与代价所在点 $i$ 不必相同，逐点的一阶上界并不能直接控制这个最大值事件。

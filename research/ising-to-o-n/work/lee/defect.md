# 有序相的二阶矩亏损与双层增边

取三维最近邻 XY，固定有序温度 $m>0$，记号见[频率微分方程](logistic.md)和[非齐次弱场极限](resolvent.md)。本页将是否在弱场极限中保留全部正场刚度改写成一个**有限场区间**上的正量积分。结论不预设正场质量与二阶矩倒数可比，也没有假定纵向磁化率的幂律。

设 $0<k<1$，$s=4\sin^2(k/2)$，以下 $P_h,\varepsilon_h,q_h$ 的频率参数均为 $k e_1$。置
$$
 b(k)=q_{k^2}(k)=\frac{k^2}s\left(\frac1{P_{k^2}}-1\right).
$$
用 $A=A(k)$ 表示任意趋于无穷且 $kA\to0$ 的函数。则
$$
 \boxed{\quad
 \frac\rho m-b(k)=\frac1s\int_{k^2}^{kA}\varepsilon_h(k e_1)\,dh+o(1).
 \quad}                                                              \tag{1}
$$
下端 $k^2$ 可以改成任意固定正常数倍。特别地，右侧积分除以 $s$ 有界。

## 识别积分

由[吸收质量下界](../large-charge/absorption.md)有 $m_T(h)\ge c h$ 对 $0<h\le1$ 成立。取[轴向几何谱](goldstone.md#横向核的旋转和轴谱)，写 $P_h=\int(1+s\ell)^{-1}d\pi_h(\ell)$。谱的支撑满足 $0\le\ell\le C/h^2$，均值为 $\rho(h)/(hM(h))$。因此
$$
 \frac{\rho(h)}{M(h)(1+Cs/h^2)}
 \le q_h(k)\le\frac{\rho(h)}{M(h)},\qquad
 P_h=\frac1{1+s q_h(k)/h}.
$$
首个不等式把取平均时的权 $(1+s\ell)^{-1}$ 从下估计，上界用权随 $\ell$ 不增。故 $q_{kA}(k)\to\rho/m$，且全积分区间上 $P_h\ge c$。

直接积分[频率恒等式](logistic.md#频率微分方程)给
$$
 q_{kA}(k)-b(k)=\int_{k^2}^{kA}
 \frac{\varepsilon_h-a_h(1-P_h)}{sP_h^2}\,dh.
$$
含 $a_h=h M'(h)/M(h)$ 一项的绝对值至多
$C\int_0^{kA} M'(h)/M(h)\,dh=o(1)$，这里用了 $1-P_h\le Cs/h$。
故带 $P_h^{-2}$ 的正项积分有界。在 $h\ge B k^2$ 时 $|P_h^{-2}-1|\le C/B$，而在下端到 $B k^2$ 的积分对每个固定 $B$ 都由 $\sup_k\varepsilon_h\to0$ 趋零。先令 $k\downarrow0$ 再令 $B\to\infty$，即得 (1)。

## 双层的同相角响应

取同一个有限自由盒的两个独立副本，逐点以强度 $\gamma\ge0$ 连接，即加 $\gamma\sum_x s_x\cdot s'_x$。两层施加同一个强度 $h$ 的场并使用同一个角速度 $f$。将场方向换为 $t f_i$，记负对数配分在 $t=0$ 的二阶导数为 $V_{\Lambda,h,\gamma}(f)$。置
$$
 \mathcal V_{\Lambda,h,\gamma}(k)=
 \frac{V_{\Lambda,h,\gamma}(\cos(kx_1))+
       V_{\Lambda,h,\gamma}(\sin(kx_1))}{2|\Lambda|}.
$$
由[实角 Rayleigh 单调性](phase/rayleigh.md)及将场角移往普通边的变换，
$$
 0\le\mathcal V_{\Lambda,h,0}(k)\le
 \mathcal V_{\Lambda,h,\gamma}(k)\le\beta s,\qquad
 \boxed{\quad\lim_{\Lambda\uparrow\mathbb Z^3}
 \left.\partial_\gamma\mathcal V_{\Lambda,h,\gamma}(k)\right|_{0}
 =M(h)^2\varepsilon_h(k e_1).\quad}                                     \tag{2}
$$
这里先在有限图求导。确实，对 $\gamma$ 微分后两层分开，对应点点积就是各自旋均值模长的平方。由[两个角标签偏导](logistic.md#两个角标签偏导)，其值在实角 $tf$ 时为
$$
 p_i(\mathrm i t)q_i(\mathrm i t)=m_i^2(1-t^2 v_i(f))+O(t^4).
$$
取负二阶导、相加并除以双层体积即得 (2)，内点极限利用固定 $h$ 下的指数尾，如[方差消失](logistic.md#方差消失)。特别地 (1) 可等价地将被积函数换为 (2) 的导数极限再在积分前乘 $1/m^2$，因为积分非负、有界，且 $M(h)\to m$ 在该区间上一致。

双层压力在 $\gamma=0$ 的二阶导数也有直接公式。用 $p_{\Lambda,h}(\gamma)$ 表示场角均为零时对数配分除以**单层**体积，则
$$
 \lim_{\Lambda\uparrow\mathbb Z^3} p_{\Lambda,h}''(0)
 =2M(h)^2 M'(h)+\sum_x\big(K_h(x)^2+C_h(x)^2\big)=o(h^{-1}).
                                                                         \tag{3}
$$
等号把独立层的点积协方差展开即可。对最后一步，$hM'(h)\to0$，且 $K_h^2\le C_h(C_h+2M(h)^2)$ 由[两次独立配对](partner.md#两次独立配对)给出。式 (3) 只在同相零角下成立。它不控制 (2) 的角曲率导数在 $\gamma$ 变化后的下降。

## 全序列的一致可积判据

以下条件等价。

1. 当 $h\downarrow0$ 时，概率律 $\pi_h$ 下的 $h\ell$ 一致可积。
2. 当 $h\downarrow0$ 时，终点律 $h K_h(x)/M(h)$ 下的 $h|x|^2$ 一致可积。
3. $b(k)\to\rho/m$。
4. (1) 的积分为 $o(k^2)$。
5. [弱场极限](resolvent.md)的每个子列算子都是 $D=-(\rho/m)\Delta$。

对任意 $R\to\infty$，令 $h=R^{-2}$。按弱场定理选子列，使 $h\ell$ 的分布趋于 $\pi$，终点 $x/R$ 的分布趋于 $\nu$，并得到符号 $\phi$。有
$$
 \int |x|^2\,d\nu(x)=6\int\ell\,d\pi(\ell),\qquad
 \lim b(1/R)=\phi(1),\qquad
 s\longmapsto\phi(s)/s\ \text{不增},\quad
 \phi'(0+)=\int\ell\,d\pi\le\rho/m .
$$
首式由轴向特征函数的二阶差商得到，可用 Fatou 先证二阶矩有限，再以二次上界作支配收敛。原律的对应均值分别趋于 $6\rho/m$ 与 $\rho/m$，故条件 1、2 都等价于每个子列的 $\phi'(0+)=\rho/m$。这里只有在对**所有子列**提出这个要求后，才可得条件 5。

具体地，若某一子列 $\phi(1)<\rho/m$，把尺度改为 $\lambda R$，其中 $\lambda>0$ 固定。由[常场频率响应](logistic.md)及缩放，新的符号为 $\lambda^2\phi(s/\lambda^2)$。让 $\lambda\downarrow0$，极限为 $c s$，其中 $c=\lim_{t\to\infty}\phi(t)/t\le\phi(1)<\rho/m$。在可数个正有理参数上取对角子列，并要求 $\lambda R\to\infty$，再用弱场紧性和连续性，得到实际子列符号 $c s$，违反导数等号。故条件 1 推出条件 3。反过来若 $\phi(1)=\rho/m$，则加权平均在 $s=1$ 与 $s=0$ 相等，只能是单点谱 $\pi=\delta_{\rho/m}$，得到条件 5。条件 5 显然给导数等号，条件 3、4 的等价见 (1)。

该判据关注 $P_h\to1$ 的端点。即使这五项成立，仍须识别 $P_h\to0$ 的端点才能得到 $\rho A_T=m^2$。仅有 $\varepsilon_h=o(k^2/h)$ 在 $h\gg k^2$ 的一致界也不直接推出条件 4，因为场区间的对数长度发散。

## 固定实角的等价判据

取**任意固定** $0<t<\pi/4$，令 $f$ 在 $\cos(kx_1),\sin(kx_1)$ 两个函数上取值。每点外场均为模长 $h$、实角 $tf_x$。记
$$
 w_i(f)=e^{-\mathrm i t f_i}\langle z_i\rangle_{tf},\qquad
 U_{\Lambda,h}(k,t)=\sum_f\overline{m_i(h)^2-|w_i(f)|^2}.
$$
取有限自由盒，横线为其内点的空间平均（包括边界层），$m_i(h)$ 是同盒的齐次场读数。每项非负，因任意外部角时单点均值的模不超过同向时均值，见[任意电荷比较](../continuity/order.md#正边界的极端性与四单位电荷)。有
$$
 \boxed{\quad
 \frac\rho m-b(k)
 \le \frac1{m^2 t^2s}\limsup_{\Lambda\uparrow\mathbb Z^3}\int_{Bk^2}^{kA} U_{\Lambda,h}(k,t)\,dh
       +O_t(1/B)+o_{k\downarrow0}(1)
 \quad}                                                              \tag{4}
$$
对每个固定 $B\ge1$ 成立。上一节五项等价条件还等价于
$$
 \limsup_{B\to\infty}\limsup_{k\downarrow0}
       \frac1s\limsup_{\Lambda\uparrow\mathbb Z^3}\int_{Bk^2}^{kA} U_{\Lambda,h}(k,t)\,dh=0 .                          \tag{5}
$$
因此允许一直保留非零实角，无需先测角度导数。

**证明。** 所有实角读数先在有限盒计算。令 $D_h(t)$ 为齐次零角与上述实角之间的对数配分差，按单层体积除过，并对两个 $f$ 求和。则
$$
 \partial_h D_h(t)=\sum_f\overline{m_i(h)-\Re w_i(f)}\ge0.
$$
设 $V_h=\mathcal V_{\Lambda,h,0}(k)$。有
$$
 \frac{h^2}{2|\Lambda|}\sum_{f,i,j} K_h(i,j)
    [1-\cos(t(f_i-f_j))]
 \le D_h(t)\le \tfrac12 t^2 V_h .                                      \tag{6}
$$
上界为[实角二次上界](../continuity/cumulant.md#四阶张量)。下界用[标记开路](screen.md#任意源的不等式)对角度从零积分到 $t$。在角度 $a\in[0,t]$ 时，$c_{ij}=\cos(a(f_i-f_j))$ 均不增，沿每条标记路的余图配分比相对于零角的倍率
$$
 R_p=\frac{Z_p(a f)/Z_p(0)}{Z_{\mathbf1}(a f)/Z_{\mathbf1}(0)}\ge1
$$
由[实角 Rayleigh 比较](phase/rayleigh.md)给出。把每个倍率从下放为一即得 (6)。

同样将单个 $z_i$ 的外腿接到所遇的场端，得到
$$
 w_i(f)=h\sum_j K_h(i,j) R_{ij} e^{\mathrm i t(f_j-f_i)},\qquad R_{ij}\ge1 .
$$
这里 $R_{ij}$ 是上述倍率在从 $i$ 至 $j$ 的零角标记路上的平均，分母为零的项忽略。确实配对展开中带 $z_i$ 的开放迹与末端单位方向的内积恰为 $e^{\mathrm i t f_j}$，其余路径仍用实角配分。若先将 $R_{ij}$ 改为一，右端与 $m_i(h)$ 的差在热力学深内点至多为
$$
 C_t\left(1-P_h(k e_1)\right)+o_\Lambda(1).
$$
实部和二次余项用 $(f_j-f_i)^2\le2(1-\cos(k(j-i)_1))$，虚部一次项用齐次核对正弦、余弦的卷积公式。固定 $h,k$ 时内点误差由齐次指数尾和局部矩收敛保证。因新增权均非负，且每个实部因子至少为 $\cos(2t)>0$，$\Re w_i\le m_i$ 使恢复 $R_{ij}$ 的总误差也至多为这个量的常数倍。因此
$$
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 \sum_f\overline{|m_i(h)-w_i(f)|^2}\le C_t s^2/h^2 .
$$
在固定 $k,B,A$ 的积分中先过盒极限，逐项有界即可。用
$m_i^2-|w_i|^2=2m_i(m_i-\Re w_i)-|m_i-w_i|^2$
并由 (6)、$V_h\le\beta s$ 及 $\partial_hD_h\ge0$ 将 $m_i$ 换为 $m$，得到
$$
 \int_{Bk^2}^{kA} U_{\Lambda,h}(k,t)\,dh
 =2m[D_{kA}(t)-D_{Bk^2}(t)]+O_t(s/B)+o_k(s)+o_\Lambda(1).
$$
各误差按先热力学极限、再 $k\downarrow0$ 解释。

在上端 $h=kA$，(6) 的两界相差 $o_k(s)+o_\Lambda(1)$。确实误差至多为常数乘 $k^4 h^2\sum_x x_1^4 K_h(x)$，几何谱的四阶矩为 $2\ell+24\ell^2$，用 $\ell\le C/h^2$ 及均值 $O(1/h)$ 得 $O(k^4/h^2)=o(s)$。另一方面 $V_h$ 的热力学极限为 $hM(h)(1-P_h)=s M(h)P_h q_h(k)$，在上端除以 $s$ 趋于 $\rho$，在下端除以 $s$ 至多 $m b(k)+o_k(1)$，后者由固定 $B$ 倍场的[频率响应](logistic.md)得出。故 (4) 成立。

若上一节的一致可积成立，下端 $h=B k^2$ 时 (6) 两界之差除以 $s$ 的上极限随 $B\to\infty$ 趋零。只需将误差放为
$C_t h\,\mathbb E[x_1^2\min(1,k^2x_1^2)]$
于相应终点律下，使用 $k^2=h/B$。又下端的 $q_h(k)=b(k)+o_k(1)$ 趋于 $\rho/m$，$P_h=1+O(1/B)$，从而得到 (5)。反向用 (4) 和 $b(k)\le\rho(k^2)/M(k^2)$ 即可。

## 固定实角读数的精确上下极限

将 (4) 右侧主项记为 $I_B(k,t)$，保留 $m^2t^2s$ 的归一化。实际上
$$
 \boxed{\begin{aligned}
 \lim_{B\to\infty}\limsup_{k\downarrow0}I_B(k,t)
 &=\rho/m-\liminf_{k\downarrow0} b(k),\\
 \lim_{B\to\infty}\liminf_{k\downarrow0}I_B(k,t)
 &=\rho/m-\limsup_{k\downarrow0} b(k).
 \end{aligned}}                                                      \tag{7}
$$
关键是保留下端的四次误差所测的**两个**频率。由 (6) 和
$\sum_f(f_i-f_j)^4\le 4(1-\cos(k(i-j)_1))^2$，
$$
 0\le\tfrac12 t^2 V_h-D_h(t)
 \le\frac{t^4 h M(h)}{12}
 \left[2(1-P_h(k e_1))-\tfrac12(1-P_h(2k e_1))\right]+o_\Lambda(1).
$$
右侧用 $x^2/2-1+\cos x\le x^4/24$ 和倍角公式。在 $h=B k^2$，两个频率分别作固定倍数 $B,B/4$ 的场比较，得
$$
 \begin{aligned}
 I_B(k,t)&\ge \rho/m-b(k)-O_t(1/B)-o_k(1),\\
 I_B(k,t)&\le \rho/m-(1-t^2/3)b(k)-(t^2/3)b(2k)
                      +O_t(1/B)+o_k(1).
 \end{aligned}
$$
因为 $0<t^2/3<1$，上下两式直接给出 (7) 第一行。第二行的下界也直接得到。取 $b(k)$ 趋于上极限的一列，改读 $k/2$，由[二进比较](resolvent.md#二进尺度上的单质量极限)知 $b(k/2)$ 仍趋于同一个上极限。因此得到第二行的上界。两行都不要求固定实角配分已经有热力学极限。

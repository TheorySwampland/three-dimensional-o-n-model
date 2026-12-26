# 用零场格点能量的方差扣除热响应费用

**研究推导，待复核。** 三维最近邻各向同性单位球面，$N\ge3$ 固定。逆温度在正紧区间内。沿用[负部估计](budget.md)的零场压强 $p(\beta)$、曲率测度 $\mu=p''$、正场压强 $p(\beta,h)$、增压 $P$、磁化 $M$ 和最近邻响应 $3d=\partial_\beta P$。令
$$
   U_x=\tfrac14\sum_{ij\text{ 为 }x+[0,1]^3\text{ 的棱}}s_i\cdot s_j,
   \qquad X_x^\square=\tfrac18\sum_{v\in\{0,1\}^3}X_{x+v} .
$$
先在零场偶周期局部极限 $\pi_\beta$ 读取以下数。上确界遍历非空有限点集 $B$，
$$
   H_0(\beta)=\sup_B \frac1{|B|}
        \operatorname{Var}_{\pi_\beta}\sum_{x\in B} U_x,\qquad
   \nu=\mu-H_0(\beta)\,d\beta .
$$

## 结论

$\nu$ 为非负测度，支撑在 $\mathcal Z=\{m=0,\ S=\infty\}$。有 $H_0\ge c>0$，在几乎处处的温度还有
$$
        H_0(\beta)=\sum_x
           \operatorname{Cov}_{\pi_\beta}(U_0,U_x)
                        \quad\text{且绝对可和}.                    \tag{1}
$$
零场压强的曲率包含多少不能由 (1) 读出的量，目前未知。以下全部上极限为测度意义，指对任意非负连续紧支函数积分后成立。$b=b_\beta(t)$ 由 $P_\beta(b)=t$ 确定。则
$$
  \boxed{\begin{aligned}
     \limsup_{h\downarrow0}\frac{(\partial_\beta M)^2}
                                      {\partial_h M}\,d\beta
                &\le\nu,\\
     \limsup_{h\downarrow0}\frac{9d(\beta,h)^2}{h M_\beta(h)}\,d\beta
                &\le\nu,\\
     \limsup_{t\downarrow0}t\left|\partial_\beta\log b_\beta(t)\right|^2
                                           \,d\beta
                &\le\nu .
  \end{aligned}}                                                     \tag{2}
$$
更具体地，令 $n(\beta)$ 为 $\nu$ 的绝对连续部分的密度，$A_\beta(h)=h M_\beta(h)-P_\beta(h)$。在几乎处处的温度，
$$
       \boxed{\qquad
          \limsup_{h\downarrow0}\frac{9 d(\beta,h)^2}{2A_\beta(h)}
                                \le n(\beta) .
              \qquad}                                              \tag{3}
$$
这说明在 $m=0$ 的发散点，即使零场比热为正，若温度曲率已由 (1) 全部读出，热响应仍有 $d=o(\sqrt{A})$。此推论只用于下文规定的曲率密度点。

## 立方体的全部线性组合

对 $h>0$，记
$$
   C_{\beta,h}(\lambda)=p_{\beta\beta}+2\lambda p_{\beta h}
                                         +\lambda^2 p_{hh},\qquad
   L(\beta,h)=\inf_{\lambda\in\mathbb R} C_{\beta,h}(\lambda).
$$
正场二阶导数都是对应的零动量协方差，见[立方体能量与跨尺度平方和](../../../ising-to-o-n/work/phase-diagram/shell.md#转移表示与动量范围)。这里 $p_{hh}>0$ 可直接用棋盘子格条件方差。对任意实 $\lambda$ 及有限 $B$，
$$
     C_{\beta,h}(\lambda)\ge
       \frac1{|B|}\operatorname{Var}_{\beta,h}
                    \sum_{x\in B}(U_x+\lambda X_x^\square).          \tag{4}
$$
确实两种读数关于三种立方体中面均对称，其平移和分别给总能量和总磁化。取任一轴作转移方向，线性组合仍有宽一的反射正性表示。故其协方差 Fourier 变换在该坐标上随动量绝对值不增。具体地正时间层求和加反向层后，除零层外是
$$
                    2\frac{\cos q-z}{1-2z\cos q+z^2},
                    \qquad 0\le z\le1
$$
对正测度积分，$q$ 是该轴动量，$z$ 是转移谱参数。用[轴向谱密度](../../../ising-to-o-n/work/phase-diagram/shell.md#可和谱密度的轴向估计)中的 Abel 极限及正场可和性即可。因此最大值在零频率，用 Parseval 得 (4)。

对每个 $\beta$ 有
$$
       \liminf_{h\downarrow0} L(\beta,h)\ge H_0(\beta).             \tag{5}
$$
若 $m=0$，即使同时 $\beta'\to\beta$ 也有 $\liminf L(\beta',h)\ge H_0(\beta)$。固定 $B$，在 (4) 右边直接取 $\lambda$ 的下确界。局部极限是零场平移不变态，按[无磁化时的使用范围](../../input/README.md)可识别为旋转不变的 $\pi_\beta$。此时混合协方差消失，纵向块和方差严格正，故右边的下确界趋于 $U$ 的块方差除以 $|B|$。再取上确界。若 $m>0$，最优 $\lambda=-p_{\beta h}/p_{hh}$ 趋零，因为[有序点的磁化温度导数](../response/distance.md#有序分支上所有长键的实际场响应)有有限极限而[纵向磁化率](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md#结论)发散。用此 $\lambda$ 在 (4) 作局部极限，$U$ 的全部矩与零场参考态相同，得 (5)。

正场压强收敛使 $p_{\beta\beta}(\beta,h)d\beta$ 弱收敛到 $\mu$。由 $L\ge0$、(5) 及 Fatou 得 $H_0 d\beta\le\mu$，且 $p_{\beta\beta}-L=p_{\beta h}^2/p_{hh}$ 给 (2) 首行。$H_0$ 的正下界可在大立方盒内条件于一个子格，盒内另一子格的每个内点有六个邻点，给出的条件方差至少为邻点和模平方乘常数。后者的平均至少为六，由零场点积二点非负即可。

## 零场的实际格点和

对正场的立方体能量协方差 $C_h(x)$，由[跨尺度和 (3)](../../../ising-to-o-n/work/phase-diagram/shell.md#可和谱密度的轴向估计)有
$$
             \sum_x |C_h(x)|\le C p_{\beta\beta}(\beta,h).
$$
确实位移最大坐标为 $r\ge1$ 时，沿该轴中间的反射 Cauchy 使绝对值至多 $C_h(r e_1)$。该轴值不增，按二进壳相加即可。有限小距离可由正场比热的一致正下界吸收。按温度在任一紧区间积分，先对固定格点作局部极限再用 Fatou，得零场的绝对可和性在几乎处处成立。

在绝对可和的点，大立方体方差除以体积趋于 (1) 右端。反向不等式可直接对零场的 $U$ 用 (4) 的 Fourier 单调性证明。零场的反射正性由偶周期局部极限得到，已有绝对可和性保证极限连续。故有 (1)。在可和开集上由[一致指数尾](../disorder/stable.md)及压强局部解析性，(1) 就是零场比热。在有序开集上同样成立，见[有序能量谱 (2)](../thermal/kernel.md#结论)。两处都可在紧子区间使用，故 $\nu$ 只留在 $\mathcal Z$。

## 固定场与等增压线

从零到 $h$ 积分混合导数并作 Cauchy，
$$
     \frac{9d(\beta,h)^2}{h M_\beta(h)}
          \le \frac1h\int_0^h\frac{p_{\beta h}(\beta,u)^2}
                                         {p_{hh}(\beta,u)}\,du.
$$
这里先从正下端积分，送到零时 $\int_0^h p_{hh}=M_\beta(h)-m(\beta)$。用 (2) 首行得第二行。

对等增压场 $b=b_\beta(t)$，直接把[等增压线 (6)](strip.md#等增压线的导数平方)中留下的二阶型写出。沿温度取分布导数，
$$
    t\big[(\log b)''+|(\log b)'|^2\big]
       =\frac{t}{b M_\beta(b)}
          \left[\mu-C_{\beta,b}(b')\,d\beta\right].                \tag{6}
$$
确实 $p(\beta,b)=p(\beta)+t$，$b$ 为 $C^1$ 且 $b'$ 局部有界变差，乘积法则可用。系数在 $[1/2,1]$。写 $\mu=\mu_s+v\,d\beta$，右端至多为
$$
                 \mu_s+[v-L(\beta,b)]_+\,d\beta .
$$
$\mu_s$ 是奇异部分。由 (5) 和上界 $v$ 的可积性，右端的上极限至多为 $\nu$。又 $t\le b\le C\sqrt t$，故 $t(\log b)''$ 在分布意义趋零，得到 (2) 末行。对非负光滑紧支测试先证即可，局部质量有界给连续测试的版本。

## 在一个曲率密度点

先取 $m=0$，且 $\mu$ 在 $\beta$ 有有限的左右共同密度 $v$，$H_0(\beta)\le v$。沿从 $(\beta,h)$ 到 $(\beta+\sigma r,0)$ 的直线，二阶型至少是 $r^2 L$。在此段由 (5) 的联合下极限，$L\ge H_0(\beta)-o(1)$，误差在 $r,h\to0$ 时一致。用[支撑面 (7)](budget.md#温度窗内实际负部的上界)的推导，沿线多保留这一个二阶项，得
$$
    3\sigma r d(\beta,h)
       \le A_\beta(h)+p(\beta+\sigma r)-p(\beta)-\sigma r p'(\beta)
                       -\tfrac12 r^2 (H_0(\beta)-o(1)).
$$
可先积分到正场的内点再取端点极限。中间的零场余项为 $(v+o(1))r^2/2$。选取响应同号的 $\sigma$，固定 $a>0$ 取 $r=a\sqrt{A_\beta(h)}$，即有
$$
           \limsup_{h\downarrow0}\frac{3|d|}{\sqrt{A_\beta(h)}}
                    \le a^{-1}+\tfrac a2(v-H_0).
$$
对全部 $a$ 取下确界得 (3)。在有序开集上 $d=O_\beta(h)$，而 $A_\beta(h)=\int_0^h u p_{hh}(\beta,u)du\gtrsim_\beta h^{3/2}$，由同一[纵向磁化率](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md#结论)即可。故那里 (3) 的左侧为零。

## 哪些温度能达到负部积分上界

仍取 $m=0$ 的温度。写
$$
    a(\beta)=\liminf_{h\downarrow0}h^{-16/11}P_\beta(h),\qquad
    c(\beta)=\limsup_{h\downarrow0}h^{-16/11}P_\beta(h).
$$
在 $\mathcal Z$ 上 $a\ge c_0>0$。令 $E=\{\beta\in\mathcal Z:a(\beta)<c(\beta)\}$。则在任一紧区间 $J$，
$$
    \boxed{\qquad
      \limsup_{h\downarrow0}
          h^{8/11}\int_{J\cap\mathcal D_N}\overline V(\beta,h)\,d\beta
         \le \frac{\sqrt 2}{3}
            \int_{J\cap E}\sqrt{\frac{n(\beta)}{a(\beta)}}\,d\beta .
             \qquad}                                               \tag{7}
$$
$\overline V=[-d]_+/P$。这要求若[抽象压强的例子 (2)](oscillation.md#两个限制)的负部量级在实际发散集上出现，则正测度的温度必须同时有未由零场格点和读出的比热，且弱场幂归一后的幅度不收敛。

先说明可以在积分中用点态上极限。取[中心极大函数](level.md#不限倍数的变化) $D(\beta)$。用上节直线估计但略去 $L$，取 $r=\sqrt{P/D(\beta)}$，由 $A\le P$ 得 $|d|/\sqrt P\le C\sqrt D$。右端局部可积。故发散集上乘 $h^{8/11}/\sqrt P$ 后仍有可积支配。由 (3) 在 $a<\infty$ 的部分直接给右侧被积式，$a=\infty$ 和有序点给零。

只需再证在 $a=c<\infty$ 的部分几乎处处 $d=o(h^{8/11})$。在此集合上取任意逼近其测度的紧子集，使极限连续且收敛一致。这由 Lusin、Egorov 及正场连续性得到，控制所有小 $h$ 时可先对有理场取上确界。取紧子集的密度点 $\beta$，同时 $D(\beta)<\infty$。对固定 $\delta>0$，在两侧各选一个仍在该子集的点 $\gamma$，满足
$$
         \delta h^{8/11}\le |\gamma-\beta|\le2\delta h^{8/11}.
$$
$P_\gamma(h)-P_\beta(h)=o(h^{16/11})$，而同一场的压强支撑面给
$$
    3(\gamma-\beta)d(\beta,h)
      \le P_\gamma(h)-P_\beta(h)
                       +p(\gamma)-p(\beta)-(\gamma-\beta)p'(\beta).
$$
末项的余量至多 $C D(\beta)\delta^2 h^{16/11}$。因此 $|d|/h^{8/11}$ 的上极限至多为 $C D(\beta)\delta$。令 $\delta\downarrow0$ 即得。

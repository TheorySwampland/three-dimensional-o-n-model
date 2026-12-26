# 有窗积分的逐站对数比较

**研究推导，待复核。** 取 GG 的[原质量积分密度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L121-L134)。在实强凸条件下，它有与总体积无关的局部比较，允许平移各自由角窗。下页将用它在父标量为零时逐站接合父角的全部依赖。

## 质量积分

$y$ 为有限格上的实标签，按站点分组，$y_x$ 含 $n_x=O(1)$ 个实分量。基本因子为圆盘和区间，赋予同站坐标同一空间位置。写 $P=\ell^6$，允许换为任意固定 $\ell^b$，$0<b\le 8$。窗口 $\mathcal W$ 是各因子的直积，每个含半径 $cP$ 的零心窗，包含在半径 $C\ell^8$ 的零心窗中。取实作用 $V$ 光滑至窗边，
$$
     V''\ge c I,\quad |V''_{uv}|\le C e^{-c d(u,v)},\qquad
                 \sup_u|\partial_u V(0)|\le C.                     \tag{1}
$$
其中 $d$ 为三维周期格距，只需球有固定多项式增长，$u,v$ 为分量。取 $t\ge0$，用 $V+t\|y\|^2/2$ 在 $\mathcal W$ 上的归一律。定义
$$
     \rho_x(V,\mathcal W)=\frac12\int_0^\infty
             \left(\frac{n_x}{1+t}-E_t|y_x|^2\right)\,dt .
$$
若 $m=\sum_x n_x$，则
$$
       -\log\int_{\mathcal W}e^{-V(y)}\,dy
        = V(0)-\frac m2\log(2\pi)+\sum_x\rho_x(V,\mathcal W).        \tag{2}
$$
只须将加质量积分的负对数减去 $m\log(1+t)/2$ 后对 $t$ 积分，用 $t\to\infty$ 时零心处的高斯缩放。下文同时给逐站绝对收敛。

**矩与协方差。** 记 $w=1+t$。按[带权散度估计](../convex/attach.md#局部比较所用的窗口)在零心取指数权 $W_x(u)=e^{-\alpha d(x,u)}$，得到
$$
    E_t |y_x|^2\le C w^{-1},\qquad
           \Pr_t(|y_x|>r)\le C e^{-c w r^2}.                       \tag{3}
$$
事实上用向量场 $W_x^2 y$ 时边界外法向项非负，$W_x(V''+tI)W_x^{-1}$ 的对称部对充分小的 $\alpha>0$ 至少 $c'w I$。零点梯度项用平方吸收，右边只剩 $C\operatorname{Tr}W_x^2$。再由线性倾斜下方差界得尾。若固定部分外标签至多 $C\ell^8$，在其余坐标亦有 $E_t|y_x|^2\le C\ell^C/w$，只需将新零点梯度代入。

对同一律和上述固定标签条件律，
$$
  |\operatorname{Cov}_t(|y_x|^2,G)|
    \le C\ell^C w^{-3/2}
                   \sum_v e^{-c d(x,v)}\|\partial_v G\|_\infty .     \tag{4}
$$
在[加权 Neumann 估计](../diagonal/kernel.md#统一凸性与局部协方差)中解 $\mathcal L b=|y_x|^2-E_t|y_x|^2$。以 $v$ 为权心，正下界为 $c'w$ 给
$\|W_v\nabla b\|_2\le C w^{-1}\|W_v\nabla |y_x|^2\|_2$。右边由矩界至多 $C\ell^C w^{-3/2} e^{-c d(x,v)}$，左边控制 $\|\partial_v b\|_2$。将 $\nabla b$ 与 $\nabla G$ 配对即得。额外质量与权对易，空间速率不依赖 $t$。

$t\ge1$ 时，在 $y_x$ 各因子上用零附近为一且远离窗壁的平滑截断对 $y_u$ 分部积分，给
$$
       |t E_t |y_x|^2-n_x|
             \le C\ell^C w^{-1/2}+C e^{-c w P^2}.
$$
这里 $|\nabla_u V|\le C\ell^C$，截断丢失由 (3) 控制。故 (2) 中逐站积分绝对收敛。

## 局部比较

给定两份如 (1) 的作用，可以先在各站圆盘作固定旋转。若在以 $x$ 为心、半径 $R=\lceil K\ell\rceil$ 的内球有
$$
       |\partial_v(V_1-V_2)|\le\delta
                      \qquad (d(v,x)\le R/3)
$$
在共同窗上及两份外标签取零时成立，则
$$
       |\rho_x(V_1,\mathcal W_1)-\rho_x(V_2,\mathcal W_2)|
           \le C\ell^C(\delta+e^{-cR}+e^{-cP^2}).                   \tag{5}
$$
两份环面在该球上的格点及坐标须能认同，外侧坐标可以不同。若要把窗在球内缩到共同零心窗，上式的梯度比较只需对缩后的窗成立。

**证明。** 第一，在两份全律各自将球内的窗缩到半径 $cP$ 的公共窗，概率损失至多 $C R^3 e^{-c w P^2}$。用 (3) 的四阶矩与 Cauchy 不等式，$\langle |y_x|^2\rangle$ 的变化至多 $C R^C w^{-1} e^{-c'w P^2}$，可对 $t$ 积分。

第二，固定球外标签，逐个改变其取值直至零。内侧二次读数只给与 $\partial_v V$ 的协方差，$v$ 是球外标签。新增质量的外侧常数不影响条件律。由 (1)、(4) 及指数卷积，代价至多每个 $v$ 的 $C\ell^C w^{-3/2} e^{-c d(x,v)}$，求和再积分只付 $C\ell^C e^{-cR}$。该估计对原外标签任意取值成立，故可解除条件。

第三，在共同球内、零外标签、共同小窗上沿两份作用的实凸组合插值。(4) 以 $G=V_1-V_2$ 代入，实际质量相同。内侧梯度用 $\delta$，其余用 $C\ell^C$ 及距离，故只付
$C\ell^C w^{-3/2}(\delta+e^{-cR})$。积分得到 (5)。$\square$

如果只知一张固定半径的小球内的误差，可按原指数和直接积分沿全窗的凸插值。特别在同一窗口若两作用的梯度差支于集合 $S$，则
$$
  |\rho_x(V_1,\mathcal W)-\rho_x(V_2,\mathcal W)|
             \le C\ell^C\sum_{v\in S}e^{-c d(x,v)}
                                  \|\partial_v(V_1-V_2)\|_\infty .
                                                                    \tag{6}
$$
这给固定支撑外的求和，避免将 (5) 的逐站误差乘全环面体积。若仅需比较一个 $\rho_x$ 在两数据下的差，各自的作用都可以加任意与 $y$ 无关的常数。

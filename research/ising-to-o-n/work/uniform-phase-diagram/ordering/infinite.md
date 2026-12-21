# 先在零场取无限路径再按独立时间停止

三维最近邻单位球面铁磁，固定 $N\ge2$ 及有序点 $\beta$。用[无限路径预解式](resolvent.md)和[有向访问取根](ray.md)的记号。写 $\Pi$ 中根路径的位置为 $(x_j)_{j\in\mathbb Z}$，$x_0=0$，$D=\rho/(2d)$。置 $h=R^{-2}$，按 $W_R(jh)=x_j/R$ 作线性插值。这里 $h$ 只是时间步长，图中没有正场。以下为研究证明，待复核。

## 独立指数时刻

任取速率 $s>0$，令 $T$ 为该速率的独立指数时间。参照路径 $B$ 从零出发，生成元为 $D\Delta$，亦与 $T$ 独立。对横向实对称半正定、非对角元非正的光滑紧支矩阵场 $S$，设 $U_W(S,t)$ 是解
$$
      U(0)=I,\qquad U'(v)=-U(v) S(W(v))
$$
在 $t$ 时的值，先经过的点排在乘积左侧。对每个有界连续标量 $g$ 有
$$
   \boxed{\quad
   \lim_R \mathbb E[U_{W_R}(S,T)g(W_R(T))]
                =\mathbb E[U_B(S,T)g(B_T)] .\quad}                   \tag{1}
$$
特别地，同时有
$$
  \left(T,W_R(T),\int_0^T\delta_{W_R(t)}dt\right)
       \Longrightarrow
  \left(T,B_T,\int_0^T\delta_{B_t}dt\right).                          \tag{2}
$$
有限测度用弱拓扑。对终点紧支的连续 $\phi$，还可不截时间地读取访问总量，
$$
 \lim_R h\sum_{j\ge1}\mathbb E_\Pi\phi(x_j/R)
      =\int_0^\infty\mathbb E\phi(B_t)\,dt
      =\int\frac{\phi(u)}{4\pi D |u|}\,du .                          \tag{3}
$$
与[弱场开链](occupation.md)不同，此处可以对同一条无限路径选任意独立的停止时间密度，(2) 仍成立。以上未预设连续路径空间的紧性。

## 将矩阵段的第一枚副本移到原点

记 $p_j=(x_j+x_{j+1})/2$。对矩阵场 $V$ 和横向实列测试 $f,g$，记
$$
   \mathcal B_R(V;f,g)=
    R^{-3}\sum_{a\in\mathbb Z^3} h\sum_{j\ge1}\mathbb E_\Pi
       f((a+p_0)/R)^{\mathsf T}
          \left(\prod_{0<k<j}^{\longrightarrow}
                    \exp[-h V((a+p_k)/R)]\right) g((a+p_j)/R).
$$
先取 $V=S$，两测试光滑紧支。按无限路径副本取有向出发点，每一对先后不同的副本从两侧计数，反向时乘积转置。出发点强度为 $2d$，所以
$$
      \mathcal B_R(S;f,g)=\mathcal B_R(S;g,f),\qquad
                 d\,\mathcal B_R(S;f,f)=L_R(S;f).
$$
由[有势预解式 (1)](resolvent.md#结论)极化，得到
$$
             \mathcal B_R(S;f,g)\longrightarrow
                        (f,(-D\Delta+S)^{-1}g).                       \tag{4}
$$

须允许 $V=sI+S$。先把 $sI$ 乘一紧支光滑截断，在物理盒 $Q_L$ 内为一，取 $L$ 大于两测试支撑半径之和的四倍。两端非零时 $|a|_\infty,|x_j|_\infty\le C R$。乘积差的范数至多为二，只有前缀走出 $Q_{LR/2}$ 才会产生。按[前缀上界 (3)](ray.md#有限段两端的来源)，任一给定前缀的概率至多为 $C w(\gamma)$。因此固定终点并对所有 $j$ 求和，由[触面界 (1)](../arm/visit.md#结论)得至多 $C/(LR)$。乘 $h$ 再对终点求和，截断误差为 $O(1/L)$，与 $R$ 无关。

连续侧可用布朗积分。按[有序乘积公式](occupation.md#沿途占用)，对任意有界连续半正定矩阵场 $V$ 及光滑紧支列 $f,g$，
$$
    (f,(-D\Delta+V)^{-1}g)
    =\int_0^\infty\int f(a)^{\mathsf T}
           \mathbb E[U_{a+B}(V,t) g(a+B_t)]\,da\,dt .                \tag{5}
$$
可先加常数正质量再降到零，左侧用能量变分公式及极化，右侧由 $|f|,|g|$ 的牛顿积分控制。因此去截断用支配收敛即可。(4) 得以用于 $V=sI+S$。

## 缩小起点窗

提出常势给出的 $e^{-s(j-1)h}$，再乘 $s$。各系数 $s h e^{-s(j-1)h}$ 是 $T\in((j-1)h,jh]$ 的概率乘统一的 $1+O_s(h)$。固定此区间，替换中点和首尾的误差至多 $C(1+jh)/R$，因为空间采样变化至多 $2/R$，乘积漏开头或多出末尾的时长至多 $2h$，各矩阵均收缩。对位置再平移 $a/R$ 的误差至多 $C(1+jh)|a|/R$，这里已把起点测试的值作为外部权，先用格点起点代替第一枚中点。

现取 $f$ 为一根单位轴乘以支在 $Q_\epsilon$ 的光滑近似单位。先送 $R\to\infty$ 后送 $\epsilon\downarrow0$，由上述误差和 (5) 同样的平移界得到 (1) 对光滑紧支终点测试成立。$S=0$ 给出的极限终点质量为一，故终点紧，(1) 可扩到有界连续测试。任取 $S=\chi I$，$\chi$ 光滑紧支非负，得带终点的占用 Laplace 变换。加入 $T$ 的 Laplace 权仅需改变 $s$。测度总量为 $T$，无丢失，因为
$$
   \mathbb E\int_0^T \psi(W_R(t))\,dt
                       =s^{-1}\mathbb E\psi(W_R(T))
$$
对有界非负 $\psi$ 成立。终点紧性控制盒外占用，故得到 (2)。在时长上乘任何有界连续函数可直接取极限，再由 $L^1$ 逼近推广到任一固定时间密度。

对 (3)，先截 $jh\le L$，按 $(0,L)$ 的均匀时刻用 (2)，端点取整误差趋零。余量仍由前缀上界和[步数尾 (1)](../arm/visit.md#结论)控制，对每个终点至多 $C/(R\sqrt L)$，乘 $h$ 再对支撑内终点求和为 $O_\phi(L^{-1/2})$。最后送 $L\to\infty$ 即得。

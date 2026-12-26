# 真整层预测的互易测度与无条件对数下界

**研究推导，待复核。** 三维零场最近邻自由 XY 取 $\beta_\chi$，不作尺度或热迹假设。记 [相邻平面磁化差](determinant.md#格点上的量) 的协方差为 $h_n$，谱为 $h(\omega)$。用 [过去与未来的正交残差](plane.md#从真层回到一维方程) $C_n$，故给定远处整个真实平面的预测方差为 $P_n=C_{2n}$。本页证明在实际格点上
$$
  \boxed{\begin{aligned}
    e_n&=-n^3 h_{n+1}/X_n,\qquad n\ge1,\\
    c e_n^2 &\le n C_n\le C e_n^{1/3},\\
    c\log N&\le\sum_{n\le N} P_n
              \le \frac{\sin(\pi a_N)}{2\pi}\log N+C
                    \qquad(N\text{ 充分大}).
  \end{aligned}}                                                     \tag{1}
$$
$a_N=1-\log X_N/(2\log N)$。下界的正常数未达到[精确定标所需的系数](trace.md#结论)。

## 一份测度，两种互易权

令 $A$ 为[一侧因子](prediction.md#先白化平面增量)，$A_0=A(0)$，$V(z)=A(z)/(A_0(1-z))$，$v_n=\int_{[0,1]} t^n d\nu(t)$ 为它的系数，$\nu$ 是概率测度。$v_n\to0$，故 $\nu(\{1\})=0$。由[正更新式](current.md#平面的白化与两个正列)，
$$
 \boxed{\begin{aligned}
    -h_{n+1}&=A_0\int_{[0,1)}t^n(1-t)A(t)\,d\nu(t),\\
       C_n &=A_0\int_{[0,1)}t^n\frac{1-t}{A(t)}\,d\nu(t).
 \end{aligned}}                                                       \tag{2}
$$
确实 $A_{l+1}=A_0(v_{l+1}-v_l)=-A_0\int t^l(1-t)d\nu(t)$。将它代入 $h_{n+1}=\sum_{j\ge0}A_j A_{j+n+1}$，因 $A$ 的系数绝对可和，得到第一式。第二式由[预测的第一递推](plane.md#从真层回到一维方程)对 $v$ 展开，乘子为 $1/V(t)$。

写 $A_* = A(1-1/n)$。由[对数 Poisson 比较](current.md#平面的白化与两个正列)，$A_*^2\asymp h(1/n)\asymp X_n/n^2$。$A(1-x)=A_0\int x/(1-t+xt)d\nu(t)$，故它递增且除以 $x$ 后递减。因此
$$
     \min(1,n(1-t))\le A(t)/A_*
                       \le\max(1,n(1-t)).
$$
令 $d\lambda(t)=A_0(1-t)d\nu(t)/A(t)$。由 (2)，
$$
 \begin{aligned}
 e_n&\asymp n\int t^n[A(t)/A_*]^2d\lambda(t)\\
    &\le C (n C_n)^{1/2}\left[n\int t^n
                         (1+n(1-t))^4d\lambda(t)\right]^{1/2}
        \le C'(n C_n)^{1/2}.
 \end{aligned}
$$
末步用 $t^n(1+n(1-t))^4\le C t^{\lfloor n/2\rfloor}$ 及[正交压缩上界](plane.md#从真层回到一维方程)。

反向时，$A(1-x)\ge (A_0/2)\nu([1-x,1])$，而 $(1-t)/A(t)$ 在 $1-x\le t<1$ 至多 $x/A(1-x)$。所以 $\lambda([1-x,1])\le2x$。在 $n(1-t)<\epsilon$ 及余部各处积分，得
$$
            n C_n\le2\epsilon+C\epsilon^{-2} e_n
                                   \qquad (0<\epsilon\le1).
$$
取最优量级并用 $n C_n\le C$ 即得 (1) 第二行。

## 零预测只允许牛顿核加接触

取 $n\to\infty$ 的任一盒归一磁场收敛列，记点积二点的位移极限为 $C_*$，分离径向密度为 $g_*(r)$。则
$$
         \lim_n e_n=-2\pi\left.\partial_r(r g_*(r))\right|_{r=1}
               =\frac12\int_{(0,\infty)}
                               \sqrt\lambda e^{-\sqrt\lambda}
                                                d\mu(\lambda),       \tag{3}
$$
其中 $\mu$ 为[质量平方测度](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)。确实 $-h_{n+1}$ 是点积协方差沿法向在 $n+1$ 层的二阶对称差分对横向的和。由[分离差商](../../ward/flux/chart.md#结论)，在 $|z|\le Mn$ 上可按 Riemann 和先传入极限。$|z|>Mn$ 处每一项由同一差分估计及[滑动红外](../../infrared/scale.md#结论与临界点)控制为 $C X_n/(n^2|z|^3)$，尺度化尾和至多 $C/M$。对 $g_*(\sqrt{r^2+|y|^2})$ 先在 $|y|\le M$ 积分，得 $2\pi\int_r^{\sqrt{r^2+M^2}}u g_*(u)du$。在 $r=1$ 求两次导数后上端贡献趋零，因 $g_*(u)=O(1/u)$ 且 $g_*'(u)=O(1/u^2)$ 于 $u\ge1$，也可由分离差商给出。此为首个等式。第二式直接用各质量的 Yukawa 核。

特别地，沿这样的列
$$
 n C_n\to0
   \quad\Longleftrightarrow\quad
       C_*(dx)=c_0\delta_0(dx)+c_1 |x|^{-1}dx,\qquad c_i\ge0.        \tag{4}
$$
可以同时有两个非零系数。这里未证明混合情况实际存在。

若 (4) 成立，则**整份磁场极限高斯**。仅需处理 $c_1>0$，纯接触情形见[白噪声判别](../../os/field.md#接触质量与连通矩)。对第一分量，分离配置上四阶连通核对每一腿调和。用[无质量时的零范数论证](../../os/vector/infrared.md)即可，具体地，单腿取正半空间内测试的 Laplacian，其反射范数为零，因为接触项跨不过反射面，牛顿核在两边分离时调和。于是第一腿可被平面隔开的开片上有调和性，分离核实解析故推广到所有互异配置。固定另三腿，靠近其中一腿时，[两组配对界](../../os/cluster.md)把四点减去该近对与另一对之积后的差控制为两个跨组配对之和，因而连通核在各去点附近有界。在无穷远处趋零，由可去性和 Liouville 得恒零。又[四点接触消去](../../os/gaussian.md#传播到任意开块和-wightman-数据)给完整四阶累积量为零，由该文的 Lee–Yang 与同色配对论证得到全向量高斯。这里没有把二点的接触项删去。

## 正下密度与全前缀

取[非高斯正下密度尺度](../../non-gaussianity/selection/density.md)中的半径 $R=2^j$。其任一盒归一聚点非高斯，故由 (3)–(4) 及紧性，充分大时 $R C_R\ge c_2>0$ 对这批半径一致。由 $C_n$ 不增，在 $R/4\le n\le R/2$ 上有 $P_n=C_{2n}\ge c_2/R$。按正下密度求和即得 (1) 末行下界，上界来自[相位离差](trace.md)。更一般地，任何固定非零四窗定标亏损有正下界的半径列，都有相应的 $n C_n$ 正下界。

目前没有得到 (1) 正和上界所需的反向主项。若只知道 $e_n$ 不退化，仍不能消去相位的尺度起伏。

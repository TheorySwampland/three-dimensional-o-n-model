# 有限二阶矩下的调和性与两端回归

**研究推导，待复核。** 这里给出[角长波](ray.md)所用的一条一般引理。只要求有限二阶矩，允许在取弱极限时方差变小。后续[高斯判据](normal.md)不使用四阶矩估计。

## 输入

设 $\Phi$ 是三维平移不变、均值零的实随机分布，支撑相距趋于无穷的两个固定有界柱读数平移混合。写 $G=(-\Delta)^{-1}$，核 $G(x)=1/(4\pi|x|)$，并记 $\|f\|_{-1}^2=(f,Gf)$。假设
$$
 \begin{gathered}
            E|\Phi(f)|^2\le C\|f\|_{-1}^2,\\
     E\left[\Phi(-\Delta u)e^{i\Phi(f)}\right]=0
                      \quad(\operatorname{supp}u\cap
                                    \operatorname{supp}f=\varnothing).
 \end{gathered}                                                     \tag{1}
$$
测试先取 $C_c^\infty$ 实函数。只在一次导数中要求条件均值，不假设条件律的 Markov 性。

## 外部的二次响应

有 $0\le a\le C$ 使 $E\Phi(u)\Phi(v)=a(u,Gv)$。给定任一实测试 $f$，令 $D$ 是其支撑补集中的无界连通分量。对 $u$ 支在 $D$ 内，$v$ 为任意测试，有
$$
          E[\Phi(-\Delta u)\Phi(v)e^{i\Phi(f)}]
                      =a\,E[e^{i\Phi(f)}]\int u v .                 \tag{2}
$$

**证明。** 记左端为 $B_f(u,v)$。在 (1) 中把 $f$ 换为 $f+s v$ 并在 $s=0$ 求导，得只要 $u,v$ 互离就有 $B_f(u,v)=0$。乘积可积用二阶矩，求导由支配收敛。又有
$$
        |B_f(u,v)|\le C\|\nabla u\|_2\|v\|_{-1}.
$$
在每个局部盒上，这种只支在对角的分布核必取 $B_f(u,v)=\langle a_f,uv\rangle$。给出细节。对角附近用 $x,y-x$ 为坐标，按分布有限阶将测试在第二变量取 Taylor。余项在对角消到足够阶，乘一枚缩向对角的截断后分布值趋零。故局部有
$\sum_{|\alpha|\le k}\langle a_\alpha,u\partial^\alpha v\rangle$。
取 $u=e^{-iR p\cdot x}u_0,\ v=e^{iR p\cdot x}v_0$，$p\ne0$ 固定。一范数付出 $O(R)$，负一范数由 Fourier 换元为 $O(1/R)$，在原点奇性处用三维可积性及光滑衰减。因此各正次幂项均为零。先取最高次，改变 $p$ 并取任意 $u_0v_0$，再逐次下降即得所称形式。局部系数在交集相同。

由 $B_f(u,-\Delta v)=B_f(v,-\Delta u)$，取 $u$ 在 $v$ 的支撑附近为一，得 $\Delta a_f=0$。再取 $u$ 在同一邻域为线性坐标，得 $\nabla a_f=0$，故系数在 $D$ 为常数。$f=0$ 时，已得 $E\Phi(-\Delta u)\Phi(v)=a\int uv$。紧支光滑函数的 $-\Delta$ 像在齐次负一范数中稠密，因为相应的 $u$ 在齐次一范数中稠密。故整个协方差确定，且 $0\le a\le C$。最后把任一对 $\int uv=1$ 的测试共同平移到 $D$ 的远处。$\Phi(-\Delta u)\Phi(v)$ 可按一阶矩截断，再应用混合，得 $a_f=aE e^{i\Phi(f)}$。这证明 (2)。

## 厚板的创新

写 $x=(s,y)\in\mathbb R\times\mathbb R^2$。令 $\mathcal U$ 为一片无限横向的开板 $l<s<r$，或开半空间 $l<s$。令 $\mathscr E$ 为外部开区域的 $\Phi$ 生成的代数，按概率取完备化。对 $u,v\in\dot H_0^1(\mathcal U)$，梯度范数用全空间零延拓计算，则
$$
    E[\Phi(-\Delta u)\mid\mathscr E]=0,\qquad
    E[\Phi(-\Delta u)\Phi(-\Delta v)\mid\mathscr E]
                               =a\int\nabla u\cdot\nabla v .        \tag{3}
$$
先对内、外紧支测试应用 (1)、(2)。任一有限组外部紧支测试都可合并为一个 $f$，整块 $\mathcal U$ 在其补集的无界分量内。由 Fourier 唯一性得到条件等式，随后用二阶矩完成闭包。这里 $-\Delta$ 在零延拓后取，允许产生边界分布。

写 $A=\sqrt{-\Delta_y}$，在实 Schwartz 横向窗 $h$ 上置
$$
       X_s(h)=\Phi(\delta_s\otimes h),\qquad
       E X_s(h)X_u(k)=a\left(h,\frac{e^{-|s-u|A}}{2A}k\right).
                                                                    \tag{4}
$$
右侧积分用二维 Fourier 测度 $d^2p/(2\pi)^2$。由三维 Green 核的横向 Fourier 变换及 (1) 以二范数定义，因 $1/|p|$ 在二维局部可积。可在 $(h,A^{-1}h)<\infty$ 的完成空间内使用，时间连续亦按二阶矩。边界时间的读数是从外侧逼近的极限，故为 $\mathscr E$ 可测。

在半空间，取 $u>0$。给定 $s\le0$ 的全部读数时，
$$
 \begin{aligned}
   E[X_u(h)\mid\mathscr E]&=X_0(e^{-uA}h),\\
   \operatorname{Var}(X_u(h)\mid\mathscr E)
                  &=a\left(h,\frac{1-e^{-2uA}}{2A}h\right).
 \end{aligned}                                                       \tag{5}
$$
反向时间同理。在板 $0<s<2u$，给定两端及外部时，
$$
 \begin{aligned}
   E[X_u(h)\mid\mathscr E]
      &=X_0\big((2\cosh(uA))^{-1}h\big)
        +X_{2u}\big((2\cosh(uA))^{-1}h\big),\\
   \operatorname{Var}(X_u(h)\mid\mathscr E)
      &=a\left(h,\frac{\tanh(uA)}{2A}h\right).
 \end{aligned}                                                       \tag{6}
$$
确实从 $X_u(h)$ 减去各自右侧的条件均值，得到的测试正是 (3) 的形式。对频率 $\omega=|p|$，取 $(-\partial_s^2+\omega^2)^{-1}$ 的 Dirichlet 核在 $u$ 的一列乘 $\widehat h(p)$，向板外延零。半空间核为
$$
        \frac{e^{-\omega|s-u|}-e^{-\omega(s+u)}}{2\omega}
$$
而两端板的中点列为
$$
        \frac{\sinh(\omega\min(s,2u-s))}{2\omega\cosh(\omega u)} .
$$
它们在 $s=u$ 的值恰好给方差系数，端点的内法向导数给应减去的测试。这些解的梯度平方积分由同一对角值有限。可先在离零有界频带进行，作内缩和大盒截断得 $\dot H_0^1$ 逼近，再按能量积分去掉频带限制。由 (3) 得 (5)–(6)。这些式子没有用到样本路径连续，也没有将不同区间的涨落假设为独立。

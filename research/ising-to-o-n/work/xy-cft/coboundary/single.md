# 一次实投影就够

**研究推导，待复核。** 取[正欧氏时间点与固定截锥](heat.md)的假设及记号。在三维自由 XY 的 $\beta_\chi$ 取磁场子列极限，只假定二点为无接触项的 $C\delta_{ij}|x-y|^{-2\Delta}$，$1/2<\Delta<1$。固定
$$
   u=t+x_1,\quad v=t-x_1,\quad y=x_2,\qquad
   F=\{0<u<1,\ v<-y^2/(1-u)\},\qquad
   \xi=\frac{e^{-H}\phi^1(0)\Omega}{\|e^{-H}\phi^1(0)\Omega\|}.
$$
$p_F$ 是全体支在 $F$ 的自伴局域磁词真空向量的实闭包上的正交投影。用[一次图基准值 $c_\Delta$](heat.md#判据)，再令
$$
        b_\Delta=
           \frac{2^{-\Delta/2}\cos(\pi\Delta/4)\Gamma(\Delta+1/2)}
                          {2\sqrt\pi\,\Gamma(\Delta+1)} .
$$
则任意**单独一条**上界
$$
              \|p_F\xi\|^2\le c_\Delta+b_\Delta,\qquad
              \|p_F(i\xi)\|^2\le c_\Delta-b_\Delta                    \tag{1}
$$
都推出全场共形。若磁场非共形，两条都严格反向。目前尚未从原格点取得其中任一上界。

## 两条基准

在一次空间，令 $x=e^{iQ_1}\xi$，$J_W,K$ 为楔形的模共轭和推进生成元。由[共同谱坐标 (1)](order.md#半侧模平移)，一次的实投影读数等于 $x$ 在实楔形上的投影平方。用 $p_W^1=(1+S_W)(1+\delta_W)^{-1}$，有
$$
       \|p_F^1\xi\|^2
              =c_\Delta+\Re\left\langle x,
                    J_W\frac{1}{2\cosh(\pi K)}x\right\rangle .
$$
换成 $i\xi$ 时第二项变号。在动量坐标中 $J_W$ 为复共轭并取 $k\mapsto-k$。将[高斯公式](heat.md#一次的基准值)代入，两个槽的高斯系数都取共轭，故
$$
       \langle x,J_W V_t x\rangle=
                      (1+i)^{-\Delta}\cosh(t/2)^{-2\Delta}.
$$
用 $(2\cosh(\pi K))^{-1}=(4\pi)^{-1}\int V_t\,dt/\cosh(t/2)$，再用 Beta 积分，第二项正是 $b_\Delta$。因此 (1) 中每一条都是与一次空间比较，反向不等式由包含已知。

## 单个实部张满质量空间

写 $\alpha=2\Delta-1$，$\mathcal K=L^2(\mathbb R_+,m^{\alpha-1}dm)$，对 $\Re z>0$ 令
$$
                     \psi_z(m)=\int_0^\infty
                                 e^{-zp-m^2/(4p)}\,dp .
$$
对任意固定实 $r$ 和 $\omega=e^{-i\pi/4}$ 或 $i e^{-i\pi/4}$，仅用下列实值函数即在实 $\mathcal K$ 中张成稠密空间，
$$
                  \Re\big(\omega\psi_{1-ir+(1-i)y^2}\big)
                                    \qquad(y\in\mathbb R).              \tag{2}
$$

设实 $h\in\mathcal K$ 与它们都正交，置 $G(z)=\langle h,\psi_z\rangle$。先将 $G$ 延拓到割平面 $\mathbb C\setminus(-\infty,0]$。在 $p=\rho e^{i\theta},\ |\theta|<\pi/2$ 上，
$$
        \|\exp(-m^2/(4p))\|_{\mathcal K}
                       =C_\alpha (\rho/\cos\theta)^{\alpha/4}.
$$
当 $\Re (ze^{i\theta})>0$ 时沿此射线积分，相邻允许射线间可用上述界变形。取 $\theta=-\arg z/2$ 得
$$
        |G(z)|\le C_h |z|^{-1-\alpha/4}
                                  \cos(\arg z/2)^{-1-\alpha/2}.       \tag{3}
$$
并有 $G(\bar z)=\overline{G(z)}$。

写 $z_*=1-r$，$g(w)=G(z_*+w)$。在射线 $w=(1-i)(r+y^2)$ 上取 $y$ 足够大，$iw=\bar w$。由正交和实性，
$$
                     g(iw)=\gamma g(w),\qquad
             \gamma=-\omega/\bar\omega\in\{i,-i\}.                    \tag{4}
$$
解析唯一性先给整个第四象限。取模长大于 $|z_*|+1$，可穿过正实轴到第一象限，也可穿过负虚轴到第三象限，因为两函数在所穿的半轴远端都有定义。于是这三个开象限均有 (4)。对剩下的第二象限，从 $iw$ 开始已有三次旋转，再用 $\gamma^4=1$，得到同一式。因此实轴上每个非零 $w$ 也可用 $\gamma^{-1}g(iw)$ 延拓，两侧相合。现在 $g$ 在整个穿心平面全纯。

对 $w\to0$ 至多按 $O(|w|^{-1-\alpha/2})$ 增长。确实，可先旋转到 $|\Im w|\ge |w|/\sqrt2$ 再用 (3)。若 $z_*\ne0$，角余弦的下界为 $c_{z_*}|w|$，若 $z_*=0$ 则可直接用 $O(|w|^{-1-\alpha/4})$。所以零点至多是简单极。对 $|w|\to\infty$，旋转到 $\Re w\ge|w|/\sqrt2$，(3) 给 $O(|w|^{-1-\alpha/4})$。因此 $w g(w)$ 为趋零的整函数，只能恒零。由[两次 Laplace 唯一性](heat.md#一个点为什么足够)得 $h=0$，证明 (2)。

## 由一条取等回到全词

将[截锥实投影的半轴公式](real.md)用于 (1) 中取等的那一条。由[欧氏点的变换 (3)](heat.md#一个点为什么足够)，取实部前的质量向量恰为 $\psi_{1-ir+(1-i)y^2}$ 乘固定的正数及 (2) 中相应的 $\omega$。由于 $D(r)$ 是保持实值的正算子，几乎每个 $r>0$ 时，$D(r)$ 湮灭 (2) 中几乎每个 $y$ 对应的向量。连续性给每个 $y$，再由实稠密性知 $D(r)=0$。最后由[整张图的恢复](heat.md#回到磁场)得到共形。全程只用同一截锥的一枚向量，并未将虚投影的控制归入实投影的格点输入。

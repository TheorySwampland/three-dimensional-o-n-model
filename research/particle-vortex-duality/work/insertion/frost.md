# 面积增长的散度与一致有界的逼近

**确定性推导，待复核。** 用途是[点阵的体积下界](implant.md)。在 $\mathbb R^3$ 上取一列实测度 $\sigma_i$ 和极限 $\sigma$，支在同一固定立方内，质量零，$\sigma_i\to\sigma$ 弱收敛。假设按总变差有一致的面积增长界
$$
                     |\sigma_i|(B(x,r))\le M r^2,\qquad r>0 .
                                                                    \tag{1}
$$
$\sigma$ 同样满足此界。换到更大的固定立方 $Q$，有以下两条结论。

* 各份测度都是支在 $Q$ 内的有界向量场的散度，上确界至多 $CM$。
* 存在支在 $Q$ 内的 $r_i$，同时满足
$$
   \boxed{\qquad
     \operatorname{div}r_i=\sigma_i-\sigma,\qquad
      \|r_i\|_\infty\le C M,\qquad \|r_i\|_2\longrightarrow0 .
        \qquad}                                                     \tag{2}
$$
前两项控制规范角的硬窗口，最后一项使绝大部分小盒能无损接回一份恒定通量。常数只依赖固定几何。以下假设 $M>0$。

## 两种散度解

给一份中性测度 $\mu$ 满足 (1)。先证对紧支光滑 $\phi$，
$$
                    \int|\phi|\,d|\mu|\le C M\int |\nabla\phi| .
                                                                    \tag{3}
$$
对有界光滑开集 $E$，在每个内点选一个以它为心、$E$ 体积分数恰为一半的球。由覆盖引理取不交子族，其五倍球覆盖 $E$。球内相对等周不等式给每个球 $r^2\le C\,\operatorname{area}(\partial E\cap B)$。用 (1) 在五倍球上求和得 $|\mu|(E)\le C M\operatorname{area}(\partial E)$。逐超水平集积分及余面积公式给 (3)。

取固定立方 $Q_0$ 严格包住支撑和余地。由中性，可将 $\phi$ 换成 $\chi(\phi-\phi_{Q_0})$，$\chi$ 支在 $Q_0$ 内、在测度支撑上为一，$\phi_{Q_0}$ 为盒均值。用 Poincaré 不等式后 (3) 给
$$
            |\langle\mu,\phi\rangle|
                        \le C M\|\nabla\phi\|_{L^1(Q_0)} .
$$
将 $\nabla\phi\mapsto-\langle\mu,\phi\rangle$ 从梯度子空间作 Hahn–Banach 延拓，给 $w\in L^\infty(Q_0)$，$\|w\|_\infty\le C M$，延零后在全空间有 $\operatorname{div}w=\mu$。

对 $\mu_i=\sigma_i-\sigma$，还可在同一立方取 $z_i$，满足 $\operatorname{div}z_i=\mu_i$ 且 $\|z_i\|_2\to0$。事实上
$$
       \|\mu_i\|_{\dot H^{-1}}^2
          =\iint \frac{d\mu_i(x)d\mu_i(y)}{4\pi|x-y|}
                                    \longrightarrow 0.
$$
距离小于 $\rho$ 的绝对贡献至多 $C M \rho\,\|\mu_i\|_{\rm TV}$，其余用连续截断及弱收敛。等式先对光滑卷积使用 Fourier 公式再送卷积半径，因卷积核的 Newton 位势在 $x\ne0$ 由 $C/|x|$ 控制，亦可直接用非负热核的积分表达。再用相同的截断和减均值，在 $L^2$ 上延拓即可。

## 只在例外区改变闭场

取上述 $w_i,z_i$ 解同一散度。令 $u_i=w_i-z_i$，视其为闭二形式
$$
             u_1\,dx_2\wedge dx_3+u_2\,dx_3\wedge dx_1
                                    +u_3\,dx_1\wedge dx_2 .
$$
本节暂略序号 $i$。以 $\mathcal M$ 为居中球极大算子，置
$$
     E=\{x:\mathcal M|z|(x)\le M\},\qquad
       \rho(x)=\tfrac14\operatorname{dist}(x,E),\qquad
                \Phi_y(x)=x+\rho(x)y\quad (|y|\le1).
$$
$E$ 闭，$|E^c|\le C M^{-2}\|z\|_2^2$。所有充分大 $i$ 的 $E^c$ 都支在同一较大的固定立方内，因为 $z$ 支在 $Q_0$ 且 $\|z\|_1\to0$。$\Phi_y$ 一致双 Lipschitz，在 $E$ 上几乎处处有 $D\Phi_y=I$。取
$$
                  \widetilde u(x)=\fint_{|y|<1}\Phi_y^*u(x)\,dy .
$$
这是闭二形式。确实光滑闭形式的 Lipschitz 拉回仍在分布意义下闭，先把 $\rho$ 平滑化，在紧集上用映射一致收敛及导数几乎处处收敛。一般闭的 $L^2$ 形式先作卷积，拉回在 $L^2$ 一致有界，故取极限和平均后仍闭。

在 $E$ 上 $\widetilde u=u$ 几乎处处，因而模至多 $C M$。在 $E^c$ 上，
$$
           |\widetilde u(x)|\le C\fint_{B(x,\rho(x))}|u|
                                  \le C M .
$$
后一式将球放入以最近 $E$ 点为心、半径 $5\rho(x)$ 的球即可。故 $r=w-\widetilde u$ 的散度为 $\mu$，在 $E$ 上等于 $z$，在 $E^c$ 上模至多 $CM$，从而 $\|r\|_2^2\le C\|z\|_2^2$。有限个余项可直接用 $w$。这给 (2)。这里平均的是拉回的**二形式**，单独平均三个分量会漏掉变化半径的导数。

## 物理点阵

取放大参数 $L\to\infty$，点 $y_p$ 支在半径 $C L$ 内，整数权 $d_p$ 总和零，满足
$$
     \sum_{|y_p-y|\le R}|d_p|\le C(1+R^2),\qquad
             \sigma_L^0=L^{-2}\sum_p d_p\delta_{y_p/L}
                                           \ \longrightarrow\ \sigma .
                                                                    \tag{4}
$$
位置用物理单位。取非负光滑单位积分核 $\xi$ 支在单位球，$\xi_r=r^{-3}\xi(\cdot/r)$。先将每个点在固定物理半径 $r_*>0$ 内抹开，$\sigma_L=\xi_{r_*/L}*\sigma_L^0$。则 $\sigma_L$ 满足 (1)。在 $r\ge r_*/L$ 直接扩大球用 (4)，在小球上用密度上界 $C_{r_*}L$。因此存在 (2) 的一致有界 $r_L$，使
$$
      \operatorname{div} r_L=\sigma_L-\sigma,\qquad
                                 \|r_L\|_2=o(1).                  \tag{5}
$$
特别可先固定任何足够大的高度 $h$ 后再把 $r_L$ 以物理长度 $a_h$ 平滑化，所有误差都在这个次序下趋零。

## 有限费率目标

令 $A=A(t,\cdot)$ 为[物理恒源压强的共轭](../convex/constant.md#结论)。给定 $v\in L^2$，$\operatorname{div}v=\sigma$，$\int A(v)<\infty$。可由同一散度的**有界紧支**场逼近，$L^2$ 范数差趋零，费用收敛。先取第一节的有界紧支 $w$ 解 $\operatorname{div}w=\sigma$。在 $\sigma,w$ 的支撑外再作[分环截断](induction.md#有限代价场的逼近)。跳过预先的光滑卷积，环上的显式积分算子也直接作用于 $L^2$ 函数。各环误差散度仍有零均值，由 $\int\chi\,d\sigma=0$。令 $u$ 是该处的环带修正，取
$$
                  v'=\alpha\chi v+(1-\alpha)w+u .
$$
第一项与最后一项的散度之和为 $\alpha\sigma$，故总散度不变。$w$ 与 $u$ 支撑分离，按该页的凸性证明，费用至多
$$
        \alpha\int A(v)+(1-\alpha)
                     \left\{\int A(w)+\int_{|x|_\infty>R}A(v)\right\}.
$$
再令 $R\to\infty,\ \alpha\uparrow1$，由 $L^2$ 模的控制和下半连续性即得紧支逼近。最后将每份 $v'$ 换成
$$
                       w+\xi_\delta*(v'-w).
$$
在固定支撑内此式 $L^2$ 收敛到 $v'$，费用也收敛，由 $0\le A(u)\le C(1+|u|^2)$ 和连续性即可。尤其允许 $\sigma$ 非绝对连续。取 $v=w$ 已知可行类中有有限费率场。

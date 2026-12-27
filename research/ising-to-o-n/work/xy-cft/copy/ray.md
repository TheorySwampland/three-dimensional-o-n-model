# 用一排零向旋转制备固定横宽的低质量磁束

**研究推导，待复核。** 三维自由零场 XY 在 $\beta_\chi$ 取 [W](../normalization.md)，记
$$
  \mathcal M=M(\{u>0,v<0\}),\quad p=P_v,\quad H_0=P_u,\quad
            Q_0=P_{y^2},\quad H=\mathsf M^2/4,\quad Q=R^2 .
$$
用[物理热步](../weakform/probe.md#横向自由因子)的 $H_0=p^{-1}(k^2/4+H)$、$Q_0=p(Y^2+Q)$、$Y=-i\partial_k$，楔模算子 $\Delta_W$，模共轭 $J_W$。$S_x$ 为质量重数上的物理伸缩，
$G_x$ 为 $(u,v,y)\mapsto(e^{2x}u,v,e^x y)$ 的物理酉。$\gamma$ 是第一实磁分量的点标签，$g_t=e^{-tH}\gamma$，$d=\Delta-1/2$。

## 结论

取非零非负实光滑紧支函数 $a$，$\lambda>0$，令
$$
      A_\lambda(p,Y)=\int a(s)e^{-p(s-\lambda Y)^2/\lambda}ds .
$$
任取光滑实 $F$ 紧支于 $(0,\infty)$，记 $v_F=\int F(t)g_t\,dt$。这些函数均可取固定 Gevrey 阶 $1<\sigma<1/\Delta$。取一枚非负非零的 $\psi$ 紧支在充分负的区间，记
$\Psi(p)=\int e^{pw}\psi(w)dw$。

在右楔有一列自伴制备 $Z_x$，$x\ge0$，满足所有固定阶真空矩一致有界。其模中点在 $(p,Y)$ 表示中有
$$
 \boxed{\begin{aligned}
    \Delta_W^{1/4}Z_x\Omega
      &= c\,p^{(1+d)/2}\Psi(p)\,A_\lambda(p,Y)
                   S_{-\frac12\log p}\,e^{-\lambda Q} S_x v_F
                                      +O_{\mathcal H}(e^{-x}),\\
    \sup_{x\ge0}\|Z_x^m\Omega\|&<\infty\qquad(m\ge1).
 \end{aligned}}                                                     \tag{1}
$$
$c>0$ 为固定 Fourier 归一化常数。主项的横向函数及 $p$ 分布独立于 $x$，只有同一枚质量腿在改变半径。主项的原空间范数等于固定正系数乘 $\|e^{-\lambda Q} S_xv_F\|$。这项系数由 $dp\,dY/p$ 积分得到，因 $p\downarrow0$ 时 $\int A_\lambda(p,Y)^2dY=O(p^{-1/2})$，而 $p\to\infty$ 时 $\Psi$ 有指数衰减。

特别地，对给定任意 $\epsilon>0$ 和任意 $M>0$，可换成楔中的自伴有界元，范数至多 $e^{\epsilon x}$，在原真空向量及模中点的误差均为 $O_{\epsilon,M}(e^{-Mx})$，指相对未截断的制备。没有对除以趋零的磁束范数后的真空高阶矩作同一断言。

## 每一枚都落在右楔

令 $X=\phi(f)$，取
$$
           f(u,v,y)=u^{1/2}F(u)h(y)\psi(v-y^2/u),
$$
其中 $h$ 为积分一的实非负紧支函数，支撑充分小使 $v<0$。写
$$
        C_s=e^{-i\lambda Q_0}e^{-i s^2 p/\lambda}U(N_s),
     \qquad
        Z_x=e^{x/2}\int a(s)\operatorname{Ad}(C_s G_x)(X)\,ds .
                                                                    \tag{2}
$$
由[光面剖面群](../action/horizon.md#结论)，$C_s$ 就是函数
$\lambda y^2-2s y+s^2/\lambda\ge0$ 的内移，故每枚的谱投影在右楔。为精确解释积分，先把共同的 $e^{-i\lambda Q_0}G_x$ 提出。里面是一枚真磁场的紧支实涂抹，由
$$
        G_{-x} U(N_s) G_x=U(N_{e^x s}),\qquad [G_x,p]=0
$$
可知其真空矩由[轨道上的平方和估计](orbit.md#结论)控制。换 $t=e^x s$ 后系数是 $e^{-x/2} a(e^{-x}t)$，平方积分不变，$v$ 平移 $-s^2/\lambda$ 只改变一个有界的测试族。这里的 $C_s$ 与物理动量 $k$ 无需交换。

在每个固定 $x$，取积分的 Riemann 和，去掉共同酉后有共同有限能量解析向量核，且在该核上范数收敛，见[平滑场图与联合整向量](../modular/local.md#联合整向量)。每个有限和的自伴闭包隶属共轭回的右楔代数，因为各自的闭场都隶属它，域交上的和由共同解析核本质自伴。由强预解收敛得 (2) 隶属 $\mathcal M$。真空作用可直接积分，模中点亦可，因各实楔向量都满足
$\Delta_W^{1/2}\eta=J_W\eta$，图范数下可以同样作 Riemann 逼近。

## 撤去横向伸缩

置 $\zeta=\Delta_W^{1/4}X\Omega$。楔推进对整个 $C_s$ 的共轭把非负剖面乘 $e^{-t}$，开带中点因此给 $e^{-p\lambda(Q+(Y-s/\lambda)^2)}$，可直接用[模带中点](../weakform/probe.md#两个模共轭)的同一解析论证。$G_x$ 与推进交换，在 $(p,Y)$ 上作用为
$e^{-x/2} S_x\zeta(p,e^{-x}Y)$。故 (2) 给精确式
$$
        \Delta_W^{1/4} Z_x\Omega
               =e^{-p\lambda Q} A_\lambda(p,Y) S_x\zeta(p,e^{-x}Y).
                                                                    \tag{3}
$$
只用了全实参数的物理楔和非负剖面的楔内移。

由[真实磁窗中点 (6)](../weakform/probe.md#在一份质量纤维上取非零迹)，作 $k$ 的普通 Fourier 变换，有
$$
   \zeta(p,Y)=c\sqrt p\int u^{-1/2}
             f(u,v,y)e^{pv-p(Y-y)^2/u} g_{u/p}\,du\,dv\,dy .
$$
在 $Y=0$ 处代入 $f$，按 $w=v-y^2/u$ 换元即得
$$
                \zeta(p,0)=c p^{(1+d)/2}
                       \Psi(p) S_{-\frac12\log p}v_F .
$$
又 $\|\partial_Y\zeta(p,Y)\|\le C p^{1+d/2}e^{-c'p}$ 一致于 $Y$，直接对高斯求导，用 $v$ 的负上界。故 (3) 中将 $e^{-x}Y$ 换为零时，误差按所示范数为 $O(e^{-x})$，因为
$$
           \int Y^2 A_\lambda(p,Y)^2dY\le C(p^{-3/2}+p^{-1/2}).
$$
$S_{-\frac12\log p}$ 搬过高斯后恰将 $p\lambda Q$ 换成 $\lambda Q$，证明 (1)。

最后将 $Z_x$ 的谱截在 $[-e^{\epsilon x},e^{\epsilon x}]$。真空误差至多
$e^{-(m-1)\epsilon x}\|Z_x^m\Omega\|$，先固定充分大的 $m$，即得所需上盖。误差仍是实楔向量，故模中点的范数不增。

# 两端撤去反荷，比较真实横核和表面谱

**研究推导，待复核。** 先取任意有限零场铁磁球面图，固定整数 $N\ge2$。用 $z=X+\mathrm iY$，两张非负表 $u,v$，记
$$
 F(u,v)=\log\left\langle
        \exp\sum_i(u_i z_i+v_i\bar z_i)\right\rangle_0 .
$$
取任意两张非负表 $p,q$，可有公共支撑。令
$$
 \begin{aligned}
   L(s)&=F(e^s p+q,q+e^{-s}p)-F(p+q,p+q),\\
   U(s)&=F(e^s p,q),\\
   T(i,j)&=\langle Y_iY_j\rangle_{2(p+q)X},\qquad
   B=4p^{\mathsf T}Tq .
 \end{aligned}
$$
$L$ 是两组实场的相对虚角增压，$U$ 只放大第一组的正荷，第二组只留负荷。对 $s>0$，
$$
 \boxed{\qquad
      U(s)-U(0)\ge L(s)\ge s^2 B/2,\qquad
      U'(s)\ge L'(s)\ge s B/2 .
       \qquad}                                                       \tag{1}
$$
这一形式保留了撤去反荷前后同一份零场基准，并给出对数导数的比较。与[条件圆周上选出贯穿迹](../neutrality/release.md)相比，这里直接在原 $N$ 分量图上操作，未用删边的单调性。

## 两次添加的顺序

对任意 $c,d\ge0$，
$$
      F(e^s p+c,q+e^{-s}d)-F(e^s p,q)
$$
关于实数 $s$ 不增。事实上，先在第二表加 $e^{-s}d$，再在第一表加 $c$。把第一步按 $F(au,v/a)=F(u,v)$ 改写，两步增量分别为
$$
 \begin{aligned}
    &F(p,e^s q+d)-F(p,e^s q),\\
    &\int_0^1 F_u(e^s p+\lambda c,q+e^{-s}d)\cdot c\,d\lambda .
 \end{aligned}
$$
两项均不增，因[同号二阶偏导非正、异号非负](../neutrality/slab.md#任意两张正荷源表)。零坐标用连续性。令 $c=q,d=p$ 得两处上界。

为得下界，按实场 $2(p+q)X$ 下的平面外坐标取条件角图。两组场各接一个端子，原来均为零角。给端子之间加相对虚角，则条件配分比是接线净流的矩母函数，净流分布关于零对称。其对数 $l$ 满足 $l(2a)\ge4l(a)$，由[共同无向图 (1)](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)取 $A=B$ 再用 Cauchy。逐次对半得到 $l(s)\ge s^2 l''(0)/2$。取条件平均及 Jensen 得 $L(s)\ge s^2L''(0)/2$，因为各表 $l'(0)=0$。对实际场作转动，得 $\langle X_i\rangle=2[T(p+q)]_i$，故
$$
       L''(0)=2p\cdot\langle X\rangle-4p^{\mathsf T}Tp=B .
$$
最后由矩母函数的对数凸性 $L'(s)\ge L(s)/s$，即得 (1)。

## 真正的两半盒

三维最近邻，偶周期立方盒，第一格轴平分为两半。两半上分别取常数 $p=h/2,q=h/2$，各自在另一半为零。写
$$
        J(h)=\tfrac12 h^2\sum_{x\in\mathbb Z^3}|x_1|T_h(x),
 \qquad T_h(x)=\langle Y_0Y_x\rangle_{hX} .
$$
用[面积归一的互补单荷压强](../rootwave/surface.md) $\Sigma=\Sigma_\beta$。对每个 $s,h>0$，令 $u=e^{s/2}h/2$，则
$$
 \boxed{\qquad
    \Sigma(u)-\Sigma(h/2)\ge s^2 J(h),\qquad
    u\Sigma'(u)\ge 2s J(h).
       \qquad}                                                       \tag{2}
$$
确实 $U(s)$ 正是互补单荷强度 $u$ 的对数配分比，$B$ 除以单面面积等于 $h^2\sum_x |x_1|T_{h,L}(x)$，其中第一坐标取周期最短距离。固定正场的局部极限和非负性可用 Fatou，左端导数收敛也可仅用关于 $s$ 的凸性和极限可微性。式 (2) 右端为真实齐次场的读数。

令 $\Psi(h)=h\Sigma'(h)$，取 $s=\log4$，由[表面谱表示](../rootwave/area.md#两组根)及 (2)，在发散集上有
$$
 \begin{aligned}
     2\Sigma(h)&\ge \Psi(h)
            \gtrsim h^2 \chi(h)^{3/2},\qquad \chi(h)=M(h)/h,\\
     \Psi(h)&\gtrsim h^\gamma,\qquad
        \gamma=
         \begin{cases}
            1-\eta/(2(3+\eta)),&N=2,\\
            1,&N\ge3.
          \end{cases}
 \end{aligned}                                                       \tag{3}
$$
这里及下文只取充分小的正 $h$。第一行用 $T_h(x)\lesssim(1+|x|)^{-1}$ 的[最大相关界](../../../ising-to-o-n/work/continuity/maximal.md)，球半径取 $c\sqrt\chi$ 后至少半数横向质量在球外，再用坐标对称。第二行在 $N\ge3$ 用[按真实一次矩取切面](../pressure/seam.md)。XY 用[严格等温线](../../../ising-to-o-n/work/xy-cft/amplitude/thermal.md#结论)的 $\eta>0$，从 $\beta_\chi$ 由 Ginibre 传到各 $\beta\ge\beta_\chi$。

特别是发散集上 $\int_{(0,1]} t^{-1}d\Gamma_\beta(t)=\infty$，其中 $\Gamma_\beta$ 为面积谱。若该积分有限，[谱表示](../rootwave/area.md#两组根)中 $\Psi(h)/h=\int 2h/(h^2+t^2)\,d\Gamma_\beta(t)$ 由控制收敛趋零，矛盾。无须求出任何一个根的局部密度。

## 表面谱近零的质量

在 $\beta\in\mathcal D_N,\ m_*=0$ 取 $M(h)\lesssim h^\alpha$，如[全分量实场上界](../sampling/sparse.md)的 $\alpha=3/61$。置 $b=(1+\alpha)/2$。由[表面压强上界](../rootwave/upper.md#有限盒和体极限)取 $\mu=t^b$，并用 $g(\mu)\lesssim\mu^2$，有 $\Sigma(t)\lesssim t^b$。从而
$$
 \boxed{\qquad
      t^{\,\gamma(2-b)/(2-\gamma)}
          \ \lesssim\ \Gamma_\beta([0,t])\ \lesssim\ t^b
              \qquad(0<t\ll1).
       \qquad}                                                       \tag{4}
$$
右侧直接由谱表示。左侧取 $0<h\le t$，有
$$
   \Psi(h)\le
       2\Gamma_\beta([0,t])+2(h/t)^2\Psi(t).
$$
在 $t$ 以外的谱上逐点比较核即可。令 $h$ 为 $t^{(2-b)/(2-\gamma)}$ 的充分小固定倍数，末项可被 (3) 下界的一半吸收。这给出 (4)。例如每个固定 $N$ 都有 $\Gamma_\beta([0,t])\gtrsim t^{90/61}$，XY 的幂可以严格减小。若 $\gamma$ 取一，(3) 同时给出比这个逐尺度下界更强的负一阶矩发散。

有序点的近零质量另有[平方根首项](../rootwave/area.md#两组根)。发散且无磁化时，(3) 与 (4) 尚不能使该首项为正，也没有作相邻温度之间的比较。

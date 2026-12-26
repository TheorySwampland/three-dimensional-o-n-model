# 由一组有向场端预测另一组计数的方差

**有限图推导，待复核。** 任意连通有限铁磁 XY 图，非负纵场 $h=u+v$，两组均非零，允许同址，用标号区分。取[有向场腿表](cloud.md#格点上的精确过程)，$A$ 是强度 $u$ 这组的全部位置、重数及正负号，$N_A,N_B$ 是两组场腿总数。按实际场 $h$ 记
$$
      \mu_A=E N_A=\sum_i u_i m_i(h),\qquad
      T=u^{\mathsf T}K_h v,\qquad
      m_i(h)=\langle X_i\rangle_h,\quad
                 K_h(i,j)=\langle Y_iY_j\rangle_h .
$$
只改第二组的对数强度，$v\mapsto e^w v$，记第一组表的律为 $P_w$。

## 结论

在 $w=0$，
$$
 \boxed{\quad
    I_{B\to A}
      := \operatorname{Var}\left[\partial_w\log P_w(A)|_{w=0}\right]
       = \operatorname{Var}\big(E[N_B\mid A]\big)
       \le C\sqrt{\mu_A T}.
 \quad}                                                            \tag{1}
$$
$C$ 为绝对常数。若固定普通边，把两组场改为 $p u,q v$，在 $p,q$ 位于给定正实紧区间时，(1) 仍能以 $C_I\sqrt{\mu_A T}$ 计费。特别，任意实 $b$ 有
$$
     \|\sqrt{P_b}-\sqrt{P_0}\|_2
                       \le C_b |b|\,(\mu_A T)^{1/4}                 \tag{2}
$$
且 $C_b$ 在有界段一致。这里估计的是**整份有向场腿表**，并未把它替换成只给出 $N_A$。

## 两个对数导数

对 $A$ 的一个实现 $\xi$，以 $P_\xi$ 表对应的复荷表，$C_w(P_\xi)$ 为只有纵场 $e^w v$ 时的归一化荷矩。定义
$$
       F(w)=\log Z(u+e^w v)-\log Z(e^w v),
             \qquad a(w,\xi)=\partial_w\log C_w(P_\xi).
$$
连通及 $v$ 非零使所有荷矩在实轴为正。按第一组展开有
$$
       P_w(\xi)=c_u(\xi) C_w(P_\xi)e^{-F(w)},\qquad
             c_u(\xi)=\prod_{i,\pm}\frac{(u_i/2)^{n_{i,\pm}}}
                                                {n_{i,\pm}!}.
$$
由 Ginibre，$a\ge0$。由场端展开或整表计数变权，
$$
 \begin{aligned}
    \partial_w\log P_w(A)&=a(w,A)-F'(w)
                              =E_w[N_B\mid A]-E_w N_B,\\
              E_w a(w,A)&=F'(w),\\
      \operatorname{Var}_w a(w,A)&=F''(w)-E_w\partial_w a(w,A).
 \end{aligned}                                                     \tag{3}
$$
由 $K_h h=m(h)$ 及横核随场逐点不增，
$$
             0\le F'(0)=v\cdot [m(u+v)-m(v)]\le T\le\mu_A .          \tag{4}
$$
上界最后一步也是 Ward。对一般 $w$，将 $v$ 改成 $e^w v$ 即可。

## 每加一枚标记的代价

对任意 $k\ge1$，有
$$
  \left|\partial_w^k\log C_w(P_\xi)\right|\le C_k N_A(\xi),
                 \qquad w\in\mathbb R .                            \tag{5}
$$
写 $Z_{P}(a)$ 为加荷表 $P$ 的未归一化配分，用彼此独立的正负荷变量，两个变量同取 $a_i$ 表示轴向场。在正负荷变量的开右半平面，$Z_P$ 仍是稳定整函数，因为它由原配分对指定变量按标号逐次微分并乘二得到。可先对[半平面稳定多项式逼近](../../lee/response.md)微分，导数保持稳定或恒零，取极限后正实点的严格正性排除恒零。每次添一枚标签 $\lambda$ 的比 $Z_{P+\lambda}/Z_P$ 是对应的两倍对数偏导，其实部非负，见[复场的一致有界性](../../lee/slit.md#复场的一致有界性)。令两种变量取 $e^w v$，允许部分位置为零，先给零位加正数再趋零，Hurwitz 及实轴正性保证分母无零。故此比在 $|\Im w|<\pi/2$ 中有正实部，在实轴为正。其对数虚部有绝对上界。在任一实中心的单位圆上取虚部的 Fourier 系数，所有 $k\ge1$ 阶导数至多为 $C_k$。依次加完 $N_A(\xi)$ 枚即得 (5)。这些界及绝对收敛的计数指数矩也保证 (3) 可逐项微分。

相同方法对原配分给出
$$
                     |F'''(w)|\lesssim \mu_A\qquad(|w|\le1).        \tag{6}
$$
具体写 $F(w)=\int_0^1 \sum_i u_i m_i(r u+e^w v)\,dr$。固定 $r$，此磁化在带中为实部非负的解析函数，实点非负。用[半平面估计](../../lee/slit.md#复场的一致有界性)或半径一圆上实部的 Fourier 系数，三阶导数的模由实中心值乘常数上盖。实中心 $|w|\le1$ 时，$m_i(r u+e^w v)\le m_i(e h)\le e m_i(h)$，最后用 Ward 与横核单调性。对 $r$ 积分即得 (6)。

## 方差和一般比例

若 $f\ge0$ 于 $[-1,1]$ 且 $\sup|f''|\le L$，在与导数反向的长度 $s\in(0,1]$ 上展开得
$$
         |f'(0)|\le f(0)/s+ Ls/2
                      \lesssim f(0)+\sqrt{L f(0)}
$$
末项指对 $s$ 优化后的上界。取 $f=F'$ 用 (4)、(6)，再取 $f=a(\cdot,\xi)$ 用 (5)，得
$$
       |F''(0)|\lesssim\sqrt{\mu_A T},\qquad
       |\partial_w a(0,\xi)|
             \lesssim\sqrt{N_A(\xi)\,a(0,\xi)}.
$$
第二式亦用了 $a(0,\xi)\lesssim N_A(\xi)$。对第二项取平均，以 Cauchy 和 (3)、(4) 即得 (1)。

若 $c\le p,q\le C'$，新 $\mu_A$ 至多为 $C_I\mu_A$。新 $T$ 至多为 $C'^2 u^{\mathsf T}K_{c h}v$。当 $0<c<1$ 时有
$$
           c^2 u^{\mathsf T}K_{c h}v\le u^{\mathsf T}K_h v
$$
因为左边恰为两组同时缩小后的角曲率，见[正场角曲率比较](../../lee/phase/rayleigh.md)。$c\ge1$ 直接用横核单调性即可。最后 $\|\partial_w\sqrt{P_w}\|_2=\sqrt{I_{B\to A}(w)}/2$，沿段积分即是 (2)。

## 有限比例的似然比

若 $b\ge0$，则对每一实现 $\xi$，
$$
    0\le \log C_b(P_\xi)-\log C_0(P_\xi)
                         \le b\,E_b[J\mid A=\xi] .                   \tag{7}
$$
这里 $J$ 是实际单份实色配对中连接两组的路径条数，右侧先在 $e^b v$ 的第二组上读数。确切地，在第一组保留每枚标号的向量 $(1,\pm\mathrm i)$，第二组全为第一轴单位向量。给定 $\xi$ 后按照[实场单腿抽取](../../large-charge/fieldpair.md#实场下的单腿抽取)逐次先读从第一组发出的全部开路。每个第一组标记只能接异号标记或一枚真正第二组场端。各配对因子为二或一，均非负。读完这些开路后的余振幅为 $p$，保留配分比 $Z_p(e^b v)/Z_{\mathbf1}(e^b v)$。逐段的比相消，开路中与第二组相接者各显式带一次 $e^b$，除此以外对 $b$ 没有依赖。逐路把第二组降回 $v$，余配分比由 Ginibre 只增大，故 $C_0(P_\xi)/C_b(P_\xi)\ge E_b[e^{-bJ}\mid A=\xi]$。取对数用 Jensen 即得上界，下界用 Ginibre。

对 $\xi$ 按 $P_b$ 求和会把第一组每枚向量还原成 $e_1$。在相对角上读每条开路的端点，得
$$
       E_b J= u^{\mathsf T}K_{u+e^b v}(e^b v),\qquad
       E_b e^{zJ}\le \exp[(e^z-1)E_b J]\quad(z\ge0).
$$
事实上两组相对转角 $\theta$ 的配分比是 $E_b(\cos\theta)^J$，故用[相对角零点分解](../../lee/phase/angle.md#相对转角的零点)即可。于是两组剂量在任意给定正紧段，固定第一组只改第二组时，$D(P_b\Vert P_0)\lesssim_I T$ 及反向同阶。正向用 (7)，反向只用 (4) 积分和 (7) 下界。

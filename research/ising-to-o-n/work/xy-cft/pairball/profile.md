# 一个磁点对所见的整条光面密度

**条件推导，待复核。** 只假设三维自由 XY 在 $\beta_\chi$ 有[非零全格距磁极限 W](../normalization.md)。沿用[中点公式](midpoint.md)，归一两点为 $|x|^{-2\Delta}$，$d=\Delta-1/2\in(0,1/4)$。令 $a,b,V_A,V_B>0,\ V=V_A+V_B,\ X=a+b$。对位于相反楔的两枚磁点
$$
        x_A=(a,-V_A,y_A),\qquad x_B=(-b,V_B,y_B)
$$
用 $u,v,y$ 坐标。记 $\rho(a,b,V;y_A,y_B;y)$ 为横向读数
$$
        i\langle\phi(x_B)\Omega,P_h\phi(x_A)\Omega\rangle
                   =\int h(y)\rho(a,b,V;y_A,y_B;y)\,dy .           \tag{1}
$$
先对外槽取光滑内紧测试。此处 $P_h$ 是[光面测度积分](../action/moment.md)。为后用，写
$$
    \rho_z(y)=2^{2\Delta}\rho(1-z,1+z,2;0,0;y),\qquad -1<z<1 .
$$

## 正剖面及恢复

有一个归一的正算子值测度 $M$，作用于
$$
                  \mathcal K_1=L^2(\mathbb R_+,r^{2d-1}\,dr)
$$
的一次半径空间。记 $g_x(r)=e^{-xr^2}$，$x>0$。对全部连续有界横向函数 $h$，(1) 取以下光滑密度，
$$
 \begin{aligned}
    \rho&=c_\Delta(ab)^{-\Delta}
       \int_0^\infty p^{2\Delta}e^{-p V_*}
                       K_{p/a,p/b}(y-\bar y)\,dp,\\
    K_{x,x'}(Y)&=
       \left\langle g_{x'},\int e^{-(x+x')(Y-s)^2}M(ds)\,g_x\right\rangle,
       \\
     \bar y&=(b y_A+a y_B)/X,\qquad
                      V_*=V+(y_A-y_B)^2/X .
 \end{aligned}                                                      \tag{2}
$$
$c_\Delta>0$ 由 $\int\rho=\Delta X(XV_*)^{-1-\Delta}$ 确定。特别 $\rho_0$ 是正密度，质量 $\Delta/2$。给定全部 $\rho_z$ 即可唯一恢复 $M$。$M$ 为偶测度，且
$$
      \int s^2\,\langle f,M(ds)f\rangle
                 = \|\widehat R I\mathcal H_{2d}f\|^2
                          \ \le \int r^2|f(r)|^2 r^{2d-1}\,dr ,       \tag{3}
$$
其中 $\mathcal H_{2d}$ 是[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)，$I$ 是一次质量嵌入，$\widehat R$ 是外楔交半径。

确实，在 $p>0$ 上取光面测度的逐谱中心化
$$
      \widehat M(h)=p^{-1}\int h(y-Y)\,d\mu(y),\qquad
                  Y=P_y^{\rm moment}/p,\quad
                  P_y^{\rm moment}=\int y\,d\mu(y).
$$
这些算子与 $p,Y$ 强交换，与横向平移和推进也交换，因为 $\mu$ 同时搬动横坐标及同倍伸缩能量。按[去掉 Weyl 变量](../action/radial.md#去掉横向坐标)，只作用在重数空间上。用 $I\mathcal H_{2d}$ 压缩即得 $M$。空间横向反射在一次重数上恒等，故 $M$ 偶。二阶矩及其界正是[两个谱序](../atlas/causal.md#三种半径)。由于光面测度交换，恢复原测量时只需以 $p M(ds)$ 读 $h(Y+s)$。

下面把两个外点同时作虚推进。对实推进参数 $t$，在 (1) 的两个外槽都代入 $(u,v)\mapsto(e^t u,e^{-t}v)$，读数同乘 $e^t$。它延拓至 $t=i\pi/2$。具体在右槽用正频指数 $\exp(iu\ell+ivp+iky)$，$\ell=(m^2+k^2)/(4p)$，左槽取共轭后的指数再代入同一复参数。对 $0<\Im t\le\pi/2$，两槽均衰减。紧支光滑外槽在 $t$ 逼近实轴时各固定能量图范数局部一致有界，可在 $u,v$ 上分部积分任意次，因 $a,b,V_A,V_B$ 有正余量。故 $|P_h|\le\|h\|_\infty p$ 使配对全纯并有连续实边，实轴相等给带内相等。虚推进后乘子为 $i$，正好得到 (1) 的相位。这里先把原 $P_h$ 配对乘 $e^t$，不另在推进后乘 $i$。

右槽变为 $\exp(-a\ell-V_Ap+iky_A)$，左槽同理。作 $k$ 的 Fourier 变换及 $m$ 的 Hankel 对合，右槽在 $Y,r$ 坐标为
$$
            (2p/a)^\Delta
             \exp\!\left(-pV_A-p\big((Y-y_A)^2+r^2\big)/a\right)
$$
乘固定谱归一常数。使用 $dp\,dY/p$ 作外部积分，$P_h$ 给出一份 $p$，对两份 $Y$ 高斯配方即得 (2)。绝对可积性可用归一测度的 Cauchy 不等式，$\|g_x\|\asymp x^{-d/2}$，和横向高斯积分。固定位置及各阶微分还可直接用 $K$ 的高斯上界，导数多付 $p$ 的非负幂。所有此类配对在外端内紧片上取光滑代表，亦可把 $h$ 截断后换为 $y^2$，用 (3) 控制。若需在实边取二次权，则用[一次导数图](../coboundary/parabola.md#一次生成元)控制 $p(Y^2+R_1^2)$ 的形式，外槽的同一分部积分估计适用。

取 $y_A=y_B=0$。相似变换给出
$$
    \rho(a,b,V;0,0;y)=
        (XV)^{-\Delta}\,\frac2V\,\frac2{\sqrt{XV}}\,
                 \rho_{(b-a)/X}\!\left(\frac{2y}{\sqrt{XV}}\right) .
                                                                    \tag{4}
$$
可用伸缩 $\sqrt{XV}/2$ 加推进使 $u,v$ 分别乘 $X/2,V/2$，光向动量和横向密度各付相应的倒数。由 (2) 对 $V$ 的 Laplace 唯一性，恢复全部 $K_{x,x'}$，因为正实轴上连续。再对 $Y$ 作 Fourier 变换，去掉非零的高斯因子，就得到 $\langle g_{x'},M(ds)g_x\rangle$。高斯族由 Laplace 唯一性全备，故得全部 $M$。

## 自相似横向剖面

以下条件等价。

* 存在一份函数 $\ell_0$，对 $-1<z<1$ 有
$$
             \rho_z(y)=\frac{1}{\sqrt{1-z^2}}\,
                     \ell_0\!\left(\frac y{\sqrt{1-z^2}}\right).
                                                                    \tag{5}
$$
* 全体 $M(h)$ 在一次半径上对角。即存在一份偶概率 $\nu$，对所有有界连续实函数 $h$，
$$
            (M(h)f)(r)=\int h(r\sigma)\,d\nu(\sigma)\, f(r).
                                                                    \tag{6}
$$

由 (4)，(5) 等价于 $(ab)^\Delta\rho(a,b,V;0,0;y)$ 除了 $V,y$ 外只依赖 $1/a+1/b$。用刚才的 Laplace 和 Fourier 恢复，恰等价于全部 $\langle g_{x'},M(h)g_x\rangle$ 只依赖 $x+x'$。把 $g_x$ 换为 $g_{x+s}$ 和把 $g_{x'}$ 换为 $g_{x'+s}$ 得到同一读数，所以 $M(h)$ 与 $e^{-sr^2}$ 交换，$s>0$。由单重谱它是乘法算子。再用物理伸缩给出的 $r$ 和位置同倍伸缩，得到 (6)。严格地，用可数稠密连续测试加常函数一取公共逐点概率，紧支截止趋一的单调极限排除无穷远质量。把每个概率沿 $\sigma\mapsto\sigma/r$ 推出后，在 $\log r$ 的每个有理平移下几乎处处相同，故几乎处处为同一个概率。反向由 (6) 直接成立。

这时 $B_o(t)\equiv1-\int\sigma^2\,d\nu(\sigma)$ 为常数，因 (3) 的右侧乘同一个比例就是左侧，再用[一次半径的乘子](../atlas/causal.md#质量差与零半径)。把 (6) 代入 (2)，对 $p$ 作 Gamma 积分，并用总质量归一，得
$$
  \boxed{\quad
  \ell_0(y)=
      \frac{\Delta\Gamma(2+2d)}{\sqrt\pi\,\Gamma(d)\Gamma(3/2+d)}
        \int d\nu(\sigma)\int_0^\infty
             \frac{r^{2d-1}\,dr}{[1+r^2+(y-r\sigma)^2]^{2+2d}} .
        \quad}                                                      \tag{7}
$$
亦即
$$
      \ell_0(y)=\frac{\Delta\Gamma(2+d)}
                         {2\sqrt\pi\,\Gamma(3/2+d)}
                 (1+y^2)^{-2-d}
          \int \frac{d\nu(\sigma)}{(1+\sigma^2)^d}\,
          {}_2F_1\!\left(d,2+d;\tfrac12;
                    \frac{y^2\sigma^2}{(1+y^2)(1+\sigma^2)}\right).
                                                                    \tag{8}
$$
确实将 $r$ 换成 $\sqrt{(1+y^2)/(1+\sigma^2)}\,t$，用偶性保留展开中的偶次项，再对 $t$ 积分取 Beta 因子即可。各项均非负。特别 (8) 中提掉外部显式因子后，关于 $y^2/(1+y^2)$ 的第 $n$ 项系数除以 $(d)_n(2+d)_n/((1/2)_n n!)$，得到同一份 $[0,1]$ 正测度的 $n$ 阶矩。

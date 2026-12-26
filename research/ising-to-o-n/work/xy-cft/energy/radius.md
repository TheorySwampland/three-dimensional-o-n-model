# 单位速度与整个补因子

**研究推导，待复核。** 取三维最近邻各向同性 XY 在 $\beta_\chi$ 的真自由平面。用[八个内插入的周期图](../modular/array.md)和[同层取样](../modular/touch.md)将[整块回传](../intersect/bridge.md)的时间提高到任意严格小于空间余量的值。不需要二进压强平均或真平面量子互信息的额外上界，不识别两个临界点。

## 结论

按格步计时，$A$ 为真时间零面的正转移，$H=-\log A$，$P_\lambda=\mathbf1_{\{H\le\lambda\}}$。这里 $A$ 单射。事实上任一有限三角多项式 $W$ 在周期横截面的单位真空 $\Omega$ 上有[一致逆一步界](inverse.md#多出的分数步) $\|A^{-1}W\Omega\|\le C_W$。对柱函数 $u$ 在
$|\langle u,W\Omega\rangle|\le C_W\|Au\|$
两边取[真实整面极限](../equality/free.md#回到真实整数面)，右侧平方只需两步真空矩。由柱函数稠密性及 $W\Omega$ 的稠密性得单射。

固定 $0<v<1$。令 $R$ 逐格趋于无穷，$S_R=[-R,R]^2$。存在 $\epsilon,\lambda_0,\Gamma,c>0$，使任意支在 $S_{\epsilon R}$ 的同层磁乘子收缩 $W$ 及任意作用在 $S_R$ 的**整个补因子**上的量子收缩 $Y$ 都满足
$$
 \begin{split}
   G_{R,t}(W)&=\int_{\mathbb R}
        \frac{e^{-s^2/(4\Gamma R)}}{\sqrt{4\pi\Gamma R}}\,
                     e^{i(t+s)H}W e^{-i(t+s)H}\,ds,\\
 \sup_{|t|\le vR}
   \|P_{\lambda_0}[G_{R,t}(W),Y]P_{\lambda_0}\|&\le e^{-cR}.          \tag{1}
 \end{split}
$$
$Y$ 可带任意辅助空间。特别地，对 $\chi\in C_c^\infty(-v,v)$、每个 $p>0$ 有
$$
 \boxed{\quad
 \left\|P_{\lambda_0}
       \left[\int \chi(s)e^{isRH}W e^{-isRH}\,ds,\ Y\right]
                          P_{\lambda_0}\right\|\le C_{\chi,p}R^{-p}.
 \quad}                                                             \tag{2}
$$
固定一列具有共同紧支撑和各阶导数界的测试时，常数也可统一。取有限正余量后 $\epsilon,\lambda_0$ 可以很小。这里没有给出微观高能中间态未经滤波的逐点实时间估计。

## 先在宽周期上取高斯

在[时间格点对偶](lift.md#时间格点上的对偶界)中取 $d,T=4qd,L=qd,U,h$ 及其整除条件，选择 $h'<h$，使
$$
            vR<h'd,\qquad (1+\delta)d/2<R
$$
均有固定比例余量，其中 $\delta>0$ 可充分小，$d/R$ 趋于固定正数。取空间周期 $n,n$，$n/d$ 是可任意大的**固定**整数，先不指定数值。在原点取内柱宽 $d$、高 $u=d+b$，$b<\delta d/2$。取 $W$ 在内柱中心的规定范围内，$Y$ 作用在周期面中 $S_R$ 的任意补部。

以 $A_n$ 表示此周期面范数归一的正转移。对这个 $A_n$ 按[式 (2)](lift.md#时间格点上的对偶界)定义 $B_l$，仍有
$$
     \left\|\sum_l\rho_l B_l\right\|
             \le e^{o(d)}
                    \big(p(\rho)+e^{-c_0d}\|\rho\|_1\big),            \tag{3}
$$
其中 $c_0,U$ 不随 $n/d$ 改变。这里可直接取 Hilbert–Schmidt 范数，不做横向棋盘。

具体地，算子和的 Hilbert–Schmidt 平方有两个时间槽，只有一根内柱。取[短图的权 (4)](../equality/full.md#在短图上选权)，在该处用 $w=0,\ g'=g$。沿 $y$ 将内段从 $b$ 加至 $u$，外段从 $b$ 加至 $n-u$。外双面两端增加 $S_{2(n-d)}^{u-b}$ 与 $(S_n\otimes S_n)^{n-u-b}$；内双面增加 $S_{2d}^{u-b}=S_{2d}^d$。这些 $S$ 的横截面另一个周期均为 $T$。外插入在两个无权时间切口上，按[时间反射](../equality/extend.md#两张平方图的伸长)去掉。内侧新增板 $D$ 仍保留两个时槽的全部有号和。正转移范数支付体积项，故
$$
       \left\|\sum_l\rho_l B_l\right\|_2^2
           \le e^{C_q b+Cg+o(d)}
              \left(\frac{\operatorname{Tr}DD^*}
                     {\|S_{2d}\|^{2d}}\right)^{1/4}.                \tag{4}
$$
确实有权 Cauchy 中，内振幅的平方只多乘 $\|D\|/\|S_{2d}\|^d$，开根后再用 $\|D\|^2\le\operatorname{Tr}DD^*$。原时间归一化多出的 $\operatorname{Tr}A_n^{T}$ 至多 $e^{o(d)}$。将[联合八点界 (6)](lift.md#时间格点上的对偶界)代入 (4) 再开平方，先任取小的固定 $b/d,g/d$，后用同一左侧取上极限，得到 (3)。$D$ 的普通环面为 $2d,2d,T$，始终与 $n$ 无关。

按[一份全纯函数](lift.md#一份全纯函数)对每个标量矩阵元用有限维凸分离和高斯围道，得到该页 (8)。高斯在格步单位中的乘子为
$$
              f_t(\omega)=\exp(it\omega-\Gamma_d d\,\omega^2)
$$
其中 $\Gamma_d$ 可取为某个固定正数，误差指数和热留白撤除前的高斯参数均与 $n/d$ 无关。还可将 $\Gamma_d d$ 改成 $\Gamma R$，其中 $\Gamma>0$ 固定。比如取 $\Gamma$ 使 $\Gamma R\ge\Gamma_d d$ 且 $\Gamma R\le 2\Gamma_d d$，对原高斯再卷积方差 $2(\Gamma R-\Gamma_d d)$ 的高斯，在上面的 $vR<h'd$ 余量中用指数尾。由此存在 $\alpha,\Lambda,c_2>0$，使
$$
  \left\|P_{\Lambda,n}[G^{(n)}_{R,t}(W),Y]P_{\Lambda,n}\right\|
                     \le e^{-c_2d}\qquad(|t|\le vR).                \tag{5}
$$
这里右上标表示在周期面计算，$P_{\Lambda,n}$ 是相应能带。$Y$ 可带维数 $e^{\alpha d}$ 的辅助空间，代价为逐矩阵元放大 $e^{\alpha d}$ 及撤白 $e^{2q d\Lambda}$。故 $\alpha,\Lambda,c_2$ 可以在 $n/d$ 选定以前固定。只有起用的 $d$ 门槛允许依赖所选的周期比。

## 回传的参数次序

现在选固定大整数 $D_0$，令 $m=D_0d$。此后都用[指数精度局部实现](../intersect/gaussian.md)及[整块回传](../intersect/bridge.md)中的 $m,n$。需说明下列三个量可同时满足。

* **短多项式。** 此处 $|t|/m\le vR/(D_0d)$，高斯系数 $\gamma=\Gamma R/m$。$D_0$ 取大后，两者都足够小，且 $\gamma$ 有固定正下界。因而[短次数多项式](../intersect/gaussian.md#两种次数的同一对多项式)在周期面和真平面均给次数 $Cm$、幂系数绝对和 $e^{Cm}$、低能输入误差 $e^{-c_3m}$。同样用于 $W^*$。这一步的参数在紧的正 $\gamma$ 区间中一致。长次数的交换逼近在此由 (5) 给出，不要求用短多项式贯穿 $vR$ 的全部时间。
* **固定外能带。** (5) 的误差为 $e^{-(c_2/D_0)m}$。在[有限次数的酉扩张](../intersect/gaussian.md#有限次数的酉扩张)中，先选 $J_0=1000$ 及该处的 $J$。对 $0<u_0<\min(\alpha/4,\Lambda/4)$ 有
$$
             2\operatorname{rank} P_{u_0,n}
                   \le 2e^{du_0}\operatorname{Tr}A_n^d
                   \le e^{\alpha d}.
$$
  最后一项只用[固定比例热迹](../../ising-iii/cone.md#正交与对角周期的热迹)，允许次指数依赖 $n/d$。这里用 $d$ 步，因而 $u_0$ 不随外面加宽而变小。再取该文的频率半宽小于 $u_0/(100J)$、$\lambda\le u_0/2$ 及充分小的 $\sigma>0$，得到同一个支在 $S_R$ 上的算子 $Z$，其范数至多 $e^{\sigma m}$，与所求高斯作用及伴随在 $P_{\lambda,n}$ 输入上的误差均至多 $e^{-J_0\sigma m}$。缩小 $\sigma,\lambda$ 后短多项式的误差亦满足此界。全部选择均已与 $n/d$ 脱离。
* **镜像错移。** 取上述 $C,\sigma,\lambda$ 后，按[四个误差块的错移](../intersect/bridge.md#在错开的时刻读取误差)先选外推次数比例，再选很小的固定时间错移比例。最后才取 $n/d$ 为充分大的固定整数，满足几何整除条件，使 $R/n,m/n$ 足够小。具体地，设四份时间中心至少相隔 $s n$，所需条件包括 $Cm<sn/4$ 及
$$
                 \lambda(\lfloor sn/4\rfloor-Cm)-C_1 m
                                      \ge J_0\sigma m .
$$
  两式均可通过增大 $n/d$ 实现。该处 $\kappa=m/n$ 是固定正数。真平面的最后能带 $\lambda_0$ 可在此时再取很小的正常数，使 $\lambda_0 n/2\le50\sigma m$。

这样[真格点上的同一算子](../intersect/bridge.md#放开横截面)满足
$$
    \|(Z-G_{R,t}(W))P_{\lambda_0}\|
      +\|(Z^*-G_{R,t}(W)^*)P_{\lambda_0}\|\le e^{-20\sigma m}.
$$
因 $Z$ 与整个补因子及其任意辅助作用严格交换，立即得 (1)。这里无需对无限平面的 $P_{\lambda_0}$ 作秩估计。由[高斯卷积的有限逆热展开](../modular/crossing.md#光滑时间窗)，在物理时间 $t/R$ 上高斯热参数为 $\Gamma/R$，得 (2)。

## 局部实现

在 $1/2<\theta<1$ 下对 $e^{itH}W e^{-itH}$ 作频宽 $R^{-\theta}$ 的光滑能量转移滤波。对每个 $v'<v$ 和 $|t|\le v'R$，由[高斯反卷积与只限输入](../intersect/local.md#仅限制输入端)，存在支在 $S_R$ 的 $Z_R(t)$，范数至多任意先定的 $1+\epsilon'$，在某个固定较小原格能带的输入上，算子及伴随的逼近误差均为任意幂小。滤波窗可在选定 $\epsilon'$ 后确定。指数大范数的 $Z$ 只用于中间回传。

在[非高斯复返磁列](../modular/joint.md#进入同一份非高斯磁极限)上，沿与[有界盒 (10)](lift.md#真实低能与磁极限)相同的磁场涂抹和图核心步骤，(2) 适用于任一开坐标矩形 $I$ 的**完整余因子**。具体地，在每个紧支小窗选中心及内接方形，半径严格大于所用的最远时间，再取 $v<1$ 使 $v$ 倍半径仍大于该时间。于是
$$
   j^*[Y_a]j\in M\big(\{(t,x):x\in I,\
                    |t|<\operatorname{dist}_\infty(x,I^c)\}\big)'
             \quad \text{对任意 }Y_a\in\mathcal B(I_a^c),\
                                      \|Y_a\|\le1 .                   \tag{6}
$$
这里 $\mathcal B(I_a^c)$ 表示[有限点平方根分解](plane.md#一个任意增长的有限外部)中的整个余因子。由[同时纯化](../action/recovery.md#同时搬动一组向量)，每个上述磁代数中的酉及其伴随都可在 $I_a$ 内同时强实现。对一般有界开集，若只取其中每个内接坐标方形的对应磁开集所生成的代数，同一结论原样适用。

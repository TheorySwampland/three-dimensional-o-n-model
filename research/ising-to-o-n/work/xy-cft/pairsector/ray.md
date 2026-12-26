# 类空动量转移上的横向无迹算子界

**条件定理，研究推导待复核。** 用[光面测度与真实应力的关系](../pairball/boost.md)，条件仍为 W、H、(P)，亦可取 W、U。不需要磁四点共形。以 $T$ 表[实时间应力](wightman.md)，时间能量为 $H_0$。测试张量用上指标，实时间度规为 $\operatorname{diag}(1,-1,-1)$。本页证明，当**动量转移**严格类空时，横向无迹部分在整个能量空间只有一次能量费用。也给出接近零锥时的一致版本。

## 按零线合成

令 $e=e_\theta=(\cos\theta,\sin\theta)$，$e^\perp=(-\sin\theta,\cos\theta)$，$N=(1,e)$。对空间点 $x\in\mathbb R^2$ 记
$$
        r=e\cdot x,\qquad y=e^\perp\cdot x,\qquad
        s=t-r,\qquad v=t+r .
$$
相当于[光面公式 (1)](../pairball/boost.md#由局域推进荷识别光面测度)中取第一空间轴在 $-e$ 方向，故 $s$ 为横过光面的坐标，$\partial_v=N/2$。以 $P^{\theta,s}_{h}$ 表在该方向、该张 $s$ 平面上的光面测度积分。具体就是在所引公式中作空间转动或反射，再作保持 $v$ 坐标不变的平移。测试 $h$ 只读横向坐标 $y$。对复数测试也有
$$
       \|P^{\theta,s}_h\psi\|\le\|h\|_\infty\|H_0\psi\|,\qquad
       |\langle\psi,P^{\theta,s}_h\psi\rangle|
                      \le\|h\|_\infty\langle\psi,H_0\psi\rangle .
                                                                    \tag{1}
$$
由[共同正测度](../action/moment.md#无穷远不留权)和 $0\le P_v\le H_0$ 即得。

先取 $h(\theta,s,y)=\partial_y^3 G(\theta,s,y)$，其中 $G$ 在圆周上光滑，在 $s,y$ 中光滑紧支。定义
$$
       K^{\mu\nu}(t,x)=\int_0^{2\pi}N^\mu N^\nu
                           h(\theta,t-r,y)\,d\theta .
$$
则在 $\mathcal D_\infty$ 上有算子等式
$$
 \boxed{\qquad
      T(K)=2\int_0^{2\pi}\!\int_{\mathbb R}
                     P^{\theta,s}_{h(\theta,s,\cdot)}\,ds\,d\theta .
       \qquad}                                                     \tag{2}
$$
右边按向量积分。因 (1)，它在 $\operatorname{Dom}H_0$ 上有意义。对移动方向、平面及一致变化的测试，强可测性可由固定测试的群协变、强连续性及 (1) 给出。因 $dt\,d^2x=ds\,dv\,dy/2$ 和 $T_{vv}=T(N,N)/4$，所得系数为二。

先说明左边的读法。在 $\mathcal D_\infty$ 上，[能量块估计 (3)](wightman.md#时间约定和能量块)只需测试及有限阶时间导数的一阶绝对范数。令 $\beta$ 如所引光面公式，把 $h$ 乘 $\beta(v/L)$ 再积分得 $K_L$。对每一固定阶 $l$，
$$
                \|\partial_t^l(K_L-K)\|_1\to0 .
                                                                    \tag{3}
$$
确实对 $R=|x|$ 很大时，非零部分要求 $|y|\le C$，故在两段长度 $O(R^{-1})$ 的角上 $|r|\asymp R$，而且 $|\,|t|-R\,|\le C'$。用
$$
    \frac{d}{d\theta}G(\theta,t-r,y)
             =(\partial_\theta-y\partial_s-r\partial_y)G
$$
解出 $\partial_y$ 后对全导数分部积分会出现 $r^{-1}$，但当导数落到先前出现的 $y$ 因子时又会付 $R$。以下改用横坐标给出准确计数。

在两段上直接改用 $y$ 积分，$r=\pm\sqrt{R^2-y^2}$，$\theta=\theta(y)$，$|d\theta/dy|=1/|r|$。将
$\partial_y^3G(\theta(y),t-r(y),y)$
按链式法则改为关于 $y$ 的全导数并分部积分。等价地，先把三个偏导放到核
$$
      N(\theta(y))^{\otimes2}\,\beta((t+r(y))/L)\,|r(y)|^{-1}
               \delta_{\theta(y)}(d\vartheta)\delta_{t-r(y)}(ds)
$$
上，再同 $G(\vartheta,s,y)$ 配对。$\theta$ 的第 $j$ 阶导数为 $O_j(R^{-j})$；$r$ 的一、二阶导数均为 $O(R^{-1})$，三阶导数为 $O(R^{-3})$。所以三阶分部积分至少多 $R^{-2}$，连同 Jacobian 给 $O(R^{-3})$。所有时间导数同样成立，常数对 $L\ge1$ 一致。积分体积按 $R\,dR$ 计，足够可积。小 $R$ 处直接有界。令 $L\to\infty$ 即得 (3)。以上同样适用于 $G$ 在 $s,y$ 上为 Schwartz 函数的情形，用固定尺寸分盒，常数只需随盒心坐标的固定幂。具体在 $R\ge 4(1+|y_{\rm box}|)$ 仍作上述换元，其余区域直接用支撑体积即可。

为证 (2)，先把方向限制在充分窄的角段。由于 $s$ 有界，可在两边选两份固定的小开球，使它们对全部这些 $\theta,s$ 都严格落在相应的相反楔内，且有统一的正余量。只需沿所选中间方向取足够远的两点。以两区的光滑局域制备作为 $A,B$，可在 $K_L$ 的积分中使用[相反楔的极限](../pairball/boost.md#比较两份推进)。极限在角、平面和所用测试的紧族中受统一上盖控制，因为该文的两条尾界分别只用两份制备的固定能量图范数及共同支撑的测试半范数。也可直接在大 $|v|$ 处把 $T$ 移至真空一侧，再用该文的[真空上界 (4)](../pairball/boost.md#真空侧的估计)，二进段费用 $O(|v|^{-5/4})$。故在这些制备的真空向量之间可取极限，(3) 识别其为 (2) 左边。

两小开球的制备真空向量各自在 $\mathcal D_\infty$ 的图拓扑稠密。先用更小开球的真空循环性作 Hilbert 范数逼近，再在平移及 Lorentz 群上作共同光滑小平均。平移平均压住任意固定能量图范数，紧集内的 Lorentz 变换在各图范数有统一界。最后让平均核趋于单位。因而等式传到全部 $\mathcal D_\infty$。对角作分割后相加得到 (2)。对 Schwartz 的 $G$，按 (3) 的分盒结论及 (1) 可在两端取紧截断极限。本步先合成一份可积的时空测试，不必在一般两端向量之间单独交换一条无穷零线上的极限。

## 反解类空动量

取对称 Schwartz 测试 $F^{\mu\nu}$，Fourier 约定为
$\widehat F(\omega,k)=\int e^{-i(\omega t+k\cdot x)} F(t,x)\,dt\,d^2x$。先设 $\widehat F$ 紧支于 $|k|>|\omega|$，并满足
$$
    \omega\widehat F^{0\nu}+k_i\widehat F^{i\nu}=0,\qquad
         \widehat F^{00}-\widehat F^{11}-\widehat F^{22}=0 .
                                                                    \tag{4}
$$
定义 $k^\perp=(-k_2,k_1)$。在 $(s,y)$ 上取同符号的二维 Fourier 变换，令
$$
 \boxed{\quad
     \widehat h(\theta,\omega,\eta)=
                \frac{\operatorname{sgn}\eta}{4\pi}
        \left(\eta\widehat F^{00}(\omega,k)
                  - k^\perp_i\widehat F^{0i}(\omega,k)\right),
               \qquad k=-\omega e+\eta e^\perp .
       \quad}                                                      \tag{5}
$$
则 $h$ 为前节允许的 Schwartz 测试，因为在 $\eta=0$ 的共同邻域内为零。相应的 $K=F$。

确实直接按 $s,r,y$ 积分得到
$$
        \widehat K=\int_0^{2\pi} 2\pi\,\delta(\omega+k\cdot e)
                    N^{\otimes2}\widehat h(\theta,\omega,k\cdot e^\perp)
                      \,d\theta.
$$
对给定类空频率写 $\rho=\sqrt{|k|^2-\omega^2}$，有两份解 $e_\pm$，分别满足 $k\cdot e_\pm^\perp=\pm\rho$，角导数的模均为 $\rho$。$N_\pm=(1,e_\pm)$ 是在频率协向量核内两条互不平行的零向量。故 (4) 的张量空间恰由 $N_\pm^{\otimes2}$ 张成。写 $\widehat F=a_+N_+^{\otimes2}+a_-N_-^{\otimes2}$，则
$$
       a_++a_-=\widehat F^{00},\qquad
       \rho(a_--a_+)=k_i^\perp\widehat F^{0i}.
$$
于是 (5) 恰为 $\rho a_\pm/(2\pi)$。所选频率在两解外不贡献，故确有 $K=F$。

令 $C_F=2\int d\theta\,ds\,\sup_y |h(\theta,s,y)|$。由 (1)–(2) 得
$$
 \boxed{\qquad
      \|T(F)\psi\|\le C_F\|H_0\psi\|,\qquad
      |\langle\psi,T(F)\psi\rangle|
                     \le C_F\langle\psi,H_0\psi\rangle .
       \qquad}                                                     \tag{6}
$$
它们在 $\mathcal D_\infty$ 上成立，第一式给出到 $\operatorname{Dom}H_0$ 的连续延拓。$F$ 为实时该延拓本质自伴。说明最后一点，同一估计用于 $\partial_t F$，得与 $H_0$ 的交换子也有一次图范数界。可用[预解式论证](../energy/flow.md#平滑与自伴性)，即取 $R_\epsilon=(1+\epsilon H_0)^{-1}$，交换子 $[T(F),R_\epsilon]$ 是 $\epsilon R_\epsilon[H_0,T(F)]R_\epsilon$，一致有界且强趋零。在伴随域使用该式便由 $R_\epsilon$ 得图逼近。原光滑域是 $\operatorname{Dom}H_0$ 在能量图范数下的核心，故也是所取闭包的核心。

## 直至零锥的费用

(5) 只用 $\widehat F$ 的三个分量，**没有** $\rho$ 的负幂。取任意满足 (4) 的 Schwartz 张量，允许其 Fourier 支撑跨越零锥。选光滑 $\lambda$ 在 $(-\infty,1]$ 上为零、在 $[2,\infty)$ 上为一，令
$$
          \widehat F_\epsilon(\omega,k)
              =\lambda\big((|k|^2-\omega^2)/\epsilon^2\big)
                                                    \widehat F(\omega,k).
$$
则 $T(F_\epsilon)$ 在 $\operatorname{Dom}H_0\to\mathcal H$ 的算子范数收敛，极限满足 (6)，仍用 (5) 的 $h$，并且
$$
        \|(T(F_\epsilon)-T_{\rm sp}(F))\psi\|
                                \lesssim_F \epsilon\|H_0\psi\|
                    \qquad(0<\epsilon\le1).
                                                                    \tag{7}
$$
这里 $T_{\rm sp}(F)$ 按所给类空截止的极限定义。对任一固定阶时间导数也有同一结论。

事实上 (5) 上的截断只依赖 $\eta^2/\epsilon^2$。对 $(s,y)$ 作逆 Fourier 变换，将 $s^2$ 移成两次 $\omega$ 微分，给出
$$
       \int\sup_y|h(s,y)|\,ds
           \lesssim\int
                 (|\widehat h|+|\partial_\omega^2\widehat h|)
                                                    \,d\omega\,d\eta .
$$
在 (5) 中按 $\eta$ 固定微分，$\omega$ 导数不接触符号或截断，所余在 $|\eta|\le C\epsilon$ 处只付 $O_F(\epsilon)$。未截断时也有相同的可积上界，因 $|k|^2=\omega^2+\eta^2$。先取远处光滑截断可从紧频率的 (6) 得到每个 $F_\epsilon$ 的估计，继而得 (7)。

这一结论控制了真实应力在类空动量转移上的横向无迹部分。任意紧支时空的测试一般还有类时转移。只从 (2) 不能把同一费用直接用于紧支的[局部平移荷](charge.md)，也未估计标量迹。

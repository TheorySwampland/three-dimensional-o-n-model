# 同向点链的总快度谱

**研究推导，待复核。** 固定 GG 普通配平点。用[纯单位荷空间和倾斜传播](tilted.md#结论)，在 $t,x$ 平面内转动，第三坐标记 $y$。本页把任意阶的角频率问题移到**有界的倾斜能量窗**，窗宽无须随快度增大。关键是把各相邻间隔的能量动量取同一份正加权和，给出一个两维的 Helmholtz 方程。中间谱不作正测度假设。

## 总谱

固定一份平衡的 $2n$ 枚单位正负荷排序，$k=2n-1$。写 $F(Z_1,\dots,Z_k)$ 为纯点配分，$Z_j=(t_j,x_j,y_j)$ 是从第 $j$ 枚到第 $j+1$ 枚的位移。取
$$
    A=\prod_{j=1}^k
           (\partial_{t_j}+i\partial_{x_j})^{a_j}
           (\partial_{t_j}-i\partial_{x_j})^{b_j},\qquad
                 w=\sum_j(a_j-b_j).
$$
任取常数 $c_j>0$ 和 $y_j\in\mathbb R$，在平面内取比例位移，置
$$
                 f_A(T,X)=(A F)\big((c_j T,c_j X,y_j)_{j=1}^k\big).
$$
所用导数在限制位移**以前**作，允许阶数任意。此函数在平面去原点上实解析，且 $f_A(R_{\pi/2}Z)=e^{iw\pi/2} f_A(Z)$。确实 $A(F\circ R_\theta)=e^{-iw\theta}(A F)\circ R_\theta$，旋转逐个作用于各段。

令第 $j$ 个内部切口上的谱变量为 $(E_j,p_j)$，对应 $(H,P_x)$，第三坐标平移留在算子中。设
$$
        E=\sum_j c_j E_j,\qquad p=\sum_j c_j p_j,\qquad
        \lambda=(E^2-p^2)^{1/2},\qquad
        (E,p)=\lambda(\cosh\xi,\sinh\xi).
$$
总谱上 $\lambda\ge\lambda_*>0$。由[带荷扇区的锥及配平隙](../lattice/boost.md#质量曲面)，每个切口在闭未来锥内，首截面在单位正或负荷中，故可用 $c_1$ 乘该扇区的正隙。这里不必给中性截面去真空。

存在支在上述锥内的分布 $\rho_A$，使
$$
                    f_A(T,X)=\langle\rho_A,e^{-TE+iXp}\rangle,
                                    \qquad T>0 .                   \tag{1}
$$
具体在各个切口插入谱投影，在最外两端取真空，点型记为 $M_i$，为 $\mathcal M_1(0)$ 或其形式伴随。对切口谱用共同乘子
$$
     \phi(E,p) \prod_j (-(E_j+p_j))^{a_j} (-(E_j-p_j))^{b_j},       \tag{2}
$$
另在每个切口留 $e^{iy_jP_y}$。若 $\phi$ 在 $E\le C$ 紧支，则可在每一切口先限 $E_j\le L=C/\min c_j$。把 $\phi$ 展开为两变量 Fourier 积分，每一频率给各段独立的酉平移，故绝对积分由 $\|\widehat\phi\|_1$、(2) 的幂和[有限能带点型](../bound/sandwich.md#结论)控制。这样给出分布，在各固定紧集上只用 $\phi$ 至多四阶导。

这一做法允许任取更大的能量截断，也允许按乘子支撑从其它谱窗限制各段。确实在更大的有限能带内，先将各切口谱按小格划分取代表点，得有限求和，随后送小格直径趋零。对每一 Fourier 频率，指数乘子在有界谱上按范数收敛，其余用绝对积分。故只读各个切口的真实谱支撑。可在所需窗外留任意固定小余量，不必在切边取代表点。以下用的投影都允许这样放宽。

在 $l\le E\le l+2$ 上逐个点型用
$\|\Pi_L M_i\Pi_L\|\le C_\delta e^{2\delta L}$，$\delta>0$ 任意，$\Pi_L=\mathbf1_{H\le L}$。故此带分布界由至多四阶导数乘 $C_\epsilon e^{\epsilon l}$ 控制，$\epsilon>0$ 任意。这里和下文大带上的支撑体积及幂次都可吸收到任意小的指数。对锥外先乘光滑截断以控制测试体积。于是 (1) 中的配对可按单位能量带求和。它等于原核，因为在每段先留小于 $c_j T/3$ 的两份正传播给点板，剩余的谱乘子连同全部导数有指数尾。也可先在所有切口作有限能带的乘积，再按此估计撤去，给同一值。

## 在总质量上拼接

令
$$
    u(T,X)[\chi]
         =\langle\rho_A,e^{-TE+iXp}\chi(\lambda)\rangle ,
                  \qquad \chi\in C_c^\infty(0,\infty),\quad T>0.
$$
这里 $\lambda$ 是平面质量，已包含第三动量的贡献。在 $T\ge r>0$ 上各固定阶空间导数对 $\chi$ 的连续半范数至多按 $|X|$ 的固定次幂增长。若 $T$ 本身也大，把其导数产生的幂吸收到 $E\ge\lambda_*$ 的衰减中即可。在每个质量紧集上，$\lambda$ 的谱变量导数只产生 $E$ 的幂，由 (1) 的带界可用。

在另外三个有向时间图按四分之一转动及因子 $e^{iw\pi/2}$ 定义同类分布。它们在交域相同。确实在共同的正投影点，对 $\cos(a\lambda)$ 用幂级数，两图各自收敛于 $|a|$ 充分小的圆盘，因为 $\lambda\le E$，有限阶谱微分也可由指数余量吸收。每个系数都是 $f_A$ 的相应次平面 Laplace 幂乘相同常数。两图相同的余弦变换沿实 $a$ 各有小复邻域，故在整根实轴相合。实轴上的变换至多多项式增长，对 $\chi$ 的偶延拓取 Fourier 反演即得所需。于是
$$
       (\Delta_{T,X}-\lambda^2)u=0,\qquad
              u(R_{\pi/2}Z)=e^{iw\pi/2}u(Z)                        \tag{3}
$$
在平面去原点上按质量分布成立。

## 圆上的 Green 公式

存在取值于 $\mathcal D'(0,\infty)$ 的弱整函数 $W_A(z)$，满足
$$
 \boxed{\begin{aligned}
     W_A(z+i\pi/2)&=e^{iw\pi/2}W_A(z),\\
     \langle\rho_A,h(\lambda,\xi)\rangle
                &=\int_{\mathbb R}
                             W_A(\xi)[h(\,\cdot\,,\xi)]\,d\xi ,
                         \qquad h\in C_c^\infty((0,\infty)\times\mathbb R).
 \end{aligned}}                                                    \tag{4}
$$
对紧支 $\chi$，$\log^+|W_A(z)[\chi]|\le C_\chi e^{|\Re z|}$。第二式是推前到 $(\lambda,\xi)$ 后的密度公式，不另乘 Jacobian。

取任意 $r>0$，令 $\zeta=\lambda(\cosh z,-i\sinh z)$，在质量分布上乘光滑因子，定义
$$
   W_A(z)=\frac1{4\pi}
       \int_{|Z|=r}e^{\zeta\cdot Z}
              \left((\zeta\cdot n_Z)u(Z)-\partial_{n_Z}u(Z)\right)dS(Z).
                                                                    \tag{5}
$$
这里 $n_Z$ 为外法向。由 (3) 和 $\zeta^2=\lambda^2$，右侧与 $r$ 无关。固定 $r$ 后质量紧集上只需有限阶导，给出整性和增长界。因 $\zeta(z+i\pi/2)=R_{\pi/2}\zeta(z)$，(3) 给第一行。

为证第二行，把 $\zeta$ 换成 $(\omega,-i q)$，$\omega=(\lambda^2+q^2)^{1/2}$，先乘任意 $\phi(\lambda,q)$ 光滑紧支，再积分 $dq$。以 $T=\pm R$ 和 $X=\pm L$ 的矩形代替圆，取 $R>r$，送 $L\to\infty$。在侧面，$q$ 积分及所有所需的 $\lambda$ 导数按 $L$ 任意次幂下降；按两侧的坐标图读 $u$ 及其导数，故侧面积分为零。两端面上先完成 $q$ 积分再对 $X$ 作 Fourier 反演。上端用 (1) 的带界，$X$ 积分令 $q=p$，出现因子
$$
           \frac{2\pi}{4\pi}(\omega+E)e^{R(\omega-E)}=E .
$$
下端用相反图，导数给 $\omega-E$ 的倍数，在 $q=-p$ 恰为零。这里的等式是把 $\lambda=(E^2-p^2)^{1/2}$ 代回后的光滑函数恒等式，因此也可配于谱分布。上述反演可先对有限能带作，再以 $e^{-RE}$ 和各导数的多项式界撤去。于是左边用 $q=\lambda\sinh\xi$ 换元，右边是 $\langle\rho_A,E\phi(\lambda,p)\rangle$。取
$$
     \phi(\lambda,q)=
       \frac{h(\lambda,\operatorname{arsinh}(q/\lambda))}
            {\sqrt{\lambda^2+q^2}}
$$
便得 (4)。整个推导保留了质量分布，未将多个不对易投影之间的乘积当作联合正测度。

## 固定的倾斜能量窗

令
$$
    \mathcal U_A(z)=e^{-w z}W_A(z),\qquad
    C_L(u)=\big\|\mathbf1_{K_u\le L}\,\mathcal M_1(0)\,
                      \mathbf1_{K_u\le L}\big\|_{\mathcal P} .
$$
$\mathcal U_A$ 的虚周期为 $i\pi/2$。$C_L(u)$ 对每个有限实 $u$ 都有定义，因 $K_u\ge e^{-|u|} H$。由空间坐标反射配合全荷反号，$C_L(-u)=C_L(u)$。

对固定的 $\chi\in C_c^\infty(0,\infty)$ 及 $\eta\in C_c^\infty(\mathbb R)$，置
$$
           g(z)=\int\eta(v)\mathcal U_A(z+v)[\chi]\,dv .
$$
这是整函数，仍有上述虚周期及 $\log^+|g(z)|\le C e^{|\Re z|}$。有一个与实快度 $u$ 无关的有限 $L$，使
$$
                           |g(-u)|\le C\, C_L(u)^{2n}.             \tag{6}
$$
确实用 (4) 时总谱乘子为
$$
                     \chi(\lambda)\eta(\xi+u)e^{-w\xi}.
$$
令 $E'_j=E_j\cosh u+p_j\sinh u,\ p'_j=p_j\cosh u+E_j\sinh u$，总量同记撇号。则 $(E',p')=\lambda(\cosh(\xi+u),\sinh(\xi+u))$ 在固定紧集，各切口有 $0\le E'_j\le E'/c_j$。故可在所有切口限 $K_u\le L$，预留一份余量。$e^{wu}$ 与 (2) 中各 $E_j\pm p_j$ 变为 $E'_j\pm p'_j$ 所得的因子完全相消。余下乘子是
$\chi(\lambda)\eta(\xi+u)e^{-w(\xi+u)}$，是 $(E',p')$ 上与 $u$ 无关的光滑紧支函数。仍用两变量 Fourier 积分，每一频率只给酉乘子和 (2) 中已按撇号算的有界幂。最外两端是真空，故每枚点型至多付 $C_L(u)$。这就得到 (6)。换为相反荷型时用伴随即可。

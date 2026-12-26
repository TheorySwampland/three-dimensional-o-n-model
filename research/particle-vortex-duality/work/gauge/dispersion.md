# 零横动量下两条传播线的系数

**研究推导，待复核。** 计算[单流二阶修正 (2)](self.md#有限环面上的二阶式)在对称时间差分后的长程部分。这里外部总空间动量为零，内部空间动量相反。粗格中未知的光滑二次项由[先于 $d$ 取得的指数](self.md#在选粗格距前保留衰减率)控制。两条长传播线所接的三阶导数，最终只需[细格的裸三阶式](label.md#物理高斯核)。

## 要计算的量

固定 $\mu=\sqrt{8\kappa}$。给定任意有限 $R>1+\mu$，下文在选择 $d$ 时再加一个依赖 $R$ 的正上界。先固定 $K$ 充分大于 $R+1+\mu$，再取 $d$ 小，使 $Kd<\pi/4$，且 $(K+\mu+1)d$ 小于下文固定的局部衰减指数的充分小倍数。可取 $K=100(R+1+\mu)$。记
$$
E_q=\sqrt{1+|q|^2},\quad \omega_q=\sqrt{\mu^2+|q|^2},
\quad \Lambda_q=E_q+\omega_q,\qquad
\mathcal D_d(M)=2\cosh(dM)-2\cosh d .
$$

外部窗取[单流切向窗](branch.md#空间波与时间窗) $f_0=e_0 u_0(y)\psi(s)$，$\psi$ 为中心在零的时间帽，$w(0)=\int u_0(y)\,d^2y=\sqrt d$，$L(M)=\int e^{Ms}\psi(s)\,ds$。此处 $L(M)$ 是标量函数，另记细粗比为 $l=5^N$。令
$$
Z=\big(\tau_d+\tau_{-d}-2\cosh d\big)Y(f_0),\qquad
A(t)=-\sum_{z\in\mathbb Z^2}\mathbb E[Z\,\tau_{t,dz} Z] .
$$
负号来自切向时间反射。对每个固定的 $t=nd$，$n$ 为足够大的正整数，
$$
\boxed{\begin{aligned}
\limsup_{\ell\to\infty}\left|\frac{A(t)}{e^2}-B(t)\right|
&\le C_{d,R} e^{-Rt},\\
B(t)&=\frac{|w(0)|^2}{d^2}\int_{|q|\le K}
  \frac{1+q_1^2}{E_q\omega_q}
  \left(\frac{\mathcal D_d(\Lambda_q)\Lambda_q L(\Lambda_q)}
              {1-\Lambda_q^2}\right)^2
  e^{-t\Lambda_q}\frac{d^2q}{(2\pi)^2}.
\end{aligned}} \tag{1}
$$
$C_{d,R}$ 不依赖整数 $n$，不过第一行先固定 $n$ 再令 $\ell\to\infty$。第三个尺度 $R$ 先于 $d$ 选择，这一点在解释谱时保留。

## 时间差分后的外部响应

取细格距 $\epsilon=d/l$。在有限环面及固定 $N$ 的热力学极限中，时间差用
$$
\mathcal D^\epsilon=\tau_d+\tau_{-d}-2\cosh(d E^\epsilon_0),\qquad
E^\epsilon_0=2\epsilon^{-1}\operatorname{arsinh}(\epsilon/2).
$$
过 $N\to\infty$ 时系数趋于所需值。把取过时间差的粗面表在所有粗空间平移上相加，记对应的标签线性表为 $a$，$v=Ca$，$z_a=GP^\mathsf T a$，用[标签三阶恒等式 (2)](label.md#粗细三阶恒等式)的记号。$z_a$ 只占物理矢量 $B$，因为 (1) 中粗曲率不读任何其它坐标。它在空间为常数，且仅有第 $1$ 个空间分量。$v=Pz_a$。

具体地，面测试按 $Y$ 的物理归一写为 $\epsilon^3$ 乘细格物理旋度的站点和。[面平均到帐篷的公式](axis.md#有限个面上的下界)说明空间平移和使两根空间轴上的权恰为常数，时间剖面为
$$
\frac{w(0)}{d^2}\psi_\epsilon(s),\qquad
\psi_\epsilon\big(\epsilon(j+1/2)-d\big)
=\frac{\#\{0\le a_1,a_2<l:\ a_1+a_2=j\}}{l}.
$$
因而未取时间差的物理响应是此剖面的格差分经一维格 Green 算子 $(-\Delta_\epsilon+1)^{-1}$ 传播。正号是把面 $12$ 中 $-\partial_2 B_1$ 分部积分。Green 核相隔 $m$ 步的值正比于 $\exp(-\epsilon E^\epsilon_0 |m|)$，周期情形再取周期和。离开剖面一个粗步以上，时间差分精确消去两侧指数。因此 $z_a$ 支在 $|s|\le3d$ 内，$v$ 也只占固定个粗时间层，在大环面用周期距离理解。其值一致有界，因一维格 Green 核的物理一阶差分有一致绝对和界。按空间常数表示，随着 $\epsilon\to0$，$z_a$ 的分量趋于
$$
\frac{w(0)}{d^2}\,
(\tau_d+\tau_{-d}-2\cosh d)\,P_1'(s),\qquad
P_1(s)=\tfrac12\int e^{-|s-v|}\psi(v)\,dv .
\tag{2}
$$
只需在固定时间区间作物理 Riemann 和，格 Green 核为 $\epsilon e^{-\epsilon E^\epsilon_0 |m|}/(2\sinh(\epsilon E^\epsilon_0))$ 配物理格体积元，其一阶差分在原点外逐点收敛并一致有界。

由[整个平面上的比较](self.md#整个空间平面)，先在真实侧取完原有两次极限。右侧的参考高斯项在时间够大时为零，因为 $v$ 与另一份面表互离。由[局部核 (4)](self.md#在选粗格距前保留衰减率)和 $v$ 的时间支撑，未知项除 $e^2$ 后至多 $C_d\exp(-c_*t/d)$，其中 $c_*>0$ 在 $d$ 前固定。其余 $O_*(E_0^3)$ 项除 $e^2$ 后在 $\ell\to\infty$ 时消失。因此只需求 (2) 式所指的两传播线项 $\mathcal B(a,\tau_t a)$，再除以粗格空间点数。对这项先在固定 $N$ 取热力学极限，存在性见[标签公式](label.md#粗细三阶恒等式)。固定 $N$ 时求和核及局部矩阵绝对可和，以下每空间格点的式子也就是该极限。

## 两种低能传播

写 $k_j=2\sin(\epsilon q_j/2)/\epsilon$，$j=0,1$，对 $m=1,\mu$ 令
$$
b^\epsilon_m(q)=2\epsilon^{-1}\operatorname{arsinh}
   \left(\epsilon\sqrt{m^2+|k|^2}/2\right),\qquad
g^\epsilon_m(q)=\frac{\epsilon}{2\sinh(\epsilon b^\epsilon_m(q))}.
$$
两物理格点或键中心 $x,x'$ 的时间坐标分别为 $s<s'$，空间坐标为 $y,y'$。在 $s'-s>2\epsilon$ 时，[物理核 (3)](label.md#物理高斯核)的时间反演给
$$
\begin{aligned}
G_s(x,x')&=\int e^{iq\cdot(y-y')} g^\epsilon_\mu(q)
                  e^{-b^\epsilon_\mu(q)(s'-s)}\frac{d^2q}{(2\pi)^2},\\
G_B(x,x')&=\int e^{iq\cdot(y-y')} g^\epsilon_1(q)
                  e^{-b^\epsilon_1(q)(s'-s)}
                  (I_3+K_q K_q^\mathsf T)\frac{d^2q}{(2\pi)^2},\\
K_q&=(k_0,k_1,-i\sqrt{1+|k|^2}).
\end{aligned} \tag{3}
$$
积分在细格 Brillouin 区。第二式按两个所测分量的实际键中心分别取值。标量式可从一维二阶差分方程直接得出，矢量式把差分作用到标量核，各半格相位合回键中心。非零时间差避开二次格差分的局部项。这里用双线性转置，$I_3+K_q K_q^\mathsf T$ 是秩二投影，因为 $K_q^\mathsf T K_q=-1$。

对每种标签的 $C$ 按 (3) 及 $P$ 作两侧块平均，保留 $|q|\le K$ 称为低频项。给出这一截断和长距离公式的统一性。对充分细的格，$b^\epsilon_m(q)\ge c(m+|q|)$，可取 $c=1/8$，且 $g^\epsilon_m(q)\le 1/(2\sqrt{m^2+|k|^2})$。块平均读到的时间与所在粗层差至多 $2d$，是总权一的实系数组合。在相隔 $s'-s\ge 8d$ 时，Pin 变量的局部项已经消失。未留部分在平面 Fourier 乘子范数及其逆变换上均为
$$
O_d\big(e^{-K(s'-s)/32}\big).
\tag{4}
$$
确实，对每份粗平面动量把 $q+2\pi n/d$ 的细像求和，归一多固定因子 $d^{-2}$。每像代价至多 $C_d(1+|q+2\pi n/d|)^2 e^{-(m+|q+2\pi n/d|)(s'-s)/16}$，留下半个指数足以将所有像求和。对固定有限个较短时间层直接用 $C$ 的有界行和。

记 $J_a$ 是[式 (2)](self.md#有限环面上的二阶式)中的站键矩阵。它在共同空间平移下不变。由 $v$ 的支撑和[导数的指数率](self.md#在选粗格距前保留衰减率)，除 $e$ 后，它关于两标签的粗时间 $s_i/d,s_j/d$ 及相对空间格距有一致指数尾，指数 $\gamma_1>0$ 可在选择 $d$ 前固定。先把两端的两个标签分别限制在各自中心时间的 $t/8$ 内。截掉部分对 $\mathcal B/e^2$ 的贡献至多 $C_d e^{-\gamma_1 t/(16d)}$，用 $C$ 的行和即可。在保留部分，两线的时间距离至少 $3t/4$，故可由 (4) 舍去任一高频线，代价至多 $C_d e^{-3Kt/128}$。这里用平面 Fourier 计算，每空间格点的一条闭合求和只需在一个粗 Brillouin 区上积分，另一线的频率由动量守恒固定。

在两线均取低频时，可把先前对标签的时间限制去掉，并始终使用 (3) 中的有向指数，即使在补回的尾部两时间的次序改变。这只是延拓指数函数求和。代价仍为 $C_d e^{-\gamma_1 t/(32d)}$，因为每份长到外部的指数增长率至多 $K+\mu+1$，而 $d(K+\mu+1)$ 可取小于 $\gamma_1/100$。以上各误差均可由 $C_{d,R}e^{-Rt}$ 控制。

## 三阶导数在低频线端的取值

两条低频线的空间动量恰为 $q,-q$，因两者之和模 $2\pi/d$ 为零且 $Kd<\pi/4$。计算其中一端的 $U_3(v,\cdot,\cdot)$。在较早的一端，每条线携带 (3) 中的增长指数，较晚的一端从其自身时间起带负指数。具体地，矢量线在较早端取细变量方向
$$
B_{\rm in}(s,y)=b\,e^{iq\cdot y+b^\epsilon_1(q)s},
\quad b\in\operatorname{ran}(I_3+K_q K_q^\mathsf T),
$$
站线取
$$
s_{\rm in}(s,y)=e^{-iq\cdot y+b^\epsilon_\mu(q)s}.
$$
均无 $Z$ 分量，各分量按自身中心取值。记作 $z_B,z_s$。则以每个粗空间点的值理解，有
$$
\boxed{\qquad
U_3(v,Pz_B,Pz_s)=\mathcal F_3(z_a,z_B,z_s).
\qquad} \tag{5}
$$

给出证明以排除由非线性块平均引起的附加顶点。在远将来的粗时间 $S\in d\mathbb N$，取纯键与纯站标签源 $b_S,c_S$，各为一层上波数 $q,-q$ 的平面波，分别乘 $e^{b^\epsilon_1(q)S}, e^{b^\epsilon_\mu(q)S}$。在[粗细三阶式 (2)](label.md#粗细三阶恒等式)中，$a^\mathsf T N_2=0$，另两个 $N_2$ 项因 $z_a$ 只占固定个时间层、$N_2$ 作用距离有界而严格为零。此式在全格固定能量层的平面波上可由有限环面取极限，先对每个固定 $S,N$ 用网格动量逼近，空间体积除以粗点数，按指数局域传递。

固定 $N$ 令 $S\to\infty$，由 (3)，$G P^\mathsf T b_S,G P^\mathsf T c_S$ 在固定粗时间层上只剩所写的低频方向。其余细像因 $Kd<\pi/4$ 而具有严格更大能量。在右端细变量处，纯键源可选择三个分量。块平均 $\mathcal B_N$ 作用到细波时为逐分量的非零倍数，因每个分量是各轴上连续 $l$ 点均值及本键轴上再一次均值的乘积。对空间动量 $|q|\le K$ 每个几何和非零，对纯虚时间频率每项为正。$\mathcal P$ 同理。故可选择两源系数，吸收 $g^\epsilon_m$ 与平面 Fourier 归一，使极限恰为任意所需 $z_B,z_s$。两列 $Z$ 的源响应只在远端固定宽度内，局部极限为零。对左端含有无限时间和的 $U_3$，上述响应以常数乘 $e^{(K+\mu+1)|s|}$ 控制，常数允许依赖固定的 $N$，用 (3) 的有限像与源附近的有限层即可。由 $J_a$ 的指数尾可传极限，且 $C b_S=P G P^\mathsf T b_S$，同理适用于站源。因此得到 (5)。对较晚端取远过去源，同理成立。这里始终使用有向指数解，并未对无穷体积的 Hessian 在谱极点上直接求逆。

## 求和与极限

在 (5) 右端使用[裸三阶系数 (4)](label.md#物理高斯核)。由于 $z_a$ 只占空间第 $1$ 向的键，较早端值为
$$
2e\,d^2 b_1\,\cos(\epsilon q_1/2)\,
\epsilon\sum_s (z_a)_1(s)\exp\big((b^\epsilon_1(q)+b^\epsilon_\mu(q))s\big).
\tag{6}
$$
这里 $b_1$ 为矢量极化的第二个空间分量。每粗空间格点有 $l^2$ 条同向细键，贡献面积 $d^2$，站变量在键端的两次取值给余弦。较晚端用相反的时间指数。从 (2) 得到极限中的两个时间积分。置
$$
D(M)=\int e^{-Ms}
(\tau_d+\tau_{-d}-2\cosh d)P_1'(s)\,ds
=\frac{\mathcal D_d(M) M L(M)}{1-M^2}.
$$
先在 $|\operatorname{Re}M|<1$ 作分部积分，差分后的核紧支，故等式延拓并移去 $M=\pm1$ 奇点。$P_1'$ 为奇函数，所以两端的值分别趋于 $-2e\,w(0)b_1 D(\Lambda_q)$ 与 $2e\,w(0)b_1 D(\Lambda_q)$。

最后说明常数。用 (3) 对两端作收缩，两个空间 Fourier 积分在共同相对平移求和后变为
$d^{-2}\int_{|q|\le K}d^2q/(2\pi)^2$。这由 $\sum_{z\in\mathbb Z^2} e^{id z\cdot(q+q')}$ 的周期 Fourier 公式得到，或直接对两条低频线用平面 Parseval。两个 $g^\epsilon_m$ 在极限中给 $1/(4 E_q\omega_q)$，矢量线的第 $1,1$ 元给 $1+q_1^2$。在应用 (5) 时只需把秩二矩阵分成列与行的和，因它是对称幂等矩阵，两端均在所用像空间。两端系数相乘的负号由定义 $A(t)$ 的反射负号抵消。对固定低频盘上述式子一致有界，故可在积分内送 $\epsilon\to0$，得到 (1) 的 $B(t)$。这完成对每个固定 $n$ 的比较。

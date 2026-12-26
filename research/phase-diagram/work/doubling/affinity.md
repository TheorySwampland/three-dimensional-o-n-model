# 固定长宽比的两层亲和度及全部横向振子

研究推导，待复核。取三维最近邻单位球面，$2\le N<\infty$，固定有序点，$m=m_*(\beta)>0$，$\rho$ 为体刚度，$A=m^2/\rho$。偶宽 $L$，截面积 $B=L^2$，真空单步 $P$、层律 $\pi$、层平均 $M$ 及方向 $n=M/|M|$ 沿用[方向投影](filter.md)。以下所有长宽比 $r,R$ 均为固定正整数，允许在送宽度极限后再送 $R$ 至无穷。记
$$
 \begin{gathered}
       d=(N-1)/2,\qquad c_N=2^{(N-3)/2}\Gamma(N/2)/\sqrt\pi,\qquad
       \omega_k=2\pi |k|,\quad k\in\mathbb Z^2\setminus\{0\},\\
       B_r=-2\sum_{k\ne0}\log(1-e^{-r\omega_k}),\qquad
       \Theta_r=\operatorname{Tr}P^{rL}
                        \sim \frac1{c_N}(\rho L/r)^d e^{dB_r}.
 \end{gathered}                                                       \tag{1}
$$
最后一式用[固定长宽比的压强](shape.md#结论)及[全部偶宽](even.md)。用 $P^t(s,v)$ 表示对于平稳律的密度。定义非负归一化核
$$
                 U_r(s,v)=\frac{P^{rL/2}(s,v)}{\sqrt{\Theta_r}} .
$$
它的平方乘 $\pi(ds)\pi(dv)$ 是时间周期 $rL$ 的真实对面两层律。

## 结论

给定单位向量 $e$，在首层按 $n(s)=e$ 条件化，记乘积参考律
$$
                   \xi_e(ds\,dv)=\pi(ds\mid n(s)=e)\pi(dv).
$$
使用旋转协变的条件律，即先对稳定 $e$ 的群平均，再共同转到其它方向。$U_r$ 在每个 $\xi_e$ 下均方为一。给定内部变换 $g_L\in O(N)$、横向平移 $y_L\in\mathbb T_L^2$，令 $T_L v=g_L\tau_{y_L}v$，并写
$$
        I_{r,L}(e,T_L)=\int U_r(s,v)\,U_r(s,T_L v)\,d\xi_e .
$$
这是对面两层平方密度在只动第二层时的 Hellinger 亲和度。对任意这类变换，
$$
                I_{r,L}(e,T_L)\le C_r e^{-c_r L|g_L e-e|^2}.          \tag{2}
$$
若
$$
       g_L\longrightarrow 1\oplus G\quad
                  \text{于 }\mathbb R e\oplus e^\perp,\qquad
       \sqrt L(g_L e-e)\longrightarrow a,\qquad
       y_L/L\longrightarrow y\in\mathbb R^2/\mathbb Z^2,
$$
则 $a\in e^\perp$，且
$$
 \boxed{\quad
     I_{r,L}(e,T_L)\longrightarrow
        \exp\!\left(-\frac{\rho|a|^2}{2r}\right)
        \prod_{k\ne0}
         \frac{(1-e^{-r\omega_k})^{N-1}}
              {\det(I-e^{-r\omega_k}e^{2\pi\mathrm i k\cdot y}G)} .
       \quad}                                                       \tag{3}
$$
$k,-k$ 的因子互为共轭，乘积绝对收敛。以下关键是证明全部层变量的亲和度没有小于这个高斯读数。单用有限组低频的弱收敛只能给上界。

平均 $e$ 后，左侧是 $\operatorname{Tr}(T_L P^{rL})/\Theta_r$，这里用变换在层函数上的酉作用。其在[真实立方体扭转](permutation.md)和[固定内部类型及横动量的谱](oscillator.md)中分别使用。核在第二层取变换或逆变换，对迹无影响。

## 首层定向的低频律

由[层均值的集中及层差](aspect.md#结论)，在 $U_r^2\,\xi_e$ 下
$$
              \mathbb P\big(|n(v)-e|\ge z\big)
                              \le C_r e^{-c_r L z^2}\quad(0\le z\le2).
$$
也可直接在未条件化的律下估计 $|M(s)|<m/2$ 及 $|M(v)-M(s)|>c_m z$，这些读数的条件律因旋转不变而不依赖 $e$。因此用 $n(v)$ 到 $e$ 或 $g_L^{-1}e$ 的距离分区，分别作 Cauchy 即得 (2)。

取横向实 Fourier 基，按[两层低频](lag.md#低频联合律)用每点平均归一，$k,-k$ 记一对实余弦及正弦。以 $\Pi$ 表示到 $e^\perp$ 的投影，以下低频坐标使用同一归一化，不随长宽比改变，
$$
              z=\sqrt L\,\Pi n(v),\qquad
              (x_k,v_k)=\sqrt L\,(\Pi s^k,\Pi v^k).
$$
按固定频率依次读取，不在有限图内的模式先置零。可在可数乘积空间作弱收敛。逐坐标紧即给共同紧性，只须把各个紧集的例外概率按可和级数分配。

记 $p_r$ 为 $U_r^2\,\xi_e$ 下这些读数的极限。按[两层协方差 (4) 及其推导](lag.md#低频联合律)，有如下独立高斯律。

* $z$ 在 $e^\perp$ 内各坐标方差为 $r/(4\rho)$。
* 每个 $k\ne0$ 及每个切向分量的一对坐标 $(x_k,v_k)$，方差、协方差分别为
  $$
              \frac{A}{2\omega_k}\coth(r\omega_k/2),\qquad
              \frac{A}{2\omega_k\sinh(r\omega_k/2)}.
  $$

这里直接读自旋层，省去原推导末尾的附加观测。首个方向可以取层均值方向，因为零场下首层模长趋于 $m$，该方向趋于共同方向，$\sqrt L(M(v)-M(s))$ 有联合极限。对条件化的说明如下。未定向的极限包含均匀公共方向，同层低频和层差同时协变。在此联合律中把首层方向转至 $e$，再在 $e^\perp$ 上取均匀转动，给出上述协变条件律。在球面上可取局部连续的转动并按有限覆盖分区，或在一点之外连续选择，例外点为零测集。因此条件化没有对概率为零的事件直接套弱收敛。

在 $U_r^2(s,T_L v)\,\xi_e$ 下，坐标极限 $p_r^T$ 是 $p_r$ 在以下仿射变换下的拉回，
$$
                   z\mapsto Gz+a,\qquad
             x_k\mapsto x_k,\qquad
             v_k\mapsto G(\tau_y v)_k .
$$
确实变换前后第二层方向均趋于 $e$，层差尺度上的偏移为 $a$。对非零模，平移在实正弦余弦对上是转动，纵分量在当前归一化下趋零。

## 两种时间的几何均值

对两有限测度记 $\sqrt{p q}$ 为对任一共同支配测度取两密度的几何均值得到的测度。固定与 $r$ 同奇偶的 $R\ge r$。则 $U_r U_R\,\xi_e$ 下的低频测度趋于
$$
                               \sqrt{p_r p_R}.                       \tag{4}
$$
同样的结论适用于同时在两个核内作用 $T_L$。这一步除了两个概率的各自极限，还需要未归一的总质量。

事实上由核乘积，其总质量为 $\Theta_{(r+R)/2}/\sqrt{\Theta_r\Theta_R}$，条件化不改变量值。归一后是长宽比 $(r+R)/2$ 的真实柱中相隔 $rL/2$ 的两层律。对 $z$，极限方差为 $rR/(2\rho(r+R))$，是原来两个正态密度的几何均值归一后的方差。对 $k\ne0$，令 $D_t$ 为一维平稳高斯核，平稳方差 $A/(2\omega_k)$，相关系数 $e^{-t\omega_k}$，密度相对于平稳律。两层极限密度正比于 $D_{r/2}D_{R/2}$，即[两张切面的高斯计算](lag.md#完整似然的二阶逼近)。归一前 $z$ 部分的几何均值质量为 $(2\sqrt{rR}/(r+R))^d$。非零模质量的乘积由 $\operatorname{Tr}D_t=(1-e^{-t\omega_k})^{-1}$ 得
$$
                      \exp\{d(B_{(r+R)/2}-(B_r+B_R)/2)\}.
$$
总计恰好与 (1) 的迹比极限相同，证明 (4)。

记录一个可积性细节。$p_r$ 对 $p_R$ 有密度，且
$$
                  \int (dp_r/dp_R)^2\,dp_R\le C_r R^d .              \tag{5}
$$
零模直接对正态密度积分。每个非零模的两个主轴分别是和、差，在平稳方差单位下的方差为 $\coth(r\omega_k/4),\tanh(r\omega_k/4)$。因此 $r$ 对 $R$ 的方差比在固定的 $(0,2)$ 紧子区间内，偏离一至多 $C e^{-r\omega_k/2}$。一维正态密度比的二阶矩为 $[t(2-t)]^{-1/2}$，$t$ 为方差比，故乘积一致有界。有限组密度比形成二阶有界鞅，极限给全体的密度，平方根在二阶中收敛。这也说明 (4) 的无穷乘积可由有限组传递。$p_r^T,p_R^T$ 的密度比有相同估计。旋转第二层对非零模给出的两份高斯律也相互绝对连续，可用同一论证，因为本处最大方差与最小方差的比至多 $\coth^2(\pi/2)<2$。

## 亲和度差额的传递

把 $U_r(s,v)U_r(s,T_L v)\xi_e$ 推到上述低频坐标。给定一条宽度子列，可再取子列使它对 $r$ 及所需的可数多个 $R$ 都有弱极限，记为 $\eta_r,\eta_R$。它们由两个平方密度的算术均值控制，故确实紧。又有
$$
                   0\le\eta_r\le H_r:=\sqrt{p_r p_r^T}.
$$
例如有限图先用任意正数 $b$ 把密度夹到两平方密度按 $b/2,1/(2b)$ 的加权和下，取极限后对有理 $b>0$ 逐点取下确界即可。$R$ 同理。

设 $F=\sqrt{dp_r/dp_R}$，$F_T=\sqrt{dp_r^T/dp_R^T}$。由 (4)，
$$
                     \boxed{\quad H_r-\eta_r
                                        = F F_T (H_R-\eta_R). \quad}   \tag{6}
$$
为见这一点，取只读有限个低频的有界连续函数 $\varphi$，有
$$
            \int |U_r-\varphi U_R|^2\,d\xi_e
                                   \to\int|F-\varphi|^2\,dp_R .
$$
对两核同时作用 $T_L$ 后，用同样的低频坐标读取 $\varphi_T$，得对应的 $F_T$ 逼近。在 $\eta_r$ 的任意有界连续测试中分别作这两个替换，Cauchy 使误差按右侧二阶距离控制。有限坐标的有界连续函数在两份二阶空间中分别稠密，且 $\eta_R\le H_R$，故取逼近极限得到 $\eta_r=FF_T\eta_R$。$H_r$ 的等式直接由密度得到。特别
$$
        (H_r-\eta_r)(1)\le C_r R^{d/2}
                                            \sqrt{(H_R-\eta_R)(1)}
                                                                    \tag{7}
$$
由两次 Cauchy 及 (5) 得到，这里测度作用于常数一表示总质量。

## 大长宽比的角核

要使 (7) 右侧趋零，说明大 $R$ 时向完整层核只加一个方向核就能把差额压至指数小。写 $\kappa=2\rho L/R$，在球面均匀概率 $\omega$ 上置
$$
       b(\kappa)=\int e^{\kappa(e\cdot n'-1)}\,d\omega(n'),
           \qquad
       V_R(s,v)=\frac{\exp[\kappa(n(s)\cdot n(v)-1)]}{\sqrt{b(2\kappa)}} .
$$
每个 $\xi_e$ 下 $V_R$ 均方为一。断言
$$
        \limsup_L\|U_R-V_R\|_{L^2(\xi_e)}
               \le [2(1-e^{-dB_R/2})]^{1/2}
               \le C e^{-\pi R} .                                    \tag{8}
$$
由旋转不变，内积等于对首层方向平均后的内积。记 $Y_{q,j}$ 为实正交归一球谐，$h_q$ 为该阶维数。由[方向投影迹的试验 (6)](filter.md#在方向投影上用尽热迹的主项)的逐阶证明，在时间 $RL/2$ 有
$$
        \langle Y_{q,j}(n),P^{RL/2}Y_{q,j}(n)\rangle
             \ge e^{-R q(q+N-2)/(4\rho L)}-o(1)
                                 \qquad(q\le D\sqrt{L/R}),
$$
固定 $D,R$ 先送 $L$。那一证明使用层差的次面积系数和 Jensen，时间只需是整数。

球面核 $\exp[\kappa(n\cdot n'-1)]$ 的各阶系数非负，因为指数点积核半正定。第 $q$ 阶本征值除以常数项 $b(\kappa)$ 后，在同一范围为
$$
                       e^{-q^2/(2\kappa)}+o(1).
$$
事实上取面对 $e$ 的一根切向单位轴 $w$，测量调和多项式 $(e\cdot n'+\mathrm i w\cdot n')^q$ 即得本征值比。该幂模长至多一。在上述球面指数密度下，$\sqrt\kappa\,\Pi n'$ 趋于标准高斯，故沿任何 $q/\sqrt\kappa$ 收敛的子列，积分趋于相应高斯特征函数。球面 Laplace 积分同时给 $b(\kappa)\sim c_N\kappa^{-d}$。

将两份系数乘积在各阶按 $h_q$ 求和。用 $b(\kappa)/\sqrt{b(2\kappa)\Theta_R}$ 作前因子，先在上述有限范围取下极限，再送 $D\to\infty$。乘积的和未计前因子时下极限按同一尺度至少为 $(\rho L/R)^d/c_N$，即[方向投影的同一 Riemann 和](filter.md#在方向投影上用尽热迹的主项)。由 (1) 得 $\liminf\langle U_R,V_R\rangle\ge e^{-dB_R/2}$，证得 (8)。

因为 $T_L$ 保持 $\xi_e$，(8) 也控制两份变换后核的距离。对 $V_R$ 本身在第二层施加 $T_L$ 得到的亲和度，平移无影响，角积分为
$$
      \frac{\int\exp\{\kappa[(e+g_L^{-1}e)\cdot n'-2]\}
                                            \,d\omega(n')}{b(2\kappa)}
                        \longrightarrow e^{-\rho|a|^2/(2R)} .
$$
这正是 $H_R$ 中零模的总质量。其余独立因子的亲和度均至多一。故
$$
         0\le (H_R-\eta_R)(1)\le C e^{-\pi R}.
$$
取同奇偶 $R\to\infty$，(7) 给 $\eta_r=H_r$。对任何原宽度子列都成立。

## 高斯积分

最后计算 $H_r(1)$。零模因子已给出。非零模把上一节前的高斯核 $D_{r/2}$ 按切向分量和实 Fourier 对取张量积。若该空间上的正交作用为 $Q$，则亲和度为
$$
    \frac{\operatorname{Tr}(Q D_r)}{\operatorname{Tr}D_r}
                =\frac{(1-e^{-r\omega_k})^{\dim Q}}
                       {\det(I-e^{-r\omega_k}Q)} .
$$
这里 $D_r$ 表示对应维数的平稳高斯转移。第二式可在 $x\mapsto Qx$ 的对角上积分普通高斯转移密度，换元 $(Q-e^{-r\omega_k}I)x$ 即得。$Q$ 是切向 $G$ 乘该实 Fourier 对上的平移旋转，在复空间分成相反的两个相位。对 $k,-k$ 合计后得到 (3)。

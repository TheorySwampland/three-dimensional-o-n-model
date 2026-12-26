# 有序余弦 XY 的多点远距离费用

**研究推导，待复核。** 用[单点远处场](radial.md)的固定有序温度、$\sigma=\rho_\beta$、$A_T,G_T$ 及 $\psi_\beta$。这里只放任意固定有限个点，先固定宏观距离取[原格大荷极限](flow.md#结论)，再送宏观距离。没有假设原格三向代价 $A$ 有完整旋转对称性。

## 结论

设 $z_i$ 互异，$b_i\ne0$，$\rho=\sum_i b_i\delta_{z_i}$。定义
$$
 \begin{aligned}
   g_i&=\frac{b_i(x-z_i)}{4\pi|x-z_i|^3},
      &U&=\sum_i g_i,\qquad
        P_\rho=\sum_{i<j}\frac{b_i b_j}{4\pi|z_i-z_j|},\\
   E_T(v)&=\int_{\mathbb R^3}A_T(v)-T\sum_i\psi_\beta(b_i),
      &\operatorname{div}v&=\rho .
 \end{aligned}
$$
场要求局部可积，不符时取正无穷。则在强缓增分布空间上，
$$
 \boxed{\qquad
        E_T(v)\ \xrightarrow{\ \Gamma\ }\
              E_\infty(v)=\frac{P_\rho}{\sigma}
                           +\frac1{2\sigma}\|v-U\|_2^2 .
       \qquad}                                                      \tag{1}
$$
右侧有限当且仅当 $v-U\in L^2$ 且无散。两端均可减去 $v(F)$，$F$ 为任一固定实 Schwartz 一形式，且有共同紧性。故
$$
      \lim_{T\to\infty}\max_v\{v(F)-E_T(v)\}
                =U(F)+\frac\sigma2\|P_{\rm tr}F\|_2^2-\frac{P_\rho}{\sigma},
                                                                    \tag{2}
$$
其中 $P_{\rm tr}$ 为二阶空间无散正交投影。全部近极大场趋于 $U+\sigma P_{\rm tr}F$。写 $\rho^T=\sum_i b_i\delta_{Tz_i}$。由 $v(x)=T^2 V(Tx)$，
$$
         \min_{\operatorname{div}V=\rho^T}\int A(V)
             =\sum_i\psi_\beta(b_i)+\frac{P_\rho}{\sigma T}
                                                    +o(T^{-1}).       \tag{3}
$$
上述纯变分结论允许总荷非零。

## 两个相配的试验

在每个点放[一份缩放后的单点极小场与势](radial.md#单荷常数)，记为 $m_{i,T}$、$\phi_{i,T}$，$h_{i,T}=-\nabla\phi_{i,T}$。记
$$
       \Phi_i=\frac{b_i}{4\pi\sigma|x-z_i|},\qquad
       \Phi=\sum_i\Phi_i,\qquad d_i=\sum_{j\ne i}\Phi_j(z_i).
$$
则 $\sum b_i d_i=2P_\rho/\sigma$。给定 $r\in(0,1)$ 足够小，使 $B_i(4r)$ 互离。以下先固定 $r$ 再送 $T\to\infty$。取径向光滑 $\chi_i$ 在 $B_i(r)$ 为一，在 $B_i(2r)$ 外为零，$|\chi_i'|\le K/r$。

**势。** 取
$$
         u_{T,r}=\Phi+\sum_i\chi_i(\phi_{i,T}+d_i-\Phi),
                       \qquad H_{T,r}=-\nabla u_{T,r}.
$$
这个势在每个 $T$ 可用[点源分部积分 (4)](radial.md#极小点和势)。在内球 $H_{T,r}=h_{i,T}$，在各扩大球外 $H_{T,r}=U/\sigma$。
在固定过渡环带 $D_i=B_i(2r)\setminus B_i(r)$ 内，$H_{T,r}$ 是 $\chi_i h_{i,T}$ 加一致有界的一项，并在二阶范数中趋于
$$
                 -\nabla\big[\Phi+\chi_i(\Phi_i+d_i-\Phi)\big]
                         =g_i/\sigma+O_\rho(1).
$$
确实其余点的势之和与 $d_i$ 相差 $O_\rho(r)$。由[势的扰动式 (5)](radial.md#极小点和势)及[环带能量的强收敛](radial.md#点外的极限和能量)，$G_T(H_{T,r})$ 在该环带一致可积，因而其积分趋于上式极限的平方乘 $\sigma/2$ 的积分。其与本点极限能量的差为 $O_\rho(r)$，用 $\int_{D_i}|g_i|=|b_i|r$ 即得。其余点在该球内的能量极限只占 $O_\rho(r^3)$。

在全部扩大球外，$G_T(U/\sigma)$ 用小源二次上界和 $U$ 的平方尾支配，每个 $G_T(h_{i,T})$ 的积分按[单点式 (2)](radial.md#单荷常数)求极限。故
$$
       \int\left[G_T(H_{T,r})-\sum_i G_T(h_{i,T})\right]
                     =\frac{P_\rho}{\sigma}+O_\rho(r)+o_{T;r}(1).
$$
这里 $\int g_i\cdot g_j=b_i b_j/(4\pi |z_i-z_j|)$，由分部积分可得，交叉项漏去每个小球只损失 $O_\rho(r)$。在各点的势值新增 $d_i$，由[单荷对偶取等 (6)](radial.md#极小点和势)及缩放得到
$$
 D_{T,r}:=\langle\rho,u_{T,r}\rangle
       -\int G_T(H_{T,r})-T\sum_i\psi_\beta(b_i)
               =\frac{P_\rho}{\sigma}+O_\rho(r)+o_{T;r}(1).         \tag{4}
$$

**流。** 取 $V_{T,r}$ 在各 $B_i(r)$ 等于 $m_{i,T}$，在所有扩大球外等于 $U$。每个 $D_i$ 中用
$$
         U+\chi_i w_i-s\chi_i'(s)
                   \nabla_{S^2}\Delta_{S^2}^{-1}(w_i\cdot\omega),
            \quad w_i=m_{i,T}-U,\quad s=|x-z_i| .
$$
$w_i$ 在整只球内无散，故逐层总法向通量为零，散度精确相合。对 $A_T$ 的二阶差分、坐标对称界与[球面截断](flow.md#让外壁自由耗尽)一致，常数与 $T$ 无关。所以
$$
            \int_{D_i} A_T(V_{T,r}-g_i)
                      \le K_\rho r^3+o_{T;r}(1).
$$
确实 $m_{i,T}-g_i$ 的 $A_T$ 积分趋零，$g_i-U$ 在该球有界。为估计交叉，用
$$
   \left|\sqrt{A_T(a+b)}-\sqrt{A_T(a)}\right|\le K\sqrt{A_T(b)}
                              \quad(a,b\in\mathbb R^3).             \tag{5}
$$
给出简证。若 $|b|\ge |a|/2$ 则用倍增及坐标对称。否则在 $a$ 至 $a+b$ 间，梯度由凸差商控于 $K A_T(a)/|a|$，所以左端至多 $K\sqrt{A_T(a)}|b|/|a|$。由 $A_T(2x)\le4A_T(x)$ 与坐标对称，这不超过右端的固定倍。

由 (5)、Cauchy 及 $\int_{D_i} A_T(g_i)\le K_\rho/r$，上述环带对本点的误差至多 $K_\rho r+o_{T;r}(1)$。其余区域如同对偶势的计算，用 $A_T(z)\le |z|^2/(2\sigma)$ 及[单点极限 (2)](radial.md#单荷常数)，得到
$$
          E_T(V_{T,r})=\frac{P_\rho}{\sigma}
                                   +O_\rho(r)+o_{T;r}(1).          \tag{6}
$$
每个 $B_i(2r)$ 中一次积分至多 $K_\rho r+o_{T;r}(1)$，内球由[单荷一次界 (8)](radial.md#只用立方反射)，环带可在球面切口公式直接用绝对核。

## 超额与紧性

设
$$
          B_T(v,h)=A_T(v)+G_T(h)-h\cdot v\ge0.
$$
对每个可行有限费用场，由 (4) 及分部积分，
$$
                        E_T(v)=D_{T,r}+\int B_T(v,H_{T,r}).         \tag{7}
$$
下面给出对任意 $h$ 和 $m\in\partial G_T(h)$、$0<a\le T^2$ 的界
$$
                  |v|\le a^{-1}B_T(v,h)+K(|m|+a).                 \tag{8}
$$
在 Fenchel 式用 $h+a v/|v|$，只需控制 $G_T$ 在此线段上的次梯度。缩回 $G$ 后，要证
$$
       \sup_{p\in\partial G(z+y)}|p|
                    \le K(|q|+|y|),\quad q\in\partial G(z),\ |y|\le1 .
$$
在 $z$ 的固定有界集，由[小源二次界](xy.md#方向和二次系数)和 $\sigma$ 强凸性，左端至多 $K(|z|+|y|)$，且 $|q|\ge\sigma|z|$。
对于充分大的 $|z|_\infty$，由[指数增长两面界 (7)](xy.md#方向和二次系数)和单位步长差商，左端至多 $K e^{|z|_\infty}$。置 $l_i=\operatorname{sgn}(z_i)\min(|z_i|,D)$，$D$ 为固定充分大数，则
$$
        q\cdot l\ge G(z)-G(z-l)\ge c e^{|z|_\infty}.
$$
因为最大坐标下降 $D$ 而 $|l|$ 有固定界，得到 (8)。

先固定一份足够小的 $r_0$。若 $E_T(v_T)$ 有共同上界，在 $B_i(r)$，$0<r\le r_0$，按 (7) 的 $r_0$ 取 $h=h_{i,T},\ m=m_{i,T}$，在 (8) 用 $a=1/r$。由[单点一次界](radial.md#只用立方反射)，
$$
            \limsup_{T\to\infty}\int_{B_i(r)} |v_T|
                                      \le K r                       \tag{9}
$$
其中常数只依赖端表、处方及费用上界。在 $\Omega_r=\mathbb R^3\setminus\bigcup_i B_i(r)$，改用半径 $r/3$ 的对偶试验，$h=U/\sigma$ 在此有界且平方可积。由
$$
     B_T(v,h)\ge\tfrac12 A_T(v)-\tfrac12G_T(2h),\qquad
                          A_T(v)\ge c H(|v|)
$$
得到 $\int_{\Omega_r} H(|v_T|)\le K_r$。末项用 $T^2\log(1+s/T^2)\ge\log(1+s)$。这给点外场的局部弱一次紧性和全域的尾控制，结合 (9) 得强缓增分布共同紧性，任一极限为局部可积场，散度保持。

若只知 $E_T(v_T)-v_T(F)$ 有共同上界，先在 $B_i(r_0)$ 用 (8) 取固定大 $a$ 使 $|F|/a\le1/8$，得该处配对至多为 $E_T(v_T)/8$ 加常数。在 $\Omega_{r_0}$ 用 $A_T(v_T)/8+G_T(8F)/8$，由上段半径 $r_0/3$ 的估计，该部分至多为 $E_T(v_T)/4$ 加常数。故仍有未倾斜费用的统一上界。固定有界的 $T$ 段直接按[积分紧性](flow.md#费用和闭集上界)即可。

## 下界与恢复

对点外任意紧支光滑向量场 $f$，取 $r$ 小到使测试支撑在 $\Omega_{2r}$。在 (7) 的非负超额里用 $h+f$ 作共轭测试，则
$$
 \begin{aligned}
         E_T(v_T)&\ge D_{T,r}+v_T(f)\\
             &\qquad-\int_{\operatorname{supp}f}
                       [G_T(U/\sigma+f)-G_T(U/\sigma)] .
 \end{aligned}
$$
沿 $v_T\to v$ 的有界费用列先送 $T$ 再送 $r\downarrow0$，得下极限至少为
$$
                \frac{P_\rho}{\sigma}+
                         (v-U)(f)-\frac{\sigma}{2}\|f\|_2^2 .
$$
对 $f$ 取上确界。因 (9) 已排除点上的分布项，得到 (1) 的下界。

反向先取点外紧支光滑无散的 $w$，使它在 $\Omega_{2r}$ 以外为零。取 $V_{T,r}+w$ 作恢复。由 (6) 和小密度二次式，费用趋于
$$
             \frac{P_\rho}{\sigma}+O_\rho(r)
                   +\frac1{2\sigma}\int(2U\cdot w+|w|^2),
$$
交叉项因 $U$ 是梯度而为零。利用 (6) 后的一次界，可使 $r$ 充分慢地趋零，场收敛到 $U+w$。此类 $w$ 在二阶无散场中稠密，先用[紧支无散逼近](../current/dilution.md#两次二次极限)，再在每个小球用[球面修正](../match/part.md#试场逼近)置零即可。对角选择得到全部恢复列，完成 (1)–(3)。

## 真实净流

设 $\sum_i b_i=0$。固定每个 $T$，用[原格真点式 (1)](flow.md#结论)放整数荷 $n_i/L^2\to b_i$，逐表精确中性，$x_i/(LT)\to z_i$。令
$$
       Y(F)=\frac{1}{T L^3}\sum_e n_e\int_e F(x/(LT))\cdot dx,\qquad
       d\Xi^{\rm X}
           =\exp\!\left(L^3\sum_i\psi_\beta(b_i)\right)
                   [q_L;\ Y\in d v].
$$
其中 $n_e$ 是真实 Fourier 净流，$n_i$ 是外荷。先送 $L$ 再送 $T$，这份有限测度在速度 $L^3/T$ 下满足 (1) 右端的好大偏差及 (2) 的实窗增压。
确实在固定 $T$，场从第一重坐标按 $T^2 V(T\cdot)$ 缩放，原率乘 $T$，故费用恰为 $E_T$。开集使用恢复列，闭集使用共同紧性和下界，实窗在倾斜后的等紧变分极限取极值即可。归一概率的极限率为 $\|v-U\|_2^2/(2\sigma)$，倾斜归一后再把 $U$ 改为 $U+\sigma P_{\rm tr}F$。

# 频带上角响应的加权上界

**研究推导，待复核。** 接[局部试探](field.md)。$\mathbb E$ 含全部标记规则的均匀平移，$k_P$ 已在不可变键上补零，$P$ 不读内标量或孔团相位。$D$ 为格外差分，$\nabla$ 为逐分量普通格差分。有限粗环面 Fourier 变换用酉归一，频率在 $[-\pi,\pi)^3$。固定 $B\in[B_*,5B_*]$，$m=\sqrt{2B}g$，$g=e\sqrt a$。小量按先送体积、细层、再送高度 $h_0$ 的次序理解，$o_{\rm pow}(1)$ 表小于 $g$ 任意固定幂。

## 结论

对固定 $C_0$ 和格频率支在 $|q|\le C_0m$ 的标量表 $\phi$，
$$
  k_P(e_i\phi)\le m(\mathbb E P)\sum_q
         \Pi_1(|q|^2/m^2)|P_{q^\perp}e_i|^2|\widehat\phi(q)|^2
               +[C_{C_0} g^2/m+o_{B_*}(m)]\|\phi\|^2 .             \tag{1}
$$
$q=0$ 主项取零。$\Pi_1$ 为[有质量极化](screening.md#极化与全窗极限)。另取实梯度 $\chi_0=D\zeta$，频率支在 $|q|\le\delta m$，$0<\delta<1$。固定 $0<\eta<c_0$，令 $p$ 为最接近 $\eta m$ 的周期频率。有
$$
 k_P(e^{ipx_j}\chi_0)
   \le m(\mathbb E P)\Pi_1(\eta^2)\sum_{i\ne j}\|\chi_{0,i}\|^2
                  +[C m\delta+C g^2/m+o_{B_*}(m)]\|\chi_0\|^2 .      \tag{2}
$$
主常数与 $\delta,\eta,B_*$ 无关。

为了把 (2) 用在零频，令 $u$ 是对 $\chi_0$ 的[孔团压平](../current/mask.md#两个格子)，$F$ 为任意实站表，$\|\nabla F\|_\infty\le C_1,\ \|\nabla^2F\|_\infty\le C_1m$。有
$$
 \begin{aligned}
     &\mathbb E P\,[K_\theta(Fu,Fu)-K_\theta(u,F^2u)]\\
     &\qquad\le
        p^{-2} k_P(e^{ipF}\chi_0)
             +[C p^2/m^3+o_{\rm pow}(1)]\|\chi_0\|^2 .
 \end{aligned}                                                       \tag{3}
$$
$C,c_0$ 可依赖 $C_1$。这里的 $p$ 在 (3) 也可直接取 $\eta m$。式 (3) 不需对 $\|F\|_\infty$ 作任何规定。

## 对任意带限方向的逆测试

先令 $W$ 为任意格频率支在 $|q|\le C_0m$ 的键表，$\xi=\mathbf1_{\mathcal I} W$。在[固定相位标量积分](../convex/phase.md#固定相位的导数)上用[切向方程](../convex/inverse.md#边界上的梯度方程)，记
$$
  J_\xi=\sum_b\xi_b\partial_b S,\quad
  G_\xi=\partial_Z J_\xi,\qquad v_\xi=T^{-1}G_\xi .
$$
$\partial_b$ 对实际角取，$T$ 为向量 Neumann 正型，$M=\partial_Z^2 S$，$H$ 为零标量处的折叠 Hessian。此处 $H$ 与[试探页的自由 $H$](field.md#结论)不同。以下 $\mathbb E$ 也可包含标量条件积分。由平移不变性，
$$
       \mathbb E\|v_\xi\|^2\le C_{C_0}m^{-1}\|W\|^2 .               \tag{4}
$$
确实左边本身是确定的平移不变非负二次型，只须对每个单位振幅平面波验证。对平面波按[整环面常方向的证明](square.md#常方向的梯度解)，在[三维迹估计 (9)](../convex/trace.md#线性源与三维迹)用
$\|\nabla W\|_\infty\le C_0m$，取体积为整环面站数。零标量的混合矩阵仍有 $\|QH^{-1/2}\|\le C_{C_0}$，其余步骤未用角方向为常量，故得 (4)。实虚部分开即可。

对任意 $\|\nabla F\|_\infty\le d_0$ 的实乘子，置
$$
      G_j(x)=\sum_b\xi_b(F_{b^-}-F_x)^j
                            \partial_{Z_x}\partial_b S\qquad(j=1,2).
$$
有
$$
       \mathbb E(G_1,H^{-1}G_1)\le C d_0^2 m^{-1}\|W\|^2,\qquad
                \|G_2\|\le C\ell^3 d_0^2\|W\| .                    \tag{5}
$$
第二式由[逐点混合导数](../convex/phase.md#固定相位的导数)及指数卷积。第一式因 $F$ 任意，给出不能直接依靠平移的一步。按[三维迹中提取线性部分 (7)](../convex/trace.md#线性源与三维迹)，有
$$
      G_1=Q_1(Z-\mathbb E_\pi Z)+E_1,\qquad
               \|E_1\|\le C_B d_0 g^2\ell^C\|W\| .
$$
这是该处逐行误差对 $|W_b|$ 用指数卷积，$\pi$ 为标量条件律。只读到的标量位置仍距冻结端至少一盒，均值可忽略到所需精度，故第一项的代价至多 $C\|H^{-1/2}Q_1 H^{-1/2}\|_{\rm HS}^2$。将左右两份 $H^{-1}$ 依次换成 $C(D_U^*D_U+m^2)^{-1}$ 的 Dirichlet 逆上界，利用迹中正矩阵的单调性。后者核逐个矩阵元受周期普通质量核 $G_m$ 支配，[逐路比较](../convex/trace.md#线性源与三维迹)给 $\sum_x G_m(x)^2\le C/m$。$Q_1$ 是绝对可和的偏移项之和，每份都为平移乘一枚模至多 $C d_0 |W_{x+i}|$ 的矩阵，指数尾付全部偏移。对一份偏移按平方迹展开，至多
$$
           C d_0^2\sum_{x,y}|W_{x+i}||W_{y+i}| G_m(x-y)^2
                                  \le C d_0^2 m^{-1}\|W\|^2 .
$$
按 Hilbert–Schmidt 三角不等式求和即可。余项 $E_1$ 用 $C/m^2$ 的算子界已足够。

## 去掉局部化

用[所有平移的局部化](../convex/twist.md#用所有平移作局部化)，令 $F$ 为格动量 $q$ 的正弦或余弦。对 $W$ 的实、虚方向分别用[协方差的二次差 (13)](../convex/trace.md#协方差的二次差)。以 $z_1=v_{F\xi}-F v_\xi$ 表方程差，由
$$
      T z_1=G_1-[M,F]v_\xi,\qquad
       |(z,[M,F]v)|\le C(|q|+|q|^2/m)\|z\|_m\|v\|
$$
及 (4)–(5)，得
$$
        \mathbb E\|z_1\|_T^2
            \le C_{C_0} (|q|^2/m+|q|^4/m^3)\|W\|^2 .
$$
这里 $\|z\|_m^2=\|D_U z\|^2+m^2\|z\|^2$，交换子界来自所引局部化中的二阶差分。二次差其余两项用距离二阶矩乘 $|q|^2\mathbb E\|v_\xi\|^2$ 及 $(\mathbb E\|v_\xi\|^2)^{1/2}\|G_2\|$，直接 Hessian 项用 $C\ell^6|q|^2\|W\|^2$，均在所示上界内。这里每项先估绝对值，允许在期望中乘任意 $P$。对正弦、余弦求和，再用 $|\widehat\psi_0(q)|^2/N_\psi$ 平均，得
$$
 \left|k_P(W)-\frac1{N_\psi}\sum_z k_P(\psi_z W)\right|
      \le C_{C_0}\big(l^{-2}/m+l^{-4}/m^3\big)\|W\|^2
      =o_{B_*}(m)\|W\|^2 .                                         \tag{6}
$$
这里 $\psi_z,l$ 与[局部试探](field.md#结论)相同。合并该页 (1) 即得同一自由局部化主项的全局上界。

## 自由乘子

对任意固定 $C_0$、实单位向量 $b$，有
$$
  \sup_{|p|\le C_0m}
       \left|m^{-1}\mathcal P_n(p,b)
                  -\Pi_1(|p|^2/m^2)|P_{p^\perp}b|^2\right|
                             =o_{B_*}(1) .                         \tag{7}
$$
这是[平面波极限 (5)](../convex/wave.md#质量尺度的精确极限)在整个频率球的版本。具体地，在任意沿极限选取的频率列上，抽取 $p/m\to y$。所引证明的移频对 $(k-p/2,k+p/2)$ 适用任意向量 $p$。实 $b$ 给居中分子的模平方以及直接项关于 $p$ 偶。减去零频积分后，半径 $R m$ 外的误差除以 $m$ 至多 $C_{C_0}/R$，$R\ge2C_0+2$。半径以内重标后，分子的一阶项为 $2b\cdot k$，常角导数由局部梯度变换给出。若 $y\ne0$，可在代入积分前由格梯度消去平行部分。严格地，格梯度的方向为 $(e^{ip_i}-1)_i$，与 $ip$ 的差为 $O(|p|^2)$，故归一后仅有 $O(|p|)$ 的复向量误差。为避免在这一步放大误差，也可直接保留 $b$ 的全部分量。合并分母后沿 $y$ 平移，额外有 $-4(b\cdot y)^2\int_0^1(x-\tfrac12)^2/(8\pi M_x)\,dx$，$M_x=\sqrt{1+x(1-x)|y|^2}$。由
$$
     |y|^2\int_0^1 (x-\tfrac12)^2/M_x\,dx
                      =\int_0^1 (M_x-1)\,dx
$$
即对 $(x-\tfrac12)(M_x-1)$ 求导积分，补项恰消去平行方向。$y=0$ 时原差直接为零。该积分方法对实 $b$ 给出 (7)，常数对紧球一致。体积先送无穷时可按固定 $h_0,s$ 的局部系数抽取，指数行尾使所有频率导数在这一步一致收敛，故允许在取极限前选频率。

还用到对所有动量、复单位向量的粗界 $|\mathcal P_n(p,b)|\le C$。直接项由 $G$ 的迹，另一项用 $|\Gamma(p,k)|\le C(|k|+|k+p|)$ 与 $\lambda(k)\asymp m^2+|k|^2$，由两份平移的 $1/\lambda$ 频率均值即得。

[局部试探 (1)](field.md#结论)右边的平移平均，只将自由乘子按 $|\widehat\psi_0(q)|^2/N_\psi$ 卷积。该概率在 $|q|\ge\varepsilon m$ 的质量对每个固定 $\varepsilon>0$ 小于 $g$ 任意幂，按任意阶格差分即可。因此 (7) 及其主项在 $p/m$ 上的一致连续性说明，对实向量同向复倍数，替换前后的乘子差为 $o_{B_*}(m)$。对 $\phi e_i$ 的各动量逐个使用即得 (1)。

对 (2) 的调制梯度，各频率从 $q$ 移至 $q+p e_j$，系数为 $(e^{iq_i}-1)_i\widehat\zeta(q)$。用 $i q\widehat\zeta(q)$ 替代，相对误差 $O(|q|)\le C\delta m$，由全频粗界只损失 $C\delta m\|\chi_0\|^2$。主项矩阵在 $|y|\le2$ 是 Lipschitz 的，因为 $\Pi_1(|y|^2)/|y|^2$ 在零点光滑。故把 $y=(q+p e_j)/m$ 换为 $\eta e_j$ 再付相同量级。应用 (6) 与局部试探即得 (2)。

## 梯度的零频比较

先将 $u$ 换成 $\chi=\mathbf1_{\mathcal I}\chi_0$。具体对任意固定 $k\ge2$，
$$
       \sum_x\|u_x-\chi_{0,x}\|_{L^k}^2
                          \le o_{\rm pow}(1)\|\chi_0\|^2 .         \tag{8}
$$
确实在一份大小 $j$ 的扩大孔团内，$|\lambda(x)-\zeta(x)|$ 由距 $x$ 至多 $C n_0 j$ 内的 $|\chi_0|$ 之和控制。用[指定盒的连通大小尾](../current/mask.md#逐点和全空间误差)与三角不等式分别取概率 $L^k$ 和格 $\ell^2$，代价为
$\sum_{j\ge1}(C_* p_g)^{j/k}C(1+n_0 j)^3$，其中 $n_0=d/a$，$p_g$ 小于任意固定幂。对邻站取差得 (8)。$\chi-\chi_0$ 的同一界直接由单键失败概率。故两份二次差的更换代价按 $|F_x-F_y|\le C_1d(x,y)$、[固定相位的指数尾](../convex/phase.md#固定相位的导数)及卷积的二阶算子界，至多 $o_{\rm pow}(1)\|\chi_0\|^2$。又
$$
                 k_P(\chi_0)\ge-o_{\rm pow}(1)\|\chi_0\|^2 ,
$$
因为 $k_P(u)=\mathbb E P\operatorname{Var}_\theta(\partial_u\Psi)\ge0$，见[团相位恒等式 (13)](../convex/phase.md#共同相位积分后的-ward-等式)。

令 $E_z$ 为按站乘 $e^{izF}$，用[复参数比较](../convex/twist.md#复参数下的向量方程)。该处 $T_z=E_{-z}T E_z$ 的两项界不变，因为 $\|\nabla F\|_\infty\le C_1$、$\|\nabla^2 F\|_\infty\le C_1m$。在 $|z|\le c_0m$，以 $G(z)=E_{-z}\partial_Z J_{\chi e^{izF}}$ 记源，有
$$
  \mathbb E\|G(z)-G(0)\|_{T,*}^2\le C |z|^2 m^{-1}\|\chi_0\|^2,\qquad
  \mathbb E\|G(z)+G(-z)-2G(0)\|^2\le C |z|^4\ell^6\|\chi_0\|^2.
$$
确实一阶用 (5)，较高项用相同的逐行距离尾与二次 Taylor 余项。再用 (4)，由所引复参数的预解恒等式，
$$
  |k_P(\chi_0 e^{izF},\chi_0 e^{-izF})-k_P(\chi_0)|
                 \le C |z|^2m^{-1}\|\chi_0\|^2 ,
$$
其中两个参数写法指 $\mathbb E P K_\theta(\chi e^{izF},\chi e^{-izF})$ 的双线性配对。$P$ 只作为标量乘子，估计均在求平均前取绝对值或平方，故无需 $P$ 保持平移不变。偶全纯函数的二次系数恰为 $\mathbb E P[K_\theta(F\chi,F\chi)-K_\theta(\chi,F^2\chi)]$。用 Cauchy 余项，结合零频下界及 (8)，即得 (3)。

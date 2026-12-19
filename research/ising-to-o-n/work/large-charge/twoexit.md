# 两处插入的时间比较与自由柱的显式排斥

取三维零场最近邻铁磁 XY，$\beta=\beta_\chi$，$B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧壁自由。沿用[主文](proof.md)的整数步核 $K$，层内每边在输入与输出各计半权。写
$$
 m_R=E_1(R),\quad d_j=E_j(R)-E_{j-1}(R),\quad
 \gamma_j=d_{j+1}-d_j,\quad \gamma_0=2m_R,\quad L=\log(2R).
$$
存在只依赖模型的常数 $c>0$，使对每个 $R\ge1$，
$$
 \boxed{\quad E_2(R)-2E_1(R)\ge
     c R^{-131/3} L^{-31/2} .\quad}                                    \tag{1}
$$
因此 $E_p(R)\ge |p|m_R+c(|p|-1)R^{-131/3}L^{-31/2}$ 对 $|p|\ge2$ 成立。这里给[自由柱多项式排斥](repulsion.md)的幂次一个显式选择。更一般地，下文 (4) 直接控制同一自由截面上任意荷的两点插入，只要下一荷的增量小于一个较窄柱的一荷能量。该估计的常数与荷一致。

## 消去两处单荷振幅之比

在任一固定有限连通截面令 $q\ge1$，取第 $j$ 荷扇区的 Fourier 系数为正的归一首向量 $\psi_j$ 和首值 $\lambda_j$。置 $z_x=e^{\mathrm i\omega_x}$，
$$
 A_x=\langle\psi_q,z_x\psi_{q-1}\rangle,\quad
 O_{xy}=\langle\psi_{q+1},z_x z_y\psi_{q-1}\rangle,\quad
 r_h(x,y)=\langle\bar z_y\psi_{q+1},(K/\lambda_q)^h z_x\psi_{q-1}\rangle .
$$
$x$ 在较早时刻，$y$ 在较晚时刻。矩阵元实且非负，$r_0(x,y)=O_{xy}$。若时间边强度为固定 $\beta>0$，对一切 $h\ge0$ 整数，
$$
 \boxed{\quad \sqrt{r_h(x,y)}\le \sqrt{O_{xy}}+
                C_\beta h (O_{xx} O_{yy})^{1/4}.\quad}                 \tag{2}
$$
特别地，右边对 $x,y$ 对称，无需假设 $r_h(x,y)=r_h(y,x)$。

证明用[两落点三角式 (2)](lorentz.md)与[时间层归一化及单点估计 (1)](slow.md)。为明确方向，在后者的约定下左端为 $q+1$、右端为 $q-1$，故在时间 $0$ 取 $y$，时间 $h$ 取 $x$。令 $\gamma=\gamma_q$，归一化列为 $\mathcal A_{j,u}=e^{j\gamma/2}A_u$，跨时元为 $\mathcal O_{(0,y),(h,x)}=e^{h\gamma/2}r_h(x,y)$，同层元为 $O$。这些公式由有限柱同时保留两层的全部所需点后取首投影得到。对
$\sqrt{\mathcal O_{ij}/(\mathcal A_i\mathcal A_j)}$
分别经 $(0,x)$、$(h,y)$ 用三角式，再乘 $\sqrt{A_x A_y}$，得到
$$
 \begin{aligned}
 \sqrt{r_h(x,y)}&\le\sqrt{O_{xy}}+\sqrt{A_y/A_x}\sqrt{r_h(x,x)},\\
 \sqrt{r_h(x,y)}&\le e^{-h\gamma/2}\sqrt{O_{xy}}
                       +\sqrt{A_x/A_y}\sqrt{r_h(y,y)} .
 \end{aligned}
$$
由凸性 $\gamma\ge0$。取两个误差的几何平均作较小者的上界，对 $h\ge1$ 用 $r_h(u,u)\le C_\beta h^2 O_{uu}$ 即得 (2)。$h=0$ 直接成立。

## 两个插入分别越出角区

以下 $R$ 充分大。令 $s=\lfloor R/3\rfloor$，把 $\{|x_1|>2R,\ |x_2|>2R\}$ 分成四个方角区，余集记作 $F$。设
$$
 \delta=m_s-d_{q+1}>0,\qquad U=R+\delta^{-1},\qquad
 D_*=\max_{x\in B_R} O_{xx}.
$$
下面证明
$$
 \max_{x,y\in B_R} O_{xy}
 \le C L^2 U^2 \max_{w,z\in F}O_{wz}
                   +C L^2 U^4 D_* .                                    \tag{3}
$$
由此有
$$
 \boxed{\quad D_*\ge b:=\frac{c}{R^2 L^2 (U^2 R^{12}+U^4)},\qquad
 \gamma_q\ge
 \frac{c' b^2}{\log(1+16/b^2)}
       \min(1,\gamma_{q-1}+\gamma_q+\gamma_{q+1}).\quad}                \tag{4}
$$

取一角区 $D$，其一荷能量 $m_D$ 满足
$$
 m_s\le m_D\le C L/R .
$$
事实上 $D$ 可平移嵌入 $B_s$，其中又可放入 $B_{\lfloor R/5\rfloor}$。用增边和长时间点积的指数率比较，再用[临界柱上界](../infrared/sharpness/cylinder.md)。记 $G_D$ 为 $\mathbb Z\times D$ 的自由点积。若 $x\in D,y\notin D$，则
$$
 O_{xy}\le\frac{\beta_\chi}2
 \sum_{\substack{v\in D,\,w\in B_R\setminus D\\v\sim w}}
 \sum_{t\in\mathbb Z} G_D((0,x),(t,v))
 \begin{cases}
 e^{td_{q+1}} r_t(y,w),&t\ge0,\\
 e^{td_q}r_{-t}(w,y),&t<0 .
 \end{cases}                                                         \tag{5}
$$
确实，在 $[-n,n]\times B_R$ 自由柱取两端层内半权，端点 $u_\pm=(\pm n,o)$。保留背景荷 $(q-1)u_--(q+1)u_++(0,y)$，只从 $(0,x)$ 展开到第一次越出 $[-n+1,n-1]\times D$。这一区域无背景荷，可以原样使用[带荷越出式 (4)](escape.md)。将未归一化积分除以 $\|K^n z_o^{q-1}\|\|K^n z_o^{q+1}\|$。移至 $t\ge0$ 时刻后，三段长度为 $n,t,n-t$，中段荷为 $q$，故首投影留下因子 $(\lambda_q/\lambda_{q+1})^t$。$t<0$ 时三段长度为 $n+t,-t,n$，得到 $(\lambda_{q-1}/\lambda_q)^t$。取极限前这些归一化积分由各扇区范数控制在 $C_{R,q,o}e^{|t|d_{q+1}}$ 以内，内部点积至多 $e^{-m_D |t|}$，时间端越出时内部层号为 $\pm(n-1)$。所以两端贡献消失，侧面级数可取逐项极限，得到 (5)。依赖固定截面的支配常数不进入 (5)。

所有侧面出口 $w$ 均在 $F$，跨界边至多 $C R$ 条。令 $k=\lfloor R/L\rfloor$。对 $j=0,2$ 有
$$
 \sum_{v\sim w,\ v\in D,\ w\notin D,\ w\in B_R}
 \sum_{t\in\mathbb Z}(1+|t|)^j G_D((0,x),(t,v))e^{|t|d_{q+1}}
       \le C L U^{1+j}.                                               \tag{6}
$$
在 $|t|\le2k$ 时指数有界，点积由临界[自由红外界](../infrared/scale.md)至多 $C/(1+|t|)$。此段至多 $C R L(1+R)^j$。更远时在两端各留出 $k$ 步，中间用一荷范数，两端用 Cauchy–Schwarz 及 $2k$ 步同点红外界，得到
$$
 G_D((0,x),(t,v))\le C k^{-1} e^{-m_D(|t|-2k)} .
$$
利用 $m_D k\le C$ 和 $R/k\le C L$ 求和得 (6)。

把 (2) 平方后代入 (5)，由 (6) 得
$$
 O_{xy}\le C L U \max_{w\in F} O_{wy}+ C L U^3 D_* .
$$
若 $y$ 在另一角区，对它也用一次该式。若 $x,y$ 同在一个角区，可交换使 $A_x\le A_y$。中心反射给 $A_{-y}=A_y$，因为格点对称保持各荷的正 Fourier 首向量。于是[三角式](lorentz.md)给
$\sqrt{O_{xy}}\le\sqrt{O_{x,-y}}+\sqrt{O_{y,-y}}$。
右侧的两对分别属于不同角区。综上得到 (3)。

## 角区之外的显式连接

在无限自由柱同层点积记作 $G$。有
$$
 \min_{w,z\in F}G(w,z)\ge cR^{-12}.                                    \tag{7}
$$
说明几何细节。以任一点为中心放半径 $a\ge1$ 的自由立方盒。由[临界首次出盒](../infrared/scale.md)，在每个指定面都有一点与中心的点积至少 $c/a^2$。欲把该点压至面心，沿时间方向有无限余地。另一个切向坐标可预选移位符号，再将原区间扩大至它与关于移位中点的镜像的凸包，这只在所选方向多用至多 $a$ 格。逐方向作[同侧反射比较](slide.md)即可。每次都只需原柱内的有限自由盒，最后增边至柱。

经截面对称，写 $w=(u,v)$，$0\le u\le4R$，$|v|\le2R$。若 $u$ 为奇数，先向零走一步，单边代价为正常数。对余下偶数 $u=2a$，以 $(a,v)$ 为中心放半径 $a\le2R$ 的立方盒。沿第一横坐标的两个面心分别为 $(0,v),(2a,v)$，第二横坐标两边的空间都至少 $2R$，朝较宽一边至少 $4R$。故上述压缩可做，两个面心到中心的下界均为 $cR^{-2}$。再以原点为中心用半径 $|v|$ 的立方盒将 $(0,v)$ 连到原点，同样有 $cR^{-2}$。零长度段省略。由[零荷三角乘积](../infrared/charged.md)得 $G(w,0)\ge cR^{-6}$，对 $z$ 同理，即得 (7)。

由[两落点 (3)](landing.md)有
$$
 \max_{x,y} O_{xy}\ge |B_R|^{-1},\qquad
 G(w,z) O_{wz}\le \sqrt{O_{ww}O_{zz}}\le D_* .
$$
与 (3)、(7) 合并即得 (4) 首式。下调常数使 $b\le1$。在达到 $D_*$ 的点用[分隔取样 (5)](landing.md)，取间隔
$\lceil\log(1+16/b^2)/(\gamma_{q-1}+\gamma_q+\gamma_{q+1})\rceil$
即得 (4) 次式。

## 第一处二阶差分

由[一荷整壁估计 (1)](wallsum.md)及 $3s\le R$，
$$
 m_s-m_R\ge m_s-m_{3s}\ge c_0 R^{-7/2}L^{-5/2}.
$$
若 $\gamma_1$ 已达到该下界的一半则 (1) 成立。否则 $d_2=m_R+\gamma_1$，可在 (4) 取 $q=1$，有 $U\le C R^{7/2} L^{5/2}$，故可用 $b=c R^{-21}L^{-7}$。再由[一荷下界 (1)](scale.md)，$\gamma_0=2m_R\ge c R^{-5/3}L^{-1/2}$。代入 (4) 得 (1)。有限个小半径用[有限截面的严格凸性](../embedding/charge.md)吸收。临界性用于出盒、红外界及相应的一荷尺度估计。

(2) 使角区内的比较只需两个插入之间的时间二次矩，免去在振幅高位集上逐步寻找两条连接路。不过 (1) 的余量乘 $R$ 后仍趋零，且 (4) 需要下一增量与较窄柱之间有正差，尚不足以排除纪录尺度上的近线性谱。

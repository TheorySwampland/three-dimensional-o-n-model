# 随机站相位下的确定单极联络

**研究推导，待复核。** 采用[紧支确定场](../convex/pole.md)及其逐层树规范 $V_k$，$a=a_k$ 为停止格距，$s=a/\epsilon$，令
$$
     D(x)=1+\min_i \frac{\operatorname{dist}_\infty(a x,\epsilon x_i)}a,
                         \qquad L=1+a^{-1}.
$$
键按起点计。有限整数荷和连接路径在固定物理盒中，$\sum_i|d_i|$ 有固定界，允许位置移动、合并。物理盒外可留固定正宽度。格子有限周期，在每层取充分大体积。证明仅涉及确定圆周键，和真空规范场、标量及保留数据无关。

## 结论

存在一份只依赖上述联络的随机站相位 $\Omega$，在固定扩大物理盒外恒等于一，使
$$
    e^{i\eta_{x,j}}=\overline{\Omega_x}V_k(x,j)\Omega_{x+e_j},
                       \qquad -\pi<\eta_{x,j}\le\pi
$$
满足
$$
 \boxed{\quad
   |\mathbb E_\Omega\eta_{x,j}|\le C D(x)^{-2},\qquad
   \mathbb E_\Omega\eta_{x,j}^2
           \le C D(x)^{-2}\log(2D(x)).
 \quad}                                                            \tag{1}
$$
因而
$$
     \sum_b|\mathbb E_\Omega\eta_b|\le C L,\qquad
                    \sum_b\mathbb E_\Omega\eta_b^2\le C L\log(2L).  \tag{2}
$$
出现对数是单位复高斯投影到相位时靠近零点的贡献。

## 局部小实势及一阶差

在离荷足够远的球上取面角实提升 $F_k=\mathcal Q_2^{(s)}F$，由[确定场的树规范 (3)](../convex/pole.md#确定联络的树规范)，
$$
                 |F_k(x)|\le C D(x)^{-2},\qquad
                 |\nabla F_k(x)|\le C D(x)^{-3}.                  \tag{3}
$$
第二式在离荷和截断带以外用最细 Coulomb 核的二阶格差分界 $C(1+d_{\rm fine})^{-3}$，见[格林核分壳](green.md#粗协方差和插值)。在物理截断变化带，用最细弦势的前两阶差分分别为 $O(\epsilon^2),O(\epsilon^3)$ 及势本身 $O(\epsilon)$，由逐段对核求和得。截断后真面的差分仍为 $O(\epsilon^3)$。一次粗差在最细走 $s$ 步，面平均的行和 $s^2$，给 (3)。所用局部盒避开全部荷，故面提升闭。

在边长 $O(R)$ 的坐标立方内，若 $R$ 大且 $D\asymp R$，可在少量边带内缩后选站相位 $e^{i\theta(x)}$ 使
$$
       V_k(x,j)e^{i(\theta(x+e_j)-\theta(x))}=e^{i b_j(x)},\qquad
          |b_j(x)|\le C/R,\quad |\nabla b_j(x)|\le C/R^2 .         \tag{4}
$$
具体从一角点按固定坐标序连接各站。余键的闭路沿每个剩余坐标段扫过一步，至多两条宽一、长 $O(R)$ 的矩形带。取所含面提升的有向和作 $b_j$。坐标平移一步时仅增删常数个端面，其余面平移至多一格，故 (3) 给出两界。可以在更大立方先取该规范，使 (4) 适用于所需全部端点与三根出键。

## 用有限维单位向量表达局部联络

先在上述一只立方内取 $\tau=K/R$，$K$ 固定充分大，使 $|b_i|/\tau\le1/6$。设
$$
  p_{i,\pm}(x)=\tfrac16\mp b_i(x)/(2\tau),\qquad
  u_{i,\pm}(x)=\sqrt{p_{i,\pm}(x)}
                     \exp(i\theta(x)\pm i\tau x_i),\qquad i=1,2,3 .
$$
向量 $u(x)$ 的六个分量总模平方为一，各 $p$ 至少为 $1/12$，其一次格差均为 $O(R^{-1})$。相邻两站 $y=x+e_j$ 有
$$
                  V_k(x,j)\langle u(x),u(y)\rangle
                          =1+O(R^{-2})                              \tag{5}
$$
在复平面成立，内积对后一槽线性。确实
$\sum_{i,\pm}\sqrt{p_{i,\pm}(x)p_{i,\pm}(y)}=1+O(R^{-2})$
是两单位实向量内积。展开 $e^{\pm i\tau}$ 后一次项为
$i\tau(p_{j,+}(x)-p_{j,-}(x))=-i b_j(x)$
加 $O(R^{-2})$，恰抵消 (4) 的实势产生的一次项。

在全支撑取实权 $\chi_\nu(x)$ 满足 $\sum_\nu\chi_\nu(x)^2=1$。每个非外部权支在一只带有 (4) 的立方内，或在距荷有界的小格盒中。令 $\chi_\infty$ 为外部权，仅在 $V_k=1$ 的区域非零，在固定扩大物理盒外等于一。可取
$$
                \sum_\nu|\chi_\nu(x)-\chi_\nu(y)|^2\le C D(x)^{-2}
                            \qquad (|x-y|_1=1) .                    \tag{6}
$$
一种构造是在固定扩大盒上用每个格点 $z$ 作中心，$R_z=\max(1,\delta D(z))$，$\delta>0$ 固定充分小。取未归一权 $R_z^{-3/2}\varphi((x-z)/R_z)$，$\varphi$ 光滑，支于单位立方并在中心半立方为一。相遇的 $R_z$ 都与 $\max(1,\delta D(x))$ 同阶，数目至多常数乘该量的三次方。在内域中心半立方的覆盖也有相应下界。因此每站这些权的平方和在固定正紧段内，逐键差的平方和满足 (6)。在盒外侧先让全部内权乘同一物理截断，在 $V_k=1$ 的外带平滑转至外部权，再按站点欧氏范数归一。截断差分至多 $C/L$，外带 $D\asymp L$。立方预先留足余量，确保每份局部 $u_\nu$ 在权支撑外还多一圈。小 $R_z$ 时直接选任意常单位向量并放宽 (5) 的常数。

以直和的方式取 $s_x=\bigoplus_\nu \chi_\nu(x)u_\nu(x)$。外部用同一一维常向量。$s_x$ 是单位向量，且 $V_k(x,j)\langle s_x,s_y\rangle=1+O(D(x)^{-2})$，由 (5)–(6) 直接求和。维数虽随格距变化，每一步的常数均一致。

## 复高斯投影

取独立标准圆复高斯 $G_i$，$\xi_x=\sum_i s_x(i)G_i$，$\omega_x=\xi_x/|\xi_x|$，零点可任意定义。令 $\Omega_x=\omega_x\bar\omega_\infty$，后者用外部的共同高斯变量。对边 $xy$，写 $\rho=V_k(x,j)\langle s_x,s_y\rangle$。则
$$
       (\xi_x,V_k(x,j)\xi_y)
           \ \overset{\rm law}{=}\ (Z,\rho Z+\sqrt{1-|\rho|^2}\,Z')
$$
其中 $Z,Z'$ 独立标准圆复高斯。$|\rho|<1/2$ 时只须调整有界距离的常数。否则令 $\phi=\arg\rho$、$\sigma^2=1-|\rho|^2$。相位差为 $\phi+\beta$ 取主支，其中 $\beta$ 与
$\arg(1+\sigma Z'/(|\rho|Z))$
同律，关于零对称。对 $0<t\le\pi$，
$$
       \Pr(|\beta|>t)\le C\min(1,\sigma^2/t^2).
$$
事实上需有 $\sigma|Z'|\ge c t |Z|$，对独立指数分布的模平方积分即可。故 $\mathbb E\beta^2\le C\sigma^2\log(2/\sigma)$，$\sigma=0$ 时取零。主支改变只在 $|\beta|\ge\pi/2$ 时可能，给均值损失 $O(\sigma^2)$。由 $|\phi|+\sigma^2\le C D(x)^{-2}$ 得 (1)。在每个二进距离档至多 $C D^3$ 站，最远非零档为 $O(L)$，求和即得 (2)。

# 三条相交零射线的共同复变换

**研究推导，待复核。** 取[全比例割线](slit.md)的三维零场自由 XY、$\beta_\chi$、W 和记号，$\kappa=\Delta-1/2\in(0,1/4)$。固定圆上的三枚互离内点 $n_j=n(\theta_j)$，令 $\rho_j=d-2a\cdot n_j>0$。三个正数可以任意指定。以下保留整张指定的内点表。

## 逐表的绝对积分

当 $0<s\le1/2$ 时，每个实紧片上有
$$
 \boxed{\quad
   \left|\partial^\gamma(s\partial_s)^m F_\pm(-s)\right|
          \le C_{\gamma,m}\,s^{-3\kappa}N_s^{C_{\gamma,m}},
             \qquad N_s=1+|\log s|.
 \quad}                                                             \tag{1}
$$
其中 $F(z)=z^\Delta\widehat S(z\rho_1,z\rho_2,z\rho_3)$，$\partial$ 可取角度或三条比例，标签任意。[三弧的绝对积分](../atlas/absolute.md)及其[全比例版本 (1)](slit.md#读数及结论)在这里用作平均上界。难点是三枚内点同时接触根的光锥时仍保留与 $s$ 无关的复角邻域。

结合[一次谱的大端 (2)](../atlas/mass.md#结论)，每个 $p>0$ 都有逐表的绝对积分
$$
               F'(p)=\frac1\pi
                        \int_0^\infty\frac{\Im F_+(-s)}{(s+p)^2}\,ds .
                                                                    \tag{2}
$$
截到 $[\epsilon,M]$ 的损失在 $p$ 的正紧段上至多
$$
          C\epsilon^{1-3\kappa}N_\epsilon^C
                  +C M^{-1+\kappa/2}N_M^C .
$$
事实上两端的一致界使[原来的三弧等式 (2)](slit.md#读数及结论)两侧都连续。这里只控制截断误差，尚未消去有限段的相位。

## 固定零射线

取时间正号的 Lorentz 内积，下标 $*$ 表示一份实中心值。将三枚内向的零向量作为矩阵的列，
$$
     u_j=(1,-n_j),\qquad U=[u_1,u_2,u_3].
$$
由于三点互离，$U_*$ 可逆。对小复角摄动，令
$$
 c_{ij}=\frac{u_i\cdot u_j}{u_{i*}\cdot u_{j*}},\qquad
 \lambda_i=\left(\frac{c_{ij}c_{ik}}{c_{jk}}\right)^{1/2},
 \qquad L=U_*\operatorname{diag}(\lambda_i)U^{-1},
 \qquad \{i,j,k\}=\{1,2,3\},
$$
根号在中心取一。因 $\lambda_i\lambda_j=c_{ij}$ 且每列为零向量，$L$ 保持复双线性 Lorentz 型。实参数时它是恒等分支的实 Lorentz 变换。这样一个共同变换能使三枚方向都回到固定实射线上。只将实变换作用于物理读数，下面的复参数公式另由管域构造。

取根最左的实时间核 $A(p)=\omega(\phi(0)\prod_j\phi_j(p_j))$。在 $-s$ 附近用
$$
 \begin{aligned}
       p_j(z)&=(0,n_j)-(\sqrt{1-dz+(a\cdot a)z^2},z a)
                     =-u_j+z b+O(z^2),\\
       b&=(d/2,-a),\qquad u_{j*}\cdot b_*=\rho_{j*}/2>0 ,
 \end{aligned}
$$
空间点积按双线性延拓。选定小常数 $\tau>0$，考虑
$$
                 z^\Delta(1-i\tau)^{4\Delta}
                         A\big((1-i\tau)L p(z)\big).                 \tag{3}
$$
相位从上侧取。取 $|z+s|\le c\tau s$，角和 $d,a$ 各在半径 $c\tau$ 的小复盘。第 $j$ 枚虚移为
$$
 (\tau\Re\lambda_j-\Im\lambda_j)u_{j*}
                  +\Im((1-i\tau)z L b)+O(s^2).
$$
首项系数在 $\tau/2,2\tau$ 之间，第二项大小 $O(\tau s)$，与 $u_{j*}$ 的内积至少 $c_1\tau s$。确实在中心第二项等于 $\tau s b_*$，变动至多 $C c\tau s$。先取 $c$ 小，再取 $s$ 小，故整项在未来锥内，时间分量减空间长度至少 $c_2\tau s$。这可由 Lorentz 平方至少 $c_3\tau^2 s$ 并除以 $O(\tau)$ 得到。实内点差仍在固定严格类空片内。故[逐腿小虚位移](../atlas/tube.md#结论)给 (3) 全纯图及固定多项式上界 $C s^{-B}$。

对实参数、$z=-s$，先用实 Lorentz 不变性。随后由[类时边值的伸缩延拓](../atlas/tube.md#伸缩到类时边值)，(3) 正是所需上侧值。此时沿 $\tau$ 自零增长时余项的虚部界为 $O(\tau s^2)$，故全程处于所需的管域中。下侧取共轭。由此在角度、$d,a$ 和 $t$ 共七个变量上，$F_\pm(-s(1+t))$ 有与 $s$ 无关的复邻域和 $C s^{-B}$ 上界。逆解 $d,a$ 的矩阵在所取实片可逆，故也可将它们换成三个 $\rho_j$。

## 从平均值恢复一点

在复邻域内取更小的实乘积盒，逐坐标截 Taylor 级数到次数 $K$。对固定阶的全部导数，截断误差均为 $O_\gamma(s^{-B}e^{-c_4 K})$。在 $d,a$ 坐标下先保留三弧，在余下四个实变量上再积分。由[全比例割线的平方平均 (1)](slit.md#读数及结论)，实盒上的 $L^2$ 范数至多 $C s^{-3\kappa}N_s^{\Delta+3\kappa}$。小端的常数在 $a=0$ 附近也一致，因为只用该处的共同热隙和[类时实轴的局部图](../atlas/absolute.md#跨过类时实轴的半径)。

取 $K=\lceil C_5 N_s\rceil$，使上述误差有界。盒上此次数的多项式从 $L^2$ 到上确界只损失 $C(K+1)^7$，逐坐标用正规化 Legendre 基及 Cauchy 不等式即可。任一固定阶导数再按 Markov 不等式每次付 $C(K+1)^2$。这证明 (1)，紧片上取有限覆盖，离零的剩余部分用实解析性。

因此若三弧平方平均另有更好的幂次，且在比例的实小片上一致，同一论证逐表保留该幂次，只增固定对数幂。只需参数盒上的联合平方平均，亦可先在三个指定方向的实小弧上恢复点值而不取比例导数。

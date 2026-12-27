# 用近守恒应力给每枚磁点同一个计数

**研究推导，待复核。** 用[原格标量 (5)](primitive.md#固定一段实际尺度)的实际访问段、格长 $R=e^{t_*}$、大参数 $M$ 和 $a=a(t_*)$。全部坐标和密度用 $R$ 为单位。记
$$
        T_{ij}^{\,c}=\mathcal T_{ij}+\delta_{ij}A/3 .
$$
$A$ 是真格场，$\operatorname{tr} T^{\,c}=A$。只要求它的支撑余量、壁一阶费用和守恒余项，不对它本身作原格位置微分。

## 尺度和磁单位

沿用[格长速度](../copy/speed.md#实际磁坐标)的两点 $N_{e^t}$。取光滑非负偶概率密度 $j$，支在 $[-1,1]$，置
$$
  \log\mathfrak a(t)=\tfrac12\int j(v)\log N_{e^{t+v}}\,dv,\qquad
                h(t)=-(\log\mathfrak a)'(t),\quad d(t)=3-h(t).
$$
$h$ 有共同上界，且对每个固定阶 $k\ge1$，
$$
 \begin{aligned}
 |h(t_*+s)-h(t_*)|+|\partial_s^k h(t_*+s)|
                 &\le C_k(1+|s|)e^{\nu|s|}a,\\
             \mathfrak a(t_*)/\sqrt{N_R}&=1+O(a).
 \end{aligned}                                                       \tag{1}
$$
取 $|s|\le c M$，$c$ 固定充分小。用[局部磁权 (4)](../mobility/ward.md#每层的磁权)的证明即可，它只用两点、格长速度及固定窗口的平移。卷积后取高阶导数时先减去同一常数。对一列趋于 $P$ 的实际段，允许以上 $s$，有 $h(t_*+s)\to\Delta(P)$ 一致，因相应时刻仍在原段。取长倍率时也可直接按 $[.49,.76]$ 的幂上盖。$\mathfrak a$ 在一份给定的绝对时间内固定，不随球心移动。

固定光滑非负径向概率窗，半径 $\rho$，以格胞常值自旋除以 $\mathfrak a(t_*)$ 后作卷积，记为 $X_\rho(x)$。格点读数用下标 $0$ 表示未抹窗；$X_0(x)$ 取最近格点。采用下列严格次序。

* 先选[原函数的 (5)](primitive.md#固定一段实际尺度)的范围和误差指数。令 $\delta=e^{-b M}$，$\rho=e^{-2b M}$，$b>0$ 比那些指数充分小。可以将 $b$ 再缩小以容纳固定次数的孔径倒数。下文的物理小球 $u$ 取 $\delta\le u\le u_0$，$u_0$ 初取固定小量。
* 使用 $C u$ 到 $e^{bM}$ 的各壁。还会保留比 $\delta$ 大的其它孔和球。几何系数、元数固定的参数导数、支撑半径、磁点之间正余量的倒数若还需增长，可按更小的指数取。在每个推导中，$O(e^{-cM})$ 的 $c>0$ 都先于后述更小的指数固定。
* 最后令 $\nu$ 足够小。特别是指定的指数余量可优于 $a$ 的任一预定固定正幂。所有 $R^{-1}$ 乘固定次数孔径倒数、以及无迹应力的网距正幂，在所用尺度下均可先吸收到 $e^{-K M}$，$K$ 任取固定值。

## 只在磁点的外壳读平移

取光滑径向 $\chi$，单位球内为一，二倍球外为零，非负且至多一。$\chi_{u,x}(z)=\chi((z-x)/u)$。对欧氏共形 Killing 场 $V$，写
$$
 \begin{aligned}
      Q_{u,x}(V)&=\int
             \partial_i\chi_{u,x}(z)\,T^{\,c}_{ij}(z)V_j(z)\,dz_R,\\
       \sigma_V&=\operatorname{div}V/3,\qquad
                 dz_R=R^{-3}\sum_{z\in R^{-1}\mathbb Z^3}\delta_z .
 \end{aligned}
$$
$T^c$ 只在格点读。对 $V=e_j$ 为常值平移，
$$
           m_{C u R}\left(Q_{u,x}(e_j)X_\rho(x)
                                      -\partial_j X_\rho(x)\right)
                                \le C e^{-c_0 M}.                  \tag{2}
$$
这里及以下小壁都以当前点为心。事实上先把 $\chi_{u,x} e_j$ 换成紧支无散速度，在小球及环外分别有相同的常值。使用半径 $c'u$ 的真壁和[平移的一格 Ward (2)](../extended/translation.md#结论)。该式对无迹部分，与 $T^c$ 配无散场相同。改用当前单位的网距由[不同网距的比较](../copy/stress.md#逐尺度的自由壁界)吸收，插入和磁腿各在自己的小盒预测。格差分改为连续位置导数只用卷积窗的三阶导数及一格费用，普通二阶矩由 Wick 给出。在两速度之差上，先在原格作分部求和，差支在避开磁点的环上。由[近守恒 (5)](primitive.md#固定一段实际尺度)所余误差按 $e^{-c M}$ 计。离散梯度与光滑导数替换时只在固定次数的孔径倒数以后乘 $R^{-1}$，对 $A$ 直接用环上小盒的 $m$ 估计，不使用 $A$ 的格差分矩。取整的非格点中心可把整只速度场与卷积窗同时平移，在平移 Ward 的同一紧族中使用。由此得 (2)。

## 只留一个标量系数

记 $D_x(z)=z-x$。取 $\beta_u$ 为
$Q_{u,0}(D_0)X_0(0)$ 在[一荷预测 (1)](../extended/contact.md#一荷的自由壁余项)中的相同磁点系数。此系数只依赖绝对原格长度、所用 $T^c$ 及 $\chi$，与 $X$ 的整体单位无关。对 $Cu\le v$，$v\le1$，有
$$
 \begin{aligned}
 |\beta_u|&\le C,\\
 m_{vR}\big(Q_{u,x}(D_x)X_\rho(x)-\beta_u X_\rho(x)\big)
       &\le C v^{-\beta}(u/v)^\kappa
                          +C\rho u^{-1-\beta}+C e^{-c_0 M}.
 \end{aligned}                                                       \tag{3}
$$
$\beta$ 无下标时为全尺度一荷的上幂，$\beta<3/4$。$\kappa$ 为固定小正数。确实 $T^c$ 以 (5) 中的标量界及无迹应力的 $u^{-3}$ 壁界读取，$a(t_*+\log u)$ 有共同上界。在半径 $C u$ 处，乘未抹窗点腿的费用为 $C a_{\lfloor uR\rfloor}/\mathfrak a(t_*)$，其中带下标 $a_l$ 为原格一荷单位。应用一荷式传到 $v$ 就给 (3) 首项。按[磁点的预测差](../aperture/kernel.md#完整外部预测)，换点误差在 $u$ 壁上为 $C\rho u^{-1-\beta}$，外部正距盒上的通量只乘固定常数。$x$ 的非整数位移对核及系数的误差为一格乘 $u$ 的固定负幂。

旋转速度 $V(z)=J(z-x)$、$J$ 反对称时，(3) 同样成立且 $\beta_u$ 取零。因为位置先放在格点，反对称矩阵在立方群下没有不变分量，磁腿是空间标量。余下二次速度在此壁的总费用至多 $C u^{1-\beta}$ 乘其二次系数。于是写
$$
      E_{u,x}(V)=Q_{u,x}(V)X_\rho(x)
         - V(x)\cdot\nabla X_\rho(x)-\sigma_V(x)\beta_u X_\rho(x).
$$
若 $V$ 系数在本地单位有界，有
$$
              m_{vR}(E_{u,x}(V))
                    \le C\big[v^{-\beta}(u/v)^\kappa+
                                    u^{1-\beta}+e^{-c_0 M}\big].   \tag{4}
$$
这里 $\rho\le u^2$。当 $V$ 还带整体常数时按线性乘回。

## 两份孔的差

对 $1\le\lambda\le2$，置
$$
 Z_{u,\lambda}=\int
       (\chi_{\lambda u,0}-\chi_{u,0})(z) A(z)X_0(0)\,dz_R .
$$
由近守恒及 $\operatorname{tr} T^c=A$，
$$
       Z_{u,\lambda}
           = [Q_{u,0}(D_0)-Q_{\lambda u,0}(D_0)]X_0(0)
                                               +O_m(e^{-c_0 M}).
$$
$O_m$ 用任何半径大于 $Cu$ 的壁。对未抹窗的 (3)，余项可精确以 $Z_{u,\lambda}$ 的一荷系数来算。因为改动项仍是一荷且 $C u$ 壁的一阶预测小，系数误差也为指数小。于是
$$
 \boxed{\begin{aligned}
      |\beta_u-\beta_{\lambda u}|&\le C a u^{-\nu}+C e^{-c_0 M},\\
      m_{vR}(Z_{u,\lambda}-(\beta_u-\beta_{\lambda u})X_0(0))
                  &\le C a u^{-\nu} v^{-\beta}(u/v)^\kappa+
                                                     C e^{-c_0 M}.
 \end{aligned}}                                                      \tag{5}
$$
这一次按 $m_{C u R}(Z_{u,\lambda})\le C a u^{-\nu}a_{\lfloor uR\rfloor}/\mathfrak a(t_*)$ 应用。若改用 $X_\rho$，(5) 次行再付 $C a u^{-\nu}\rho u^{-1-\beta}$。把积分位置的 $A$ 固定在原点、$X$ 放到环上也可用同一式。确切地，先在每个 $z$ 处取一荷系数，磁腿作中心。平移及中心反演把系数对应到 $A(0)X(z)$，而所扣的 $X(z)$ 可按[磁点位置误差](../aperture/kernel.md#完整外部预测)在 $v$ 壁上换成 $X_0(0)$，费用为 $C v^{-\beta}u/v$ 乘系数。所扣系数的绝对和由逐点切盒仍为 $C a u^{-\nu}$。允许以任何一枚实际点作中心，格点平移及卷积的同样误差只含固定次数的 $u$ 负幂和格步。

## 用真实二点确定共同值

给一份局部长度 $l$，写
$$
                   c_u(l)=\beta_u-h(t_*+\log l).
$$
先取 $l$ 为一，用 $0,X=e^v e_1$ 两磁点，$|v|\le1$，以
$G(v)=E[X_\rho(0)X_\rho(X)]$。以 $V(z)=z$，$u=\delta$，由 (4) 得
$$
 \begin{split}
 \partial_v\log G(v)+2\beta_\delta
   ={}&\frac1{G(v)}
       \int (1-\chi_{\delta,0}-\chi_{\delta,X})(y)
               E[A(y)X_\rho(0)X_\rho(X)]\,dy_R
                                  +O(e^{-c_3 M}).                  \tag{6}
 \end{split}
$$
确实把两处平移和伸缩权换成两个小通量，在余下区域分部求和。先在半径 $D=e^{b' M}$ 截断，$b'$ 取小。外圈中磁词中心化后带[偶预测 (4)](../pulse/direction.md#原格的一个偶读数估计)的 $D^{-1-\epsilon_1}$，应力或 $A$ 用另一只正距盒。外壳及其所需真空项都小，因 $T^c$ 中心化。积分采用这个截断，误差包括 $D^{-1-\epsilon_1+\nu}$，$b'$ 取到足够小以保留 (5) 所需的各壁，最后再取 $\nu$。

用 $j(v)$ 积分，$\partial_v\log G$ 项等于 $-2h(t_*)+O(e^{-c_4 M})$，先把导数分给 $j$ 再按定标二点的预测差比较 $N$ 即可。在右边把孔改到 $u\ge\delta$，每次按 (5) 扣去相应 $\beta$ 差。对固定足够小的 $u$，总余项为 $C a u^{\kappa-\nu}+O(e^{-c_4 M})$，允许减小 $\kappa$。因此
$$
 \begin{aligned}
  |c_u(1)|&\le C a\,u^{-2\nu}+C e^{-c_4 M},\\
  c_u(1)&=\tfrac12\int j(v)\frac1{G(v)}
       \int (1-\chi_{u,0}-\chi_{u,X})(y)
                E[A(y)X_\rho(0)X_\rho(X)]\,dy_R\,dv\\
        &\hspace{16mm}+O(a u^{\kappa-\nu})+O(e^{-c_4 M}).
 \end{aligned}                                                       \tag{7}
$$
首行用从固定小孔到 $u$ 的 (5) 求和。一般 $l$ 时同样可把两磁点距离取为 $l e^v$，对每个固定 $l$ 误差常数允许依赖它。对增长的 $l$，只用第一行及 (1)，得到
$$
 |c_u(l)|\le C a\,(u^{-2\nu}+l^{2\nu}+l^{-2\nu})+C e^{-c_4 M}.
                                                                    \tag{8}
$$
对 $\log l$ 的各固定阶导数同样成立。实际两处尺度原点不同但用同一绝对磁单位，给相同的 $c_u(l)$ 到指数误差，只须在两处孔及局部原函数都按绝对尺度共同选取时使用。

在趋于 $P$ 的段内部，先按 (7) 把扣除的孔取为固定 $u$，再送格距。$A/a$ 的极限为 $U$。按[固定几何的混合配对](primitive.md#固定几何上的极限)及远臂上盖，(7) 给出
$$
      \frac{c_u(l)}a
       =\Lambda_U\log(l/u)+c(U,\chi,j)+O_l(u^{\kappa'})+o_{u,l}(1),
                       \qquad \Lambda_U=4\pi\lambda_U .             \tag{9}
$$
先固定 $l$，格距趋零后再让 $u\downarrow0$。确实极限三点是 $\lambda_U |X|^{3-2\Delta}/(|y|^3|X-y|^3)$，两处各有一份 $4\pi\lambda_U\log(|X|/u)$。除以二点及二，再对 $v$ 平均；$j$ 偶，故 $\int vj(v)dv=0$。光滑孔相对于实球孔的差是固定常数乘 $\lambda_U$，每次重新用同一光滑孔。非磁部分同两枚磁点的配对为零。这里 $u$ 在 (9) 的记号指 $u$ 孔下的 $\beta_u$，不要求最内孔已经达到极限读数。

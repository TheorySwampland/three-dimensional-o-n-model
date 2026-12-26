# 一次二次项减除后的完整流二点

**研究推导，待复核。** 三维最近邻余弦 XY，逐格距取 $0<\beta_R\le\beta_\chi$ 的全格自由态，$R$ 可为实数，$R\to\infty$。采用[两动量差](difference.md)的记号，$K$ 使用键中点 Fourier 乘子，$x_R=2-2\cos(1/R)$，$k(t)=\widehat K_{00}(0,t,0)$。本页的唯一有界性假设是
$$
  \boxed{\qquad
       \sup_R R\left[k(1/R)-\frac{x_R}{x(2/R)}k(2/R)\right]<\infty .
       \qquad}                                                      \tag{1}
$$
即 $\sup_R R d(R)<\infty$。允许 $Rk(1/R)$ 发散。下文若用减除后的核，只是二点分布的结论，无须把它当作随机流的协方差。

## 收敛和一次减除

记 $\Pi(p)=I-pp^{\mathsf T}/|p|^2$，$P(p)=|p|^2\Pi(p)$。在 $[0,\infty]$ 上取有限正测度
$$
         \eta_R=(\lambda\mapsto\sqrt{\lambda/x_R})_*
                    \left[R\left(\frac{x_R}{x_R+\lambda}\right)^2
                                                        d\sigma(\lambda)\right].
$$
沿任何 $\eta_R\Rightarrow\eta$ 的列，令 $b_\infty=\eta(\{\infty\})$、$d\rho=(1+M^2)^2d\eta$ 于有限处。则
$$
 \begin{aligned}
  R[\widehat K(p/R)-k(1/R)P(p)] &\longrightarrow F_*(|p|)\Pi(p),\\
 F_*(u)&=b_\infty u^2(1-u^2)+
         \int_{[0,\infty)}
           \left(\frac{u^2}{u^2+M^2}-\frac{u^2}{1+M^2}\right)d\rho(M),\\
 R^4 K_{ij}(\lfloor Rz\rfloor)&\longrightarrow
    \int_{[0,\infty)}
       (\partial_i\partial_j-\delta_{ij}\Delta)
               \frac{e^{-M|z|}}{4\pi |z|}\,d\rho(M),\qquad z\ne0 .
 \end{aligned}                                                      \tag{2}
$$
两种收敛分别在离零紧集上一致，第一种亦在温和分布中成立。质量尾只有 $\int(1+M^2)^{-2}d\rho<\infty$ 的保证，积分中的两项须一起读。$F_*(1)=0$ 是选择减除的约定，四次系数的逃逸项不能随意省去。对逐键线积分窗 $h,f$，减去
$$
              R k(1/R)\int \operatorname{curl} h\cdot
                                      \operatorname{curl} f\,dx
$$
后得到 (2) 第一行的二点配对。若 $Rk(1/R)$ 也有界，可以加回它的极限，即[原始方差版本](../match/pair.md)。这里所有的 $R$ 读数均取当前温度。

## 频率侧紧性

下面先固定 $R$，记 $D=d(R)$。有一致的格点估计
$$
     \|\widehat K(p/R)-k(1/R)P(p)\|\le C D(1+|p|^4),
                         \qquad 0<|p|,\quad |p_i|\le \pi R .        \tag{3}
$$

把 $K$ 按物理位移 $z=x/R$ 作光滑径向截断，内区在 $|z|\le1$ 为一，$|z|\ge2$ 为零。外区按 $|x|\asymp L\ge R$ 二进分壳。由[两动量差 (2)](difference.md#结论)及各阶差分，对 $p$ 的 $k$ 阶导数，每壳 Fourier 贡献至多
$$
                C_{k,m}D(L/R)^k\min(1,(L|p|/R)^{-m}).
$$
在每个离零紧集求和给外区所有导数的控制。为使零阶上界在 $p\to0$ 时仍然成立，还要合并 $L\lesssim R/|p|$ 部分。

任意半径 $S\ge R$，对整个 $K$ 乘光滑径向球截断 $\zeta(x/S)$，其中 $\zeta$ 在单位球为一，二倍球外为零，则
$$
                     \left|\sum_x K_{ij}(x)\zeta(x/S)\right|\le C D .
                                                                    \tag{4}
$$
固定第 $j$ 枚键的中点为原点。把原格第一槽的零散度配对顶点函数 $x_i\zeta(x/S)$。其沿 $i$ 向的边差是边中点的 $\zeta$ 加上只在边界环带的有界误差，其余方向只有同样的误差。环带 $O(S^3)$ 条边，每条用 $C D S^{-3}$，给 (4)。因这里用的是含同键响应的 $K$，没有源项。于是对 $|p|<1$ 把内外半径 $R$ 和 $\asymp R/|p|$ 之间的和先在零频用 (4)，再逐壳以 $O(|p| L/R)$ 控制相位差。其余外壳取 $m=2$。这证明外区零阶 $O(D)$。

内区零阶 Taylor 常数也用 (4)。因中心反演，奇阶为零。由[四阶加权和](sum.md#结论)得
$$
 \widehat K(p/R)=Q_R(p)+O(D(1+|p|^4)),
$$
其中 $Q_R$ 是内区二次齐次多项式。在离零紧集，余项任意固定阶导数也是 $O(D)$。内区四阶以内用带余项的 Taylor 公式，更高阶用紧支上的四阶加权和。按立方对称
$$
 (Q_R)_{ii}=a p_i^2+b\sum_{l\ne i} p_l^2,\qquad
 (Q_R)_{ij}=c p_i p_j\quad(i\ne j).
$$
在 $p=e_1$ 读纵、横分量得 $a=O(D)$、$b=k(1/R)+O(D)$。在 $p=e_0+e_1$ 用守恒得 $a+b+c=O(D)$，因为这两处离散动量 $2\sin(p_i/(2R))$ 与 $p$ 精确平行。于是 $Q_R=k(1/R)P+O(D|p|^2)$，证明 (3) 及离零各阶紧性。

## 四次项的方向

取 (2) 第一行左端一个离零聚点 $A(p)$。按 (3)，$\|A(p)\|\le C(1+|p|^4)$，也有温和分布收敛。实际上超出第一格动量立方体时，未减除乘子由 $\beta_\chi$ 控制，扣除项至多 $C R|p|^2$，故仍可用 $C(1+|p|^4)$ 支配已乘 $R$ 的读数。离散守恒给 $A(p)p=0$，因 $Rk(1/R)$ 只至多是 $O(R)$，乘以重标离散动量的 $O_p(R^{-2})$ 误差仍趋零。

逆 Fourier 变换离零部分正是空间核的极限。空间局部一致紧性由[点态界](difference.md#结论)和 $R d(R)$ 有界立即得到，近零上界 $C|z|^{-7}$，远处上界 $C|z|^{-3}$。按[第八谐波消元](angular.md)，它全旋转协变。因此 $A$ 与其正交平均之差是次数至多四的矩阵多项式。取任意紧支光滑矩阵测试，使它在零点消失至三阶，减其正交平均后可用[角平均 (2)](sum.md#结论)。一次减除的项本身已旋转协变，故差多项式的四次齐次部分为零。余下偶二次及零次部分既有立方对称又横向，只能是 $P$ 的常数倍。因平均为零，差也为零。

## 轴向读数确定全部极限

在轴上令 $w_R(u)=x(u/R)/x_R$。则
$$
 R\left[k(u/R)-w_R(u)k(1/R)\right]
   =\int\frac{w_R(u)(1-w_R(u))(1+M^2)}
                     {w_R(u)+M^2}\,d\eta_R(M) .                     \tag{5}
$$
固定 $u>0$，$w_R(u)=u^2+O_u(R^{-2})$，在紧化轴上核一致收敛。因此按全旋转和横向性确定 $A=F_*\Pi$，所有再取极限相同。将 (2) 的积分先截到有限质量，余下乘子由 $C(1+|p|^4)$ 乘 $\eta$ 的有限处尾部质量支配，故可在分布中恢复。每个有限质量的第二项是二次多项式，$b_\infty$ 项也只支在碰撞处，分离处按 Yukawa 核逐项微分即可。

线积分与边中点测试的 Fourier 换算同[调温的 Parseval 公式](../bound/heating.md#二次型比较给逐温度的紧性)。这里若用普通方差粗界估计两窗的交叉误差，须保留单位。中点权沿所在坐标的平均在连续测试上是长度 $R^{-1}$ 的对称平均，故测试的各阶 Schwartz 半范数改变量为 $O(R^{-2})$。中点格求和的其余 Fourier 原像在第一格动量立方体贡献为任意逆幂，使用原格乘子上界后只多付 $R$。一次减除的主项至多 $O(R)$，所以这些误差都趋零。由 (3) 对其余部分用支配收敛，得到所写配对。

## 逆向判据

反过来，若对某些实数 $a_R$，所有光滑实紧支窗都有
$$
               \mathbb E_0 I_R(h)^2-a_R\|\operatorname{curl} h\|_2^2
                         \quad\text{有界},
$$
则 (1) 必成立，而且 $a_R-Rk(1/R)$ 有界。否则取 $R d(R)\to\infty$，把上述 (3) 及以后的推导全部除以 $R d(R)$。空间估计和[角平均](sum.md#角平均)亦按此除数使用，后者的 $b\lesssim R^3$ 正好改为 $b\lesssim R^3\cdot R d(R)$。归一后的 $\eta_R$ 质量趋一。先用任一有旋窗，得 $(a_R-Rk(1/R))/(R d(R))$ 有界，取其极限 $c$。再由所有窗和极化知归一后的 $F_*(u)$ 必为 $cu^2$。在 $u=1$ 处必有 $c=0$，但 (5) 的极限对 $0<u<1$ 严格正，矛盾。(1) 恢复后再用一次有旋窗即得末项的有界性。

## 只读同一窗的两个倍率

事实上固定任意实光滑紧支 $h$ 且 $\operatorname{curl} h\ne0$，任取 $s>1$，$h_s(x)=s^{-1}h(x/s)$。则 (1) 等价于
$$
            \boxed{\quad
   \limsup_{R\to\infty}\left[s\,\mathbb E_0 I_R(h_s)^2
                                -\mathbb E_0 I_R(h)^2\right]<\infty .
                  \quad}                                            \tag{6}
$$
只检验**上侧**就够了。在 (1) 成立时，沿 (2) 的列，(6) 中的差趋于
$$
 \int |\Pi(p)\widehat h(p)|^2
      \left[
        (1-s^{-2}) b_\infty u^4
        +\int\frac{(1-s^{-2})u^4}
                     {(u^2/s^2+M^2)(u^2+M^2)}\,d\rho(M)
      \right]\frac{dp}{(2\pi)^3},
       \qquad u=|p|.                                                 \tag{7}
$$
这由 $s^2 F_*(u/s)-F_*(u)$ 立即得到，二次减除完全抵消。若 $R d(R)\to\infty$，用上节的归一重做，归一后 (7) 对紧化轴上的每份概率测度都严格为正。确实内核乘 $(1+M^2)^2$ 后于无穷点的极限正好是 $b_\infty$ 的系数，且在每个 $u>0$ 固定时对全紧化轴严格正。有旋性保证横向窗在某个紧环带有正二阶质量。于是未归一的差沿该列趋正无穷，证明逆向。

这也解释了 (1) 的物理测试含义。纵使每个格距另加任意倍数的 $\int|\operatorname{curl}h|^2$，两个倍率的读数仍给出同一个检验。

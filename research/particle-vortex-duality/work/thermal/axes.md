# 格点两根轴给出的定量实时间锥外消去

**研究推导，待复核。** 三维全格最近邻自由 XY，$0<b\le\beta_\chi$，不需要柱界或质量下界。以下专取未归一单自旋 $Z_0=e^{\mathrm i\theta_0}$ 的转移谱，时间轴和第一空间轴可以互换。以 $R$ 放大原格能量和主支动量，记有限能量部分的正测度为 $\nu_R(dE\,dp\,dp_2)$，总量至多一。取任意 $0\le\phi(p_2)\le1$。对任意 $c>1$、$B>0$，可取固定 $D=D(c,B)>0$ 使
$$
 \begin{aligned}
       \sigma^2&=1/(D\log R),\\
       C_R(t,x)&=\int e^{i c x p}
              (e^{-itE}-e^{itE}) e^{-\sigma^2(E^2+p^2)/2}
                           \phi(p_2)\,d\nu_R
 \end{aligned}
$$
满足
$$
           \boxed{\qquad
       |C_R(t,x)|\le C_{c,B}R^{-B}
                  \qquad(|x|\ge |t|+1,\ R\ge2).
                 \qquad}                                          \tag{1}
$$
这是原格上经过高斯涂抹的正负频差。时间参数为转移对数的实时间，空间坐标 $x$ 是通常物理坐标除以 $c$，以允许任意小的固定光速损失。$D$ 可随目标精度改变，常数与 $b,\phi$ 无关。应用见[零质量的单磁运动壳](light.md)。

## 两个方向的解析式

选 $1<c_0<c$。先保留通常物理横坐标 $X=l/R>0$ 为格点。取固定小原格能量截止 $b_*>0$，由[轴向低能谱锥](../../../ising-to-o-n/work/xy-cft/modular/sharp.md)，$E\le b_*R$ 上 $|p|\le c_0 E$。记
$$
 \begin{aligned}
    F_X(u)&=\int e^{-uE+i Xp}\phi(p_2)\,d\nu_R,
                                     &&\operatorname{Re}u>0,\\
    G_X(u)&=\int_{E\le b_*R} e^{-X E+i u p}\phi(p_2)\,d\nu_R,
                                     &&u\in\mathbb C .
 \end{aligned}
$$
两式各自全纯，前者模至多一，后者在 $|\operatorname{Im}u|\le X/c_0$ 上模至多一，且 $G_X(-u)=G_X(u)$。对于 $u=k/R>0$，有
$$
                         |F_X(u)-G_X(u)|\le e^{-b_* R X}.            \tag{2}
$$
确实互换时间轴与第一空间轴后，未截断时都是同一自旋二点。第三坐标的任意格平移只增加相同的 Fourier 指标，故相应有限测度相同，可乘 $\phi$，见[保留第三动量](../../../ising-to-o-n/work/xy-cft/modular/vector.md#保留第三个动量)。两个真实间隙均为正，零转移谱已经消去。

固定 $a>0$，取 $d>0$ 充分小。则
$$
              |F_X(d+i v)-G_X(d+i v)|
                      \le C e^{-c' R}
                 \quad(X\ge a,\ |v|\le X/c).                       \tag{3}
$$
给出对无上界的 $X$ 一致的证明。令 $f(z)=F_X(Xz)-G_X(Xz)$，在 $\operatorname{Re}z>0,\ |\operatorname{Im}z|<1/c_0$ 有界于二。以 $1$ 为心选固定小半径 $r$ 使闭盘仍在此域。在实区间 $[1-r/16,1+r/16]$ 上选取 $m=\lfloor\kappa R X\rfloor$ 个间距至少 $c_r/m$ 的网格点 $k/(RX)$。$\kappa$ 取足够小。对 $|z-1|\le r/16$，Lagrange 插值的系数绝对值和至多 $C_r^m$，用分母中两份阶乘即可。误差按圆周 Cauchy 余项至多 $C(2/15)^m$，因分子各距离至多 $r/8$，圆周到节点至少 $15r/16$。结合 (2)，缩小 $\kappa$ 后即得 $|f(z)|\le C e^{-c_r' R X}$。

固定 $\ell>0$ 使 $1/c+2\ell<1/c_0$。在该开域的固定紧段 $\operatorname{Re}z=2\ell,\ |\operatorname{Im}z|\le 1/c+\ell$ 上，同一指数上界仅需改变常数。用沿紧路径的有限个圆盘及三圆定理即可。给定 $v_0\in[-1/c,1/c]$，在矩形 $0<\operatorname{Re}z<2\ell,\ |\operatorname{Im}z-v_0|<\ell$ 内取调和函数
$$
    \frac{\sinh(\pi\operatorname{Re}z/(2\ell))}
         {\sinh\pi}
      \cos\!\left(\frac{\pi(\operatorname{Im}z-v_0)}{2\ell}\right).
$$
它在右边界至多一，在其余三边为零，给右边界调和测度下界。在 $z=d/X+i v_0$，取 $d<\ell a$ 后此下界至少为 $c_\ell d/X$。对 $\log(|f|/2)$ 作比较，得到 (3)。可先把左边界稍往右移再送回，故无需假定零实部处解析。

## 正负时间排序

记 $g_\sigma(v)=e^{-v^2/(2\sigma^2)}/(\sqrt{2\pi}\sigma)$，先只给时间作涂抹。精确有
$$
 \begin{aligned}
    &\int e^{iXp}(e^{-itE}-e^{itE}) e^{-\sigma^2 E^2/2}
                                           \phi(p_2)\,d\nu_R\\
       &\quad=\int_{\mathbb R}\!
            \big[g_\sigma(v-t-i d) F_X(d+i v)
                -g_\sigma(v-t+i d) F_X(d-i v)\big]\,dv .
 \end{aligned}                                                       \tag{4}
$$
逐频率作高斯积分，虚移因子恰与 $e^{-dE}$ 抵消。设 $X\ge c|t|+a$，令 $h=a/(2c)$，并在 (3) 选 $d<h/2$。在 $|v-t|\le h$ 上 $|v|\le X/c$，故可将两份 $F_X$ 换为 $G_X$，损失至多 $C e^{d^2/(2\sigma^2)-c' R}$。原积分的区间外尾至多 $C e^{-(h^2-d^2)/(2\sigma^2)}$，取大 $R$ 时高斯尾估计有效。

由 $G_X$ 偶，替换后的两项是同一全纯函数
$$
                          w\mapsto g_\sigma(w-t)G_X(i w)
$$
分别在 $w=v-i d,\ v+i d$ 两段上的积分。其差由两边的竖直短段支付，至多 $C\sigma^{-1} e^{-(h^2-d^2)/(2\sigma^2)}$。先固定足够大的 $D$，便得 (4) 左边至多 $C R^{-B}$。原格反射使负 $X$ 同样成立。全程只在 $\operatorname{Re}u=d>0$ 使用正转移解析式。

## 空间点从网格到实轴

取 $a=c/2$。对所求的 $|x|\ge |t|+1$，将 (4) 左端在 $X=l/R$ 处乘 $R^{-1}g_\sigma(c x-l/R)$，对 $l$ 求和。$|l/R-cx|<c/2$ 的部分由上段估计，余下用模至多二及实高斯尾。增大固定的 $D$ 使后一项也至多 $C R^{-B}$。Poisson 求和给
$$
    R^{-1}\sum_{l\in\mathbb Z} g_\sigma(c x-l/R)e^{ilp/R}
         =\sum_{k\in\mathbb Z}
              e^{ic x(p+2\pi R k)} e^{-\sigma^2(p+2\pi R k)^2/2}.
$$
$|p|\le\pi R$，故 $k\ne0$ 的总误差为 $O(e^{-c''\sigma^2 R^2})$，其余正是定义中的空间乘子。得 (1)。

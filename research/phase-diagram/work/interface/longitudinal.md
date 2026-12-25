# 反射两端的差分去掉正场的磁化平方

**研究推导，待复核。** 取[正场刚度](stiffness.md)的记号和前提，尤其 $G(x)\le C(1+|x|)^{-p}$，$p=1+\delta$，$0<\delta<1/2$。以下考察将正场角流的衰减提高到零场同幂的条件。关键是先用折叠的 $Y$ 坐标把两条相邻的磁腿分到镜面两边，随后在传递算子的两端相减。

## 条件结论

下文的折叠剩余项尚缺证明，(1)–(2) 以 (5) 为条件。

对 $0<\beta\le\beta_c$、$0<h\le1$ 一致有
$$
  \boxed{\begin{aligned}
  |K_{ij}(x)|&\le C(1+|x|)^{-3-\delta},\\
  \rho(h)&\le C(hM)^{\delta/(2+\delta)},\qquad
            M+\rho(h)\le C h^{\delta/2}.
  \end{aligned}}                                                    \tag{1}
$$
因而[前页 (2)](stiffness.md#结论)的全部结论可取
$$
                        \sigma=\frac{3\delta}{4-\delta}.             \tag{2}
$$
这里只需固定 $\beta=\beta_c$ 作磁化的界。下面实际上给出常数只用 $\beta$ 上界和 $G$ 上界的角流估计。

## 单步的角插入

先在有限自由横截面、时间无限的柱上工作。时间一步转移 $A$ 以最大本征值归一，$\Omega$ 为其正的单位真空。两边各带半层权，包含正场。记 $W=Z\Omega$，其中 $Z$ 是同层中心点的坐标乘子 $X$ 或 $Y$。与全格比较时先固定全部位置和差分参数，再送横截面趋于无穷。此极限给 $\nu_h$，因为有限自由盒的余弦矩按 Ginibre 单调，时长和宽度先后取极限与同时穷竭相同。反射使相应正弦矩为零。

取面上有限支撑实表 $f=(f_z)$，在 $0,1$ 层之间的转移核上插入
$$
           J_f=\sum_z f_z j_0(0,z).
$$
得到的算子记为 $B_f$。它为实反对称算子，且
$$
                        \|B_f\|\le C\|f\|_2.                       \tag{3}
$$
事实上把核中角差 $d_z$ 改为 $d_z+w f_z$ 得到整算子函数 $A(w)$。有 $A'(0)=-B_f$，核的绝对值逐点不超过
$$
           A(0)\exp\left(\beta\sum_z(\cosh(|w f_z|)-1)\right).
$$
在 $|w|=1/\|f\|_2$ 上右式的指数因子有统一界，正核逐点支配和 Cauchy 估计得 (3)。$f=0$ 时直接成立。

记 $x=(X-\langle X\rangle)\Omega$，$y=Y\Omega$。以下对柱中范数的界，均指先取横截面极限上确界。由[正场响应](../../../ising-to-o-n/work/lee/response.md#正场与分离源)及 $G$ 的幂界，
$$
  \begin{aligned}
    \|A^l x\|+\|A^l y\|&\le C l^{-p/2},\\
    \|A^l(1-A)x\|+\|A^l(1-A)y\|&\le C l^{-1-p/2}
                                 \qquad(l\ge1).
  \end{aligned}                                                      \tag{4}
$$
首行的平方用距离 $2l$ 的中心化二点。次行留下一半步数用首行，另一半用 $\sup_{0\le a\le1}(1-a)a^{\lfloor l/2\rfloor}\le C/l$。

## 反射一条磁腿

全格上取 $u=(t,0)$，$v=(t+1,0)$，$t\ge4$，镜面是 $0,1$ 两层之间。记 $L(t)=K_{00}(te_0)$。由[前页的时间转移](stiffness.md#只在非零横频截去常数)，$L(t)\ge0$，且 $|K_{00}(t,z)|\le L(t)$。设
$$
        H_t(f)=\sum_z f_z K_{00}(t,z)=-\nu_h(J_f j_{uv}).
$$
需要
$$
 |H_t(f)|\le C\big[
       \|f\|_\infty t^{-p}+\|f\|_2 t^{-1-p}
          + M\|f\|_1t^{-1-p/2}\sqrt{L(2\lfloor t/2\rfloor+1)}
                      \big].                                       \tag{5}
$$

沿用[折叠变量](stiffness.md#正场上的折叠)，$X_u=U_u^X-V_u^Y,\ X_{\bar u}=U_u^X+V_u^Y,\ Y_v=U_v^Y+V_v^X$。镜面对换下 $J_f$ 为奇。因而
$$
       \nu_h(J_f X_uY_v)
          =\nu_h(J_f X_{\bar u}Y_v)-2\nu_h(J_f V_u^Y U_v^Y).
$$
记 $B_d(v,u)=\nu_h(j_d V_u^Y U_v^Y)\ge0$，$B_f(v,u)=\sum_d f_d B_d(v,u)$，右端最后一项为 $-2B_f(v,u)$。除去此项后 (5) 的相应估计无条件成立。确实对 $\nu_h(J_f X_{\bar u}Y_v)-\nu_h(J_f X_{\bar v}Y_u)$ 的中心化部分，在有限柱中是
$$
  \langle A^{t-1}x,B_f A^t y\rangle
                    -\langle A^t x,B_f A^{t-1}y\rangle.
$$
按一个差分拆成两项，由 (3)–(4) 得 $C\|f\|_2 t^{-1-p}$。均值部分为
$-M\langle \Omega,B_f A^{t-1}(1-A)y\rangle$，柱中用本柱磁化。令 $l=\lfloor t/2\rfloor$，把 $l$ 个转移移到左端，有
$$
 \lim\|A^l B_f^*\Omega\|^2
        =\sum_{z,w}f_z f_w K_{00}(2l+1,z-w)
        \le\|f\|_1^2 L(2l+1).
$$
等号由反对称性和 $K=-\nu_h(jj)$ 得到。再对 $y$ 用 (4) 即得 (5) 末项。

## 折叠剩余项的总和

这里不能将 $\sum_d B_d(v,u)$ 直接估为 $T_h(\bar u-v)/2$。正场分部积分的变分给
$(U_u^Y U_v^Y-V_u^Y V_v^Y)/2$，其中 $V^Y$ 是 $X$ 的半差。写
$$
         C(i,j)=\operatorname{Cov}_h(X_i,X_j),\qquad
         Q(i;j,k)=-\operatorname{Cov}_h(X_i,Y_jY_k).
$$
设 $R$ 是右半，$L$ 是左半。这一节 $L$ 不作时间协方差。则有
$$
   2\sum_d B_d(v,u)
     = C(\bar u,v)+h\sum_{w\in R} Q(\bar u;v,w)
                         +h\sum_{w\in L}Q(u;v,w).                    \tag{6}
$$
在有限盒中对右半旋转求导。读数 $X_{\bar u}Y_v$ 给
$\sum_d\langle j_d X_{\bar u}Y_v\rangle=\langle X_{\bar u}X_v\rangle-h\sum_R\langle X_{\bar u}Y_v Y_w\rangle$。读数改为 $X_uY_v$ 时在右边另减 $T_h(u-v)$。相减后用
$h\sum_w Q(u;v,w)=T_h(u-v)-C(u,v)$ 即得。正场固定时可和性由 $Q(i;j,k)\le M_i T_h(j,k)$、$T_h$ 的统一正场指数尾和 $|\langle j_d X_iY_v\rangle|\le\beta\sum_{w\in d}T_h(w,v)$ 保证。第一二项之和至多 $T_h(\bar u-v)$，第三项由[两个配对终点](../../../ising-to-o-n/work/lee/partner.md)的不同终点事件给出，裸界为 $M^2$。需要仅对 $B_f(v,u)-B_f(u,v)$ 估到 (5) 的量级，不必控制和。

## 条件推导

若有 (5)，考虑 $L(t)=\int c_t(p)dp/(2\pi)^2$。由谱锥，$|p|_\infty>H/t$ 上的积分至多 $C e^{-cH}L(l)$。其余部分取 $m=\lfloor t/(4H)\rfloor$，使用 $f_z=\prod_{j=1}^2(1-|z_j|/m)_+$。当 $t\ge8H$ 时它的 Fourier 变换非负，在 $|p|_\infty\le H/t$ 上至少为 $c_H t^2$。故
$$
 L(t)\le C e^{-cH} L(l)+C_H t^{-2}H_t(f)
       \le (C e^{-cH}+\epsilon)L(l)+C_{H,\epsilon}t^{-2-p}.
$$
末步用 $L(2l+1)\le L(l)$、$M\le1$ 和平方放缩。取 $H$ 大、$\epsilon$ 小即得 $L(t)\le C t^{-2-p}$。

为从一条直线回到谱，沿用[横频递推](stiffness.md#横频递推)，只是将 $(a,a)$ 换成在 $[a,2a]^2$ 上的平均。零时间频率的平均至少为 $f(a)=\widehat K_{00}(0,a,a)$。$\omega=H a$ 时的平均由 $C hM/\omega^2+C(a/\omega)^2 f(\omega)$ 控制。用 Cauchy 后取时间四阶差分，如[单线估计 (5)](../../../ising-to-o-n/work/infrared/current.md#记录频率的高频压制)。具体地，记零时间频率的平均为 $F$，变化量由
$$
  C\left[F a^{-2}\sum_{t\ge1}L(t)(1-\cos(\omega t))^2\right]^{1/2}
                \le C\left[F a^{-2}\omega^{2+\delta}\right]^{1/2}
$$
控制。吸收 $F/2$ 并迭代，得 $\rho(h)\le f(a)\le C(a^\delta+hM/a^2)$。取 $a=(hM)^{1/(2+\delta)}$。结合[前页行和](stiffness.md#反馈到磁化与固定端)的 $M^{4-\delta}\le Ch^\delta\rho^{2-\delta}$ 或 $M\le Ch$，得 $M+\rho\le Ch^{\delta/2}$，以及 (2)。

(1) 的全部空间分量可由单线界和差分吸收得到。令 $S(r)=\sup_{|x|_\infty\ge r,i,j}|K_{ij}(x)|$。由[反射正则化](../../../ising-to-o-n/work/infrared/plane.md#严格低于磁化阈值时的绝对可和性)，最大分离坐标的中垂面反射给
$S(r)\le\sup_{|x|_\infty\ge r/2,i}|K_{ii}(x)|$，在此范围内的单位差分至多 $C S(c r)/r$，$c>0$ 固定。该步仍只用正场保留的反射正性。沿第 $i$ 轴将位移向远离该坐标零面的方向移动 $\lceil\epsilon r\rceil$，新值由 $L(\lceil\epsilon r\rceil)$ 控制。故对足够大的 $r$ 有
$$
        S(r)\le C_\epsilon r^{-2-p}+C\epsilon S(cr).
$$
先取 $\epsilon$ 充分小，再迭代，即得 (1)。

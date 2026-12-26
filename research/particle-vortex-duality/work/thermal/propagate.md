# 交换子频谱引理的定量传播

**研究推导，待复核。** 这是[因果交换子的频谱引理](commutator.md#一个因果分布的频谱引理)的一条定量坐标轴版本。物理时间为 $t$，空间只保留 $x$，频率符号 $e^{i\omega t-i kx}$。给 $0\le\mu\le A$ 和 $0<\delta\le1$，令
$$
            b=\mu+\delta/50,\qquad d=2\mu+\delta .
$$
设有普通有界函数 $D$，允许其依赖 $\delta$，满足
$$
 \begin{aligned}
      D(t,x)&=0\quad (|x|>|t|+a\delta^2),\qquad
                          \|D\|_\infty\le C_0\delta^{-30},\\
      \widehat D&=\widehat D_0
              \quad\text{于 } b-|k|<\omega<d,\qquad
                          \|D_0\|_\infty\le C_0\delta^{-30}\lambda .
 \end{aligned}                                                       \tag{1}
$$
第二行是分布相等，$D_0$ 无锥支撑要求。宽度 $a\delta^2$ 可通过缩小所用的带荷片实现。取非负实偶 Schwartz 函数 $\eta$，$\eta(0)=1$，$\widehat\eta$ 支于 $[-1,1]$，$|\eta(t)|\le C e^{-c |t|^{3/4}}$。可用[紧支卷积核的乘积式](commutator.md#乘子和辅助波方程)平方再定标。对整数 $j\ge1$ 令
$$
             \eta_j(t)=\eta(t/2)
                 \left(\frac{\sin(t/(4j))}{t/(4j)}\right)^{2j}.
$$
其 Fourier 支撑仍在 $[-1,1]$，非负性是指实轴上 $\eta_j\ge0$，且 $\int\eta_j\ge c>0$ 可只积零附近一固定小段。令 $\epsilon=c_*\delta,\ \rho=c_*\delta^{30}$，$c_*>0$ 固定且充分小。给定 $B>0$，$j=\lceil B_0\log(e/\delta)\rceil$，$B_0$ 充分大。则
$$
    \boxed{\quad
      \left|\int D(t,x)\eta_j(\epsilon t)\eta(\rho x)\,dt\,dx\right|
       \le C e^{C\delta^{-2}\log^2(e/\delta)}\lambda
                       +C\delta^{B} .
        \quad}                                                      \tag{2}
$$
常数由 $A,a,C_0,B,B_0,c_*$ 及所定乘子决定。只在实类时线读取有限阶导数，随后控制高角频的余项。额外的正弦幂只用于这份余项，避免在对数上另损失小幂。

## 扩维与两根轴线

写
$$
   W(\omega,k,z)=\int D(t,x)\eta_j(\epsilon t)\eta(\rho x)
        e^{i\omega t-ikx}\cos\!\big(z\sqrt{t^2-x^2}\big)\,dt\,dx.
$$
余弦按整幂级数定义。实 $z$ 时，锥内增长至多为 $e^{C_a\delta|z|\sqrt{1+|t|}}$，各固定阶导数可再付多项式。因 $3/4>1/2$，$W$ 是光滑波，满足 $W_{\omega\omega}=W_{kk}+W_{zz}$，沿 $z=0$ 为偶延伸。以下对 $W$ 和三枚一阶偏导各用同一论证，记为 $f$。

置
$$
    b'=\mu+\delta/8,\qquad s=\mu+\delta/4,\qquad
    d'=2\mu+3\delta/4,\qquad K=C_A/\delta .
$$
考虑在 $z=0$ 平面上从 $(b'-K,\pm K,0)$ 至 $(d',0,0)$ 的两条类时线段。两段及其宽度 $2c_*\delta$ 的轴面邻域均在 (1) 的频域内，取 $c_*$ 充分小。因为线上总有 $\omega+|k|\ge b'$ 且 $\omega\le d'$。故在两段上，卷积后 $W(\omega,k,0)$ 的所有 $\omega,k$ 导数只用 $D_0$。偶数阶 $z$ 导数由波方程换成 $\omega,k$ 导数，奇数阶为零，得
$$
            |\partial^l f|\le
          \lambda\, (C/\delta)^{C(l+1)} ((l+1)!)^{4/3}
                              \qquad(l\ge0) .                      \tag{3}
$$
左边允许任意总阶 $l$ 的偏导。确实 $\int |t|^l|\eta_j(\epsilon t)|dt\le (C/\epsilon)^{l+1}(l!)^{4/3}$，空间同理。此处只在轴上使用无锥支撑的 $D_0$。

与[两条长线段](commutator.md#两条长线段)相同，取 $C_A$ 大到 $K^2+s^2<(K+s-b')^2$，又 $d'-s>s$。因此在 $\omega=s$ 上，$k^2+z^2\le s^2$ 的每个点落在至少一条线段的开双锥内。对这一根线作平移及 $\omega,k$ 方向的实 Lorentz 变换，化成 $(T,0,0)$，$0\le T\le L$，其中
$$
             L=\sqrt{(d'-b')^2+2K(d'-b')}\le C_A\delta^{-1/2}.
$$
两种坐标相互变换的线性范数至多 $C\Gamma$，$\Gamma=(K+d'-b')/L\le C_A/\delta$。目标点在新坐标写成 $(T,r\cos\theta,r\sin\theta)$，$[T-r,T+r]\subset[0,L]$。特别
$$
                 r\le C_A\delta^{-1/2},\qquad
                 r\Gamma\le C_A/\delta .
$$
附加坐标 $z$ 未作变换。记新坐标下的 $f$ 为 $u$。

## 低阶圆谐由轴上的导数直接给出

记 $u_l(T,r)$ 为角度的第 $l$ 个 Fourier 系数，$m=|l|$。写
$$
           a_l(T)=\lim_{r\downarrow0} r^{-m}u_l(T,r).
$$
按新空间坐标 $X,Z$，在 $l\ge0$ 时这是
$(\partial_X-\mathrm i\partial_Z)^m u(T,0,0)/(2^m m!)$，负号时换共轭方向。则
$$
    r^{-m} u_l(T,r)=
      \frac{\displaystyle\int_{-1}^1
                      a_l(T+r v)(1-v^2)^{m-1/2}\,dv}
           {\displaystyle\int_{-1}^1(1-v^2)^{m-1/2}\,dv}.          \tag{4}
$$
为证 (4)，左边 $w$ 光滑延到 $r=0$，在零处值为 $a_l$ 且 $w_r=0$，由角积分的 Taylor 展开可见。满足
$$
             w_{rr}-w_{TT}=-(2m+1)w_r/r.
$$
右边用分部积分满足同一方程，因 $(1-v^2)^{m+1/2}$ 两端为零。对差在 $[T_0-r_0+r,T_0+r_0-r]$ 上积分 $|w_r|^2+|w_T|^2$，随 $r$ 增大不增。两端移动的负项覆盖边界通量，体内只有非正阻尼项。初值为零，故差为常数且为零。可对严格包含目标区间的初始段使用此法再取极限。没有要求整波在横向实解析。

因此对任意整数 $N\ge1$，由 (3) 及线性坐标变换，
$$
                  \sum_{|l|\le N}|u_l(T,r)|
                    \le \lambda\,e^{C(N+1)\log(e(N+1)/\delta)}.     \tag{5}
$$
估计时把 $r^m$、$\Gamma^m$ 及阶乘都付在右边。只读轴线段上的有限阶导数。

## 高角频的统一尾

对上述时间乘子中的整数 $j$，
$$
       \sup_\theta |\partial_\theta^j
                     u(T,r\cos\theta,r\sin\theta)|
           \le C\delta^{-C_1}\,(C\delta^{-2}j)^j .                 \tag{6}
$$
说明实积分中如何求导。固定 $(t,x)$ 先将余弦写成两枚指数，圆周依赖只通过 $r\cos\theta,r\sin\theta$。原实角时模至多 $e^{C\sqrt{\delta(1+|t|)}}$，因为
$$
      (x^2-t^2)_+\le C\delta^2(1+|t|),\qquad |z|\le C_A\delta^{-1/2}.
$$
这是缩小交换子锥宽的用途。把角度放宽至复距 $\zeta\le1$，只再付 $e^{C\zeta\delta^{-1}(1+|t|)}$，由 $r\Gamma\le C/\delta$。读取 $f$ 的一阶原坐标导数时，至多再乘 $C(1+|t|)$。**先对每个被积的指数**用 Cauchy，取 $\zeta=j/(j+C\delta^{-1}(1+|t|))$，得角导数代价至多
$$
             [C(j+\delta^{-1}(1+|t|))]^j
                              e^{C\sqrt{\delta(1+|t|)}} .
$$
无需把已积分的 $u$ 当成复角函数。时间乘子中的 $|\eta(\epsilon t/2)|$ 可支付上述指数和固定阶多项式的积分，付出的至多为 $\delta$ 的固定负幂。剩余正弦幂按
$$
       |v|^j\left|\frac{\sin(v/(4j))}{v/(4j)}\right|^{2j}
                                                        \le(4j)^j
$$
支付第 $j$ 次幂，$|x|\le|t|+a\delta^2$ 也控制空间积分长度。这给出 (6)，其中 $C_1$ 独立于 $j$。

取 $N=\lceil D_1\delta^{-2} j\rceil$，$D_1$ 充分大。对 $|l|>N$ 分部积分 $j$ 次并求和，
$$
        \sum_{|l|>N}|u_l(T,r)|
             \le C N\delta^{-C_1}
                              (C\delta^{-2}j/N)^j
             \le C'\delta^{B} .                                   \tag{7}
$$
例如使括号小于 $1/4$，且 $B_0\log 4>B+C_1+4$。把 (5) 与 (7) 合并，在 $\omega=s$ 的整个圆盘得到 (2) 右端的估计，适用于 $W$ 及它的所有一阶偏导。

## 回到零频率

用二维空间齐次波的公式，记 $\mathbf x=(k,z)$，有
$$
   W(0,0,0)=\frac1{2\pi}\int_{|\mathbf v|<1}
     \frac{W(s,s\mathbf v)+s\,\mathbf v\cdot\nabla_{\mathbf x} W(s,s\mathbf v)
                              -s\,\partial_\omega W(s,s\mathbf v)}
          {\sqrt{1-|\mathbf v|^2}}\ d^2\mathbf v.
$$
此式也可把额外一维取常数延拓，在三维空间取球平均后直接得到。具体球平均乘半径是一维波方程，沿两条特征线积分即得球平均公式，投影到前两维给所示权。因 $s$ 有统一上界，得到 (2)。

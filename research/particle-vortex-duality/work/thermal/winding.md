# 大环面绕数与正质量区间的平方根连续模

**条件推导，待复核。** 采用[有限体积二次上界](screen.md)的温区。$m_R(t)=R m_{\rm ax}(\beta_c-t/T_R)$，在紧区间 $J$ 上 $0<a\le m_R(t)\le A$。可取任意包含在[极限质量正区间](rate.md#同一升温列的真实质量)内的紧区间。在 $J$ 内有
$$
               \boxed{\quad
               0\le m_R(t+u)-m_R(t)
                            \le C_J\sqrt{u}\,\log^{3/2}(e/u)
                \qquad(0<u\le1,\ t,t+u\in J) .
               \quad}                                              \tag{1}
$$
相同结论对同一列的极限质量成立。比[三分之一次模](modulus.md)多用的正隙条件只要求在所测温度的一致小邻域内成立。

## 绕数等于一的概率

在 $L=nR$ 的周期立方体，取 $n$ 为大二幂，$W_L$ 为穿过任一整层的整数净流。令 $b=b_R(t)$，$m=m_{\rm ax}(b)$。有
$$
              \left|\log\Pr_{L,b}(W_L=1)+Lm\right|
                                             \le C_J\log n .        \tag{2}
$$
先证横向周期一荷能量 $E_{\rm per}(L)$ 满足
$$
                  |L E_{\rm per}(L)-Lm|\le C_J\log n .             \tag{3}
$$
能量上界可在周期截面嵌入一只自由截面，边长与 $L$ 可比，删边减小轴向磁二点。固定截面的轴向指数率就是一荷能量，由[有限截面识别](../../../ising-to-o-n/work/lee/potential.md#零压区与一个温度判据)及 Fourier 基内严格正性。故[自由横宽比较](strip.md)给出上界。下面在同一无限时间周期截面上取下界。

取整数 $d=\lfloor L/2048\rfloor$，把相距 $d$ 的两张完整时间面分别接为自由角。点积 $\tau$ 至少为 $e^{-d E_{\rm per}(L)}$，这是[中间层接线](../../../ising-to-o-n/work/large-charge/bracket.md#下界与中心常数)。每个面分成 $O(n^2)$ 张半径 $R$ 内的小片。由[接线分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)，只需证明任意两张对面小片 $B,C$ 之间
$$
                            \tau(B,C)\le C_J e^{-d m}.             \tag{4}
$$
在两片各自接线后切开横向周期。对每个横坐标，两片投影中心在圆上至多两个点，故可把相应切口放在到两中心均至少 $L/5$ 的位置。切后两根角相对密度的对数上界仍为[侧壁误差](strip.md#远处侧壁的误差)所用的接线曲率平方。内端此时分成两片，令 $r=\lfloor L/64\rfloor$。每片扩大到各自 $Q_r$，外端扩大到 $Q_{4r}$ 之外，得到曲率至多 $12\mathcal T_b(r)$。具体可以在删边后、**未**锁两片时计算两片的并到切口的曲率，因全钉内端时两组星边均成常数，故可先撤去星边再作分片。由[较远柱估计 (2)](strip.md#较远标准柱)，两根点积误差至多 $C e^{-2r m}$。

在切后图可增边至全格，两个小片用[归一钉扎密度 (3)](strip.md#两个小接线块穿过自由柱)的同一证明，两个荷一函数有界，沿时间方向留出 $d-10R$ 间隙。全格一荷转移范数至多 $e^{-m}$，故点积至多 $C e^{-(d-10R)m}$。因 $R m\le A$，得 (4)。于是 $e^{-d E_{\rm per}(L)}\le C_J n^4 e^{-dm}$，给出 (3) 的另一侧。

写 $P$ 为周期截面对最大本征值归一的转移，$\operatorname{Tr}_1$ 表荷一迹。则
$$
     \Pr(W_L=1)=\frac{\operatorname{Tr}_1 P^L}{\operatorname{Tr}P^L},
     \quad
     e^{-L E_{\rm per}}\le\operatorname{Tr}_1P^L
           \le e^{-(L-l)E_{\rm per}}\operatorname{Tr}P^l .
$$
取 $l$ 为 $B R\log n$ 附近的偶数，$B$ 足够大。由[双盖与绕数 (2)–(3)](../../../ising-to-o-n/work/continuity/winding.md#双盖恒等式)和一层锁定，
$$
         \log\operatorname{Tr}P^l
               \le C\operatorname{Var}W_{l;L,L}
               \le C(L/l)^2 e^{-c l m}
               \le C_J .
$$
最后一步用 $R m\ge a$。整长迹更小，(3) 又给 $lE_{\rm per}\le C_J\log n$。故得 (2)。

## 对扭角取一次 Fourier 系数

令 $D_1(z)$ 为[归一环面量](screen.md) $\mathcal D_n(z,\alpha)$ 关于 $\alpha$ 的一次 Fourier 系数，$D_0(z)=\mathcal D_n(z,0)$。在实 $x$ 上 $D_1(x)=D_0(x)\Pr_{L,b_R(t+x)}(W_L=1)$。由 (2) 及二次复上界，在 $r=1/n$ 的盘内
$$
   \begin{aligned}
       n^{-1}\log D_1(0)&\ge-m_R(t)-C_J\log n/n,\\
       n^{-1}\log D_1(x)&\le-m_R(t+x)+C_J\log n/n+C_J n^2 x^2,
                                                       && |x|\le r,\\
       n^{-1}\log|D_1(z)|&\le C_J,                    && |z|\le r .
   \end{aligned}                                                       \tag{5}
$$
可令 $J$ 略扩大，或依靠[全段连续模](modulus.md)确保所用 $t+x$ 的质量仍在 $[a/2,2A]$。下文为吸收负段，先选内部紧区间 $J_0\subset\operatorname{int}J$。也可在 $J$ 的左端把 $m_R$ 常值延拓，但需另处理真实左边的读数。以下用带余量的区间。

## 两割段的二次费用

用[两段调和测度 (4)](modulus.md#两条割段的调和测度)，$a'=\Lambda u<r/10$，$\Lambda$ 为足够大常数。此时
$$
             \int |z|^2\,d\omega\le C_\Lambda u r ,
                      \qquad \omega(S)\le C_\Lambda u/r .
$$
第一式对 $|z|\ge h$ 的 $C_\Lambda u/h$ 尾积分即可。对 (5) 用次调和性，和[上次吸收](modulus.md#吸收左边的温差)相同，分开正割段、负割段及外圆，得
$$
 \begin{aligned}
       m_R(t+u)-m_R(t)
           \le {}& C_{J,\Lambda}(\log n/n+n u)\\
            &+\frac C{\sqrt\Lambda}
                 \int_{\{y:\,v(y)\le r\}}
                            [m_R(t)-m_R(t-v(y))]\,dy,\\
       v(y)={}&\frac{a'+u y^2}{1-y^2},\qquad -1<y<1 .
 \end{aligned}                                                       \tag{6}
$$
这里负段的误差不能像三分之一次模那样仅用 $\Lambda^{-1/2}$ 吸收恰好平方根的幂。下面保留两侧的精确系数。

## 负割段的处理

固定 $t_*$ 略小于 $J_0$ 左端，且右侧至 $J$ 上端 $T$ 仍有一致的 (5)。记 $\Delta=m_R(t+u)-m_R(t)$。在推导 (6) 时保留正段系数 $\omega(P)$，在负段将 $m_R(t)-m_R(t-v)$ 写成 $m_R(t+u)-m_R(t-v)-\Delta$。取 $n$ 为与 $\sqrt{\log(e/u)/u}$ 可比的二幂，$\Lambda$ 固定。于是
$$
  (1-\omega(S))\Delta
   \le C_J \sqrt{u\log(e/u)}
      +\int_{\{v(y)\le r\}}
              [m_R(t+u)-m_R(t-v(y))]
                        \frac{\sqrt{\Lambda}\,dy}{\pi(\Lambda+y^2)} . \tag{7}
$$
负段是上界，使用了增量非负及[未去外圆时的 Poisson 密度](modulus.md#两条割段的调和测度)。关键恰好有
$$
       \int_{-1}^1\sqrt{\frac{u+v(y)}u}\,
                    \frac{\sqrt\Lambda\,dy}{\pi(\Lambda+y^2)}
            =\frac{\sqrt{\Lambda(\Lambda+1)}}{\pi}
              \int_{-\pi/2}^{\pi/2}
                         \frac{d\theta}{\Lambda+\sin^2\theta}=1 .
$$
最后一步换元 $\tan\theta$。需要连同 $u$ 一起计算负侧的间距。

置 $L_u=\log(e/u)$，在小 $u$ 取 $g(u)=\sqrt u\,L_u^{3/2}$，对更大的 $u$ 延拓为正常数。令
$$
            A_R(h)=\sup_{\substack{t_*\le x<y\le T\\ y-x\ge h}}
                       \frac{(x-t_*)[m_R(y)-m_R(x)]}{g(y-x)} .
$$
这是有限数，$h>0$。在 (7) 取 $u\ge h$。若 $d=t-t_*\le r L_u^2$，因 $r\lesssim\sqrt{u/L_u}$，$d/g(u)$ 一致有界，直接用质量上界。否则 $(t-t_*)/(t-v-t_*)\le1+O(L_u^{-2})$，而 $v(y)\ge\Lambda u$。对充分小 $u$ 有
$$
        \frac{g(u+v(y))}{g(u)}
           \le\sqrt{\frac{u+v(y)}u}
               \left(1-\frac{\log(1+\Lambda)}{L_u}\right)^{3/2}
                           \qquad(v(y)\le r).
$$
再用 $\omega(S)=O(u/r)=o(1/L_u)$ 及精确积分，(7) 给
$$
             \frac{d\Delta}{g(u)}
                    \le \frac{C_J'}{L_u}
                          +\left(1-\frac{c}{L_u}\right)A_R(h).
$$
在 $u\ge h$ 上取最大值，或先选趋近上确界的点并用 $L_u\le L_h$。较大 $u$ 只需质量有界。于是 $A_R(h)\le C_J''$ 与 $h$ 无关。令 $h\downarrow0$，在 $J_0$ 上 $d$ 一致离零，即得 (1)。原 $J$ 若是所需结论的紧区间，可先将其按[一致连续模](modulus.md)向两侧稍扩，故同一证明覆盖它的两个端点。

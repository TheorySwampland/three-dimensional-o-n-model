# 曲率对局部作用的导数与一枚二荷角响应

**有限图定理，研究推导待复核。** 铁磁 XY 的纵场 $h=u+v\ge0$，$u,v$ 分别非负，令
$$
   s_x=(X_x,Y_x)=(\cos\theta_x,\sin\theta_x),\quad
   z_x=e^{\mathrm i\theta_x},\quad Z_x=\cos2\theta_x,\quad
   Y_v=\sum v_iY_i,\quad X_v=\sum v_iX_i .
$$
用 $E_t$ 表基于原图、所施场为 $X_u+X_v\cos t+Y_v\sin t$ 的期望，记 $E_h=E_0$，$T=T(u,v)=E_h[Y_uY_v]$。[相位曲率](../../lee/phase/rayleigh.md#标签相位与重定向)是该角配分函数对数在零点的负二阶导。写
$$
             L_v(F)=-\left.\frac{d^2}{dt^2}\right|_{t=0} E_t F
                 =\operatorname{Cov}_h(F,X_v)
                      -\operatorname{Cov}_h(F,Y_v^2).
$$
$L_v(F)$ 是在内部作用增加 $\lambda F$ 时相位曲率关于 $\lambda$ 的导数。

取[局部半周商](positive.md)的 $x\in A,b,\eta$ 及任一实、模至多一的局部半周偶 $F$。则
$$
 \boxed{\begin{aligned}
 |L_v(F)|
    &\le C_{b,\eta} L_v(Z_x)
                    \le 2C_{b,\eta}\,E_h[\sin(2\theta_x)Y_v],\\
 0&\le E_h[\sin(2\theta_x)Y_v]\le 2 E_h[Y_xY_v].
 \end{aligned}}                                                      \tag{1}
$$
特别 $e=xy$ 是强度有正下界的内部键时，对 $F=s_x\cdot s_y$ 有 $0\le\partial_{J_e}T=L_v(F)$。$T$ 对称，故该导数可在 $u,v$ 两种右端中取小。单点 $Z_x$ 的两项右界不需要局部参数的限制。

## 双副本移位

第一项由[正背景的两层局部移位 (1)](positive.md#两层局部移位)逐点求和，
$$
       |\operatorname{Cov}_h(F,X_v)|
                         \le C_{b,\eta}\operatorname{Cov}_h(Z_x,X_v).
$$
同法也有
$$
       |\operatorname{Cov}_h(F,Y_v^2)|
                     \le C_{b,\eta}[-\operatorname{Cov}_h(Z_x,Y_v^2)].
                                                                    \tag{2}
$$
具体取 $\theta=\alpha+\delta,\theta'=\alpha-\delta$，
$U=(F(\theta')-F(\theta))/2$。仍可先将 $F$ 投到反射偶部。记
$$
        B=\sum v_i\sin\alpha_i\cos\delta_i,\qquad
        C=\sum v_i\cos\alpha_i\sin\delta_i .
$$
则 $Y_v(\theta)=B+C,\ Y_v(\theta')=B-C$，故协方差为 $-4E[U B C]$。固定正余弦的绝对值后，$B C$ 的每项为非负权乘符号单项式。将 $U$ 的模二次数表移至 $x$，这些单项式保持原位。即使指标在 $A$，额外需要比较的振幅因子也仅有四个。移位后以 $U_{Z_x}=4\cos\alpha_x\sin\alpha_x\cos\delta_x\sin\delta_x$ 取代 $U$，得到 (2)。对于 $Z_x$，协方差的所需符号由同一非负展开直接给出。

## 抽出指定的两条复腿

[实色抽路](../arm/vacuum.md#记号与抽路)下有正测度 $\nu_x(dk,dp)$，$k\in\{0,1,2\}$，$0\le p_i\le1$，使
$$
      E_t z_x^2
         =\int e^{\mathrm i k t}
                   \frac{f_p(t)}{f(t)}\,d\nu_x(k,p),               \tag{3}
$$
其中 $f(t)$ 为角配分函数除以对齐值，$f_p$ 对应振幅削弱的图，即内部键乘 $p_i p_j$、场乘 $p_i$。测度总质量为 $E_h Z_x$。

为证，插入两枚 $(1,\mathrm i)$ 复端向量，各点按球面配对展开。两枚端互配给零，因双线性内积为零。各自配到场时，通向 $u$ 的每枚端给一，通向 $v$ 的每枚端给 $e^{\mathrm i t}$。按实际配偶抽出这两条开放路，令 $k$ 为后一种的条数，保留正权。可依次抽取，或在每点将两路占用的配对数相加后一次取[余振幅积分](../../lee/screen.md#任意源的不等式)。例如占用 $j\ge1$ 对、剩 $l$ 对时，
$$
      \frac1{2^{j+l}(j+l)!}
        =\frac1{2^j j!}\frac1{2^l l!}
                    \int_0^1 q^l j(1-q)^{j-1}\,dq .
$$
取 $p_i=\sqrt q$，未占的点取一。剩余表给 $f_p(t)$ 乘该图的对齐配分函数，除原图对齐值后吸收进测度，即 (3)。固定有限图及有限场时，$p$ 在紧集内，零角附近的积分可逐项微分。

由 (3) 的一次虚部及二次实部，
$$
  E_h[\sin(2\theta_x)Y_v]=\int k\,d\nu_x,\qquad
            L_v(Z_x)=\int (k^2+T_p-T)\,d\nu_x .
$$
这里 $f_p''(0)=-T_p$ 且 $f_p'(0)=0$。按[两端相位 Rayleigh 比较](../../lee/phase/rayleigh.md)，$T_p\le T$，再用 $k^2\le2k$ 即得 (1) 第一行。第二行的上界也可给定所有振幅 $|X_i|$ 后直接看，$Y$ 符号为零场铁磁 Ising，$X$ 符号独立于之，故 $E_h[2X_xY_xY_v]\le 2 E_h[Y_xY_v]$。

若 $j\in\operatorname{supp}u$ 且远离 $v$，还有
$$
        0\le \partial_{u_j}T\le E_h[Y_jY_v]
                         \le E_{v} X_j .                           \tag{4}
$$
右端下标仅保留 $v$ 纵场。这由 $T=u^\mathsf T K_h v$、$K_h$ 随非负场逐点不增及 $K_v v=m_v$ 得到，左端用 Rayleigh。

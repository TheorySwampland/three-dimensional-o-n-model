# 周期高斯桥的中点权与两个平方核

**有限维化归，待复核。** 这里只研究[整流格打包](theta.md#缺的格不等式)中的号。将格的内积吸收到欧氏坐标，经 Poisson 求和，在某个周期格 $\Lambda$ 的环面上，取
$$
       f(x)=\sum_{d\in\Lambda}e^{-|x+d|^2},\qquad
       f_u(x)=\sum_{d\in\Lambda}e^{-|x+d|^2+\mathrm i u\cdot(x+d)},
                   \qquad R_u(x)=|f_u(x)/f(x)|^2 .
$$
确实 Fourier 变换给 $f_u$ 在对偶频率 $n$ 处的系数正比于 $e^{-|n-u|^2/4}$，约定对偶频率在周期格上取 $2\pi\mathbb Z$。取 $u$ 的相反数不影响平方。平移 $v$ 给中点律
$$
       d\mu_v(x)=\frac{f(x)f(x+v)\,dx}{\int f(x)f(x+v)\,dx}.
$$
[所需的强化 (7)](theta.md#缺的格不等式)正是
$$
                   E_{\mu_v}R_u\le E_{\mu_0}R_u .                    \tag{1}
$$
普通周期高斯的乘积比较可参照 [Regev 与 Stephens-Davidowitz](https://arxiv.org/abs/1502.04796)，下述半格配方直接给出。本页未由该比较推出 (1)。

## 一个有限奇偶表

先取 $x\sim\mu_0$。给定 $x$ 后，从 $x+\Lambda$ 独立取 $X,Y$，点权各正比于 $e^{-|X|^2}$。置
$$
                       A=X-Y,\qquad Z=(X+Y)/2.
$$
则 $A,Z$ 独立，依次为 $\Lambda$ 上权 $e^{-|A|^2/2}$ 的离散高斯和全空间上密度正比于 $e^{-2|Z|^2}$ 的连续高斯。确实同余的 $X,Y$ 取联合权时分母由 $f^2$ 消去，固定 $A$ 以后 $Z$ 遍历全空间，配平方即得。原来的 $x$ 恰为 $Z+A/2\bmod\Lambda$。特别
$$
                  R_u(x)=E[\cos(u\cdot A)\mid x].
$$

对任意欧氏向量 $b$，记 $X_b=b\cdot X$，$Z_b,A_b$ 同理，$\widehat Z_b=E[Z_b\mid x]$。切平面号[原式 (6)](theta.md#缺的格不等式)在方向 $b$ 等价于
$$
       \boxed{\qquad
           \operatorname{Cov}\big((Z_b-\widehat Z_b)^2,\cos(u\cdot A)\big)
                          \le0 .
          \qquad}                                                  \tag{2}
$$
在这个协方差中，$A$ 对平方误差的作用只经由其在 $\Lambda/2\Lambda$ 中的位置。因而可先按这个有限的奇偶表把两项各自取条件均值，表内两项条件独立。

证明等价性。令 $D$ 表沿 $b$ 的导数，$m=f_u/f$。对 $f_u=fm$ 的能量分部积分，得到
$$
         \int -\frac{D^2f}{f}|f_u|^2
                  =\int |D f_u|^2-\int f^2 |D m|^2 .
$$
将 $f_u$ 的自相关写成
$$
  \frac{\int f_u(x+t b)\overline{f_u(x)}\,dx}{\int f^2\,dx}
     =\frac{\sum_{a\in\Lambda}
                e^{-|a+t b|^2/2+\mathrm i u\cdot(a+t b)}}
             {\sum_{a\in\Lambda}e^{-|a|^2/2}} .
$$
为去掉纯相位，可在两式中把 $D f_u,D m$ 都换成 $D-\mathrm i u\cdot b$ 作用的结果，分部积分恒等式不变。于是自相关右侧也去掉因子 $e^{\mathrm i t u\cdot b}$。二阶微分及
$$
    (D-\mathrm i u\cdot b)m
               =-2\operatorname{Cov}(X_b,e^{\mathrm i u\cdot X}\mid x)
$$
表明切平面号恰为
$$
       4 E\left|\operatorname{Cov}(X_b,e^{\mathrm i u\cdot X}\mid x)\right|^2
              \le -\operatorname{Cov}(A_b^2,\cos(u\cdot A)).
                                                                    \tag{3}
$$
最后用 $E[X_b\mid x]=\widehat Z_b$ 及
$$
        4(Z_b-\widehat Z_b)^2-A_b^2
                   =4(X_b-\widehat Z_b)(Y_b-\widehat Z_b).
$$
右侧均值为零，乘上 $\cos(u\cdot A)$ 后的均值就是 (3) 左端，故得 (2)。

## 在两个半和变量上拆开

取 $G=(\tfrac12\Lambda)/\Lambda$。对 $g\in G$ 记
$$
    q_{g,u}(a)=\sum_{\ell\in g+\Lambda}
                  e^{-2|a+\ell|^2+\mathrm i u\cdot(a+\ell)},
               \qquad q_g=q_{g,0} .
$$
对 $a,b$ 取独立 Haar 角，$x=a+b,y=a-b$ 仍为独立 Haar 角。两份格点分别取半和半差，它们同属一个半格类，故
$$
  \begin{aligned}
     K(a,b)&=f(a+b)f(a-b)=\sum_g q_g(a)q_g(b),\\
     f_u(a+b)f(a-b)&=\sum_g q_{g,u}(a)q_{g,u}(b).
  \end{aligned}
$$
记
$$
     h_{gg'}(a)=\operatorname{Im}
                  [q_{g,u}(a)\overline{q_{g',u}(a)}],
     \qquad d_{g,v}(a)=q_g(a+v/2)-q_g(a-v/2).
$$
则
$$
  |f_u(x) f(y)|^2-|f_u(y) f(x)|^2
            =-2\sum_{g,g'} h_{gg'}(a)h_{gg'}(b).
$$
因 $q_{g,u}(-b)=\overline{q_{g,u}(b)}$，只须将两个模方展开相减。上式对 $a,b$ 分别为奇函数。另置 $L_v(x)=f(x+v)/f(x)$。$L_v(x)-L_v(y)$ 的关于 $a,b$ 各自的奇部为
$$
             \frac{\sum_{g}d_{g,v}(a)d_{g,v}(b)}{2K(a,b)}.
$$
确实通分后的分子是 $K(a+v/2,b+v/2)-K(a+v/2,b-v/2)$，分母关于两变量各自为偶。

将 (1) 改写为 $\operatorname{Cov}_{\mu_0}(R_u,L_v)\le0$，用两份样本的差乘积及上面两式，所缺的号成为
$$
  \boxed{\quad
    \iint
     \frac{\big(\sum_{g,g'}h_{gg'}(a)h_{gg'}(b)\big)
           \big(\sum_c d_{c,v}(a)d_{c,v}(b)\big)}
          {K(a,b)}\,da\,db\ge0 .
       \quad}                                                      \tag{4}
$$
若只检验切平面，则将 $d_{c,v}$ 换为沿所问方向的一阶导数。分子是正半定核，分母也为正半定核且严格为正。不能据此直接逐项除，因为当两处向量 $(q_g(a))_g,(q_g(b))_g$ 不共线时，倒数核在这两点的行列式已严格为负。式 (4) 仍需利用两组向量与同一个周期高斯之间的特殊关系。

## 正交直积的中点权

当 $\Lambda$ 是若干一维格的正交直积时，(1) 成立。方向 $u,v$ 可任意取，不必位于同一因子。实际上中点分布和 $R_u$ 都是逐因子乘积，以下只需在周期长为 $l$ 的圆上证明。

对 $0\le x\le l/2$，记
$$
       B(x)=\sum_{n\in\mathbb Z}e^{-2(x+nl)^2},\qquad
       C_g(u)=\sum_{d\in g+l\mathbb Z}
                           e^{-2d^2}\cos(2ud),\qquad g=0,l/2 .
$$
对 $f_u\bar f_u$ 取半和、半差即得
$$
     R_u(x)=
       \frac{C_0(u) B(x)+C_{l/2}(u) B(x+l/2)}
            {C_0(0) B(x)+C_{l/2}(0) B(x+l/2)} .
$$
上节的同类配方中，半差的字符频率在这里为 $2u$。有
$$
       C_{l/2}(u)/C_{l/2}(0)\le C_0(u)/C_0(0).
$$
确实在 $d=nl/2$ 中分偶奇两类，令 $H(z)=\sum_n e^{-n^2l^2/2}e^{\mathrm i n z}$。则两项 $C_0(u),C_{l/2}(u)$ 分别为 $H(ul),H(ul+\pi)$ 的半和与半差。圆周热核 $H$ 在 $0$ 最大，在 $\pi$ 最小，代入即得该比较。由同一单调性，$B(x)$ 递减而 $B(x+l/2)$ 递增，故 $R_u(x)$ 递减。所用热核单调性见[秩一子格](theta.md#秩一子格)中的最大值原理论证。

另一方面，
$$
                  \frac{f(x+v)+f(x-v)}{2 f(x)}
$$
在同一区间递增。这里可将 $v$ 取在 $[0,l/2]$。令 $k_t(x,y)$ 为该区间的 Neumann 热核，即圆周热核在 $x-y,x+y$ 两处之和。上式正是某个 $t>0$ 处的 $k_t(x,v)/k_t(x,0)$。对 $0\le a<b\le l/2$，在 $x<y$ 上有
$$
        k_t(x,a)k_t(y,b)-k_t(x,b)k_t(y,a)\ge0 .
$$
先把 $a,b$ 换成两份光滑非负初值，第一份支撑全在第二份左边，分别作 Neumann 热演化。上述行列式在三角形 $0<x<y<l/2$ 内满足二维热方程，初值非负，沿对角边为零，在另两边法向导数为零。将负部的平方积分对时间微分即知始终非负。再把初值逼近两点处的单位质量即可，端点也取区间内部逼近。这证明所需的递增性。

由于 $R_u,f$ 都是偶函数，$\mu_0$ 下计算 $\operatorname{Cov}(R_u,L_v)$ 可以把 $L_v$ 换成上述对称比值。两函数随 $|x|$ 的变化方向相反，用双样本差乘积即知协方差非正。这只解决圆周及其正交直积情形。

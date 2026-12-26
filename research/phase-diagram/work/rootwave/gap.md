# 由首根和首驻点分别分辨有序性

研究推导，待复核。沿用[绕数与反集中](spread.md)的偶周期盒、$B=|\bar s|^2$、$b=\mathbb E B$、$K=\mathbb E W^2$，以及[驻点反演](stationary.md)的 $F,r_j,u_j,s_j,a_j,H_j,w_j$。$q_1,p_1$ 是单球面特征函数 $\phi$ 的首个正根、首个正驻点。写 $D=\partial_\beta$。本页的两个缺口都是**无量纲**的，
$$
  \Delta_L=1-\frac{q_1^2}{V^2 r_1^2 b},\qquad
  E_L=1-\frac{F(u_1)}{\phi(p_1)} .
$$
第一个缺口比较首根与二阶矩，第二个只看第一个波谷的深度，均不要求预先知道 $m_*$。

## 任意温度的下界

在任意偶周期盒有 $0<\Delta_L,E_L<1$，并且
$$
 \boxed{\qquad
     \frac{c_N}{(1+K)^2}
         \ \le\ \min(\Delta_L,E_L)
         \ \le\ \max(\Delta_L,E_L)
         \ \le\ C_N\frac{\operatorname{Var} B}{b^2}.
        \qquad}                                                     \tag{1}
$$
在 $m_*(\beta)=0$ 的温度，沿全部偶边长，
$$
                 L^2\min(\Delta_L,E_L)\longrightarrow\infty .       \tag{2}
$$
反过来，在有序集内的任意紧区间，令 $d=(N-1)/2$，$\mathcal S=\sum_{n\ne0}(4\pi^2|n|^2)^{-2}$，则沿二次幂有
$$
 \boxed{\begin{aligned}
    L^2\Delta_L&=N d\mathcal S/\rho^2 +O(L^{-\eta}),\\
    L^2 E_L&=p_1^2 d\mathcal S/(2\rho^2)+O(L^{-\eta}),
 \end{aligned}}                                                     \tag{3}
$$
$\eta>0$，两式允许任意固定阶 $D$ 导数。故任一缺口乘 $L^2$ 沿二次幂有界都等价于正磁化。这也给出了不含磁化归一化因子的两种刚度读数。

## 单球面曲线

写 $f(v)=\phi(\sqrt v)$。由[球面方程 (4)](envelope.md#逐根识别)，
$$
            \frac{d}{dz}(\phi(z)^2+\phi'(z)^2)
                               =-\frac{2(N-1)}z\phi'(z)^2 .
$$
故 $\phi(p_1)<0$ 是非负轴上的唯一全局最小值。并且 $f''>0$ 在 $[0,p_1^2]$ 上成立。确实 $f'(v)=-\phi_{N+2}(\sqrt v)/(2N)$，下标表示球面分量数，由原点幂级数或分部得到。$p_1$ 为 $\phi_{N+2}$ 的首根，此前该函数严格下降，由同维球面方程乘 $z^{N+1}$ 积分即知。端点二阶导数的严格性由原点级数和简单根给出。于是存在 $c_N>0$，全部 $v\ge0$ 上
$$
 \begin{aligned}
    f(v)-f'(q_1^2)(v-q_1^2)
        &\ge c_N\min(1,(v/q_1^2-1)^2),\\
    f(v)-f(p_1^2)
        &\ge c_N\min(1,(v/p_1^2-1)^2).
 \end{aligned}                                                      \tag{4}
$$
第一行在 $v\ge p_1^2$ 用最小值及切线继续下降。第二行在最小值外的正间隙可用上面的能量下降，或 $\phi(z)\to0$。

按共同旋转 $F(r)=\mathbb E f((Vr)^2 B)$。将 (4) 首行取 $r=r_1$，以[反集中 (1)](spread.md#反集中与最低格频)在 $a=q_1^2/(V r_1)^2$ 使用，得到
$$
       -f'(q_1^2)\big[(V r_1)^2 b-q_1^2\big]\ge c_N/(1+K)^2 .
$$
化为 $\Delta_L$ 的下界。第二行在 $r=u_1$ 直接给 $E_L$ 的下界。$F(u_1)<0$ 因首根简单且 $u_1$ 在前两根之间。上界只需在 $Q=\operatorname{Var}B/b^2$ 充分小时证明。在 $z$ 有界的区间，对 $u=B/b$ 将 $\phi(z\sqrt u)$ 在 $u=1$ 展开至一次，余项及其前两阶 $z$ 导数均至多 $C(u-1)^2$。$u$ 很大时用两次 $z$ 导数至多付 $C u$ 即可。故 $F(z/(V\sqrt b))$ 至二阶导数与 $\phi(z)$ 相差 $O(Q)$。由简单根和非退化驻点，首根与首驻点在此坐标下离 $q_1,p_1$ 均为 $O(Q)$，原点附近由二阶导数离零排除其它驻点。得 (1)，再用[无序时的绕数上界](spread.md#反集中与最低格频)得 (2)。

式 (3) 次行由[驻点振幅 (6)](envelope.md#较小序号的逐温度展开)。首行写 $a=1+\mu_0 X_L/L$，$\sigma^2=\operatorname{Var}_0 X_L$，$X_L=L(\sqrt B/m-1)$，则
$$
     b=m^2(a^2+\sigma^2/L^2),\qquad
     V m r_1 a=q_1\left(1+\frac{d\sigma^2}{a^2 L^2}\right)+O(L^{-3}).
$$
后式将[同一页 (7)](envelope.md#较小序号的逐温度展开)在 $q_1$ 处求根，用 $\phi''(q_1)=-2d\phi'(q_1)/q_1$ 即得。由[逐温度模长矩 (2)](shape.md#结论)，$\sigma^2=d\mathcal S/\rho^2+O(L^{-\eta})$，三式的余项都允许固定阶变温，故得证。

## 低驻点对首根缺口的全部贡献

在每个有限盒有严格正权式
$$
 \boxed{\begin{aligned}
     -D\log\Delta_L
       &=\frac{1-\Delta_L}{\Delta_L}
                \sum_{j\ge1} \frac{s_1}{a_j} w_j(-s_1)H_j,\\
     -D\log E_L&=\frac{1-E_L}{E_L}\,H_1.
 \end{aligned}}                                                     \tag{5}
$$
确实 $1-\Delta_L=q_1^2/(2N s_1 K_{\rm mag}(0))$，这里 $K_{\rm mag}(0)=\sum s_i^{-1}=V^2 b/(2N)$，与绕数 $K$ 区别。用[驻点反演 (1)](stationary.md#同一套正权)的两式相减，$w_j(-s_1)-w_j(0)=(s_1/a_j)w_j(-s_1)$，即得首行。次行直接微分。

在每个有序温度，沿二次幂令 $L$ 增长，(5) 两式的极限都是 $2D\log\rho$。而且首行每个固定 $j$ 的带前因子贡献满足
$$
   \frac{1-\Delta_L}{\Delta_L}\frac{s_1}{a_j} w_j(-s_1) H_j
         \longrightarrow
        \frac{2 q_1^2}{N(p_j^2-q_1^2)}\cdot 2D\log\rho .             \tag{6}
$$
其中 $p_j$ 是 $\phi$ 的第 $j$ 个正驻点。由[低驻点 (6)、(8)](envelope.md#首根反演的哪部分尚未控制)及 (3) 即得。右侧 $2D\log\rho$ 前的各个系数相加为一。事实上 $\phi_{N+2}$ 的零点是 $\pm p_j$，故
$$
       \sum_{j\ge1}(p_j^2-q_1^2)^{-1}
            =-\frac{\phi_{N+2}'(q_1)}{2q_1\phi_{N+2}(q_1)}
            =\frac{N}{2q_1^2}
$$
由单球面乘积和 $\phi_{N+2}(z)=-N\phi'(z)/z$ 得到。因此先送 $L$ 再增加所保留的驻点数，(5) 首行的有符号尾和趋于零。此处没有断言尾部的绝对值之和趋于零。与[首根速度本身的 (8)](envelope.md#首根反演的哪部分尚未控制)不同，首根相对磁化率的速度已由固定序号的驻点读全。

## 一枚驻点的重入检验

设 $\beta_a<\beta_b$ 且 $m_*(\beta_a)>0,\ m_*(\beta_b)=0$，令 $R_L=L/(1+K(\beta_b))\to\infty$。对 $D_L=\Delta_L$ 或 $E_L$ 均有
$$
       \int_{\beta_a}^{\beta_b} -D\log D_L(\beta)\,d\beta
                         \le -2\log R_L+C_{\beta_a,N}               \tag{7}
$$
沿二次幂成立。还能只取 $D_L$ 落在
$$
       L^{-2}[R_L^{\,\alpha}, R_L^{\,\gamma}],
                \qquad 0<\alpha<\gamma<2
$$
内的温度，被积量不变，则充分大尺寸时积分恰为 $-(\gamma-\alpha)\log R_L$。这是由 (1)、(3) 在两个端点的位置对 $\log D_L$ 作截断得到的等式。区间内不假设有序、无序或磁化率发散的连通性。对 $E_L$，在 (5) 中只用一个虚场驻点的最近邻键增量。尚未在上述中间范围证明阻止 (7) 的单侧界。

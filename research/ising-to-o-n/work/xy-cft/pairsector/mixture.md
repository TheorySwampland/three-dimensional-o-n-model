# 自旋二的两列有号谱与正剖面

**限制结果，研究推导待复核。** [原例](example.md)的 $W_2=0$ 已被[光面中点式](../pairball/bridge.md)排除。下面保留两列间隔二的谱，使 $W_2$ 取中点式所需的严格负值，并给出一份正概率剖面。所实现的条件列在本节。没有构造四磁腿交叉对称的关联，也没有把正剖面嵌入真实光面测度的共同 Hilbert 空间。后一个问题中，剖面的二阶矩只给出部分信息。

## 结论

固定 $1/2<\Delta<3/4$，写 $\delta=\Delta-1/2,\ q=2\Delta,\ Q=2q/\pi$。任取 $0<\alpha<\delta$。取支在 $(0,1)$ 内的光滑紧支概率密度 $\chi(b)$，将下列两个独立随机量组合为一个实数，
$$
   b\sim\chi(b)\,db,\qquad
   s\sim\frac{\Gamma(2+\alpha)}
          {\sqrt\pi\,\Gamma(3/2+\alpha)}(1+s^2)^{-2-\alpha}\,ds,
       \qquad \sigma=\sqrt{1-b}\,s .
$$
记 $\nu$ 为 $\sigma$ 的律。其均值为零，二阶矩
$$
             v=\frac{1-\mathbb E b}{1+2\alpha}\in(0,1).
$$
记 $H(A,B;C;z)={}_2F_1(A,B;C;z)$。取[自相似横向剖面 (8)](../pairball/profile.md#自相似横向剖面)及其[Abel 积分 (2)](../pairball/abel.md#结论)，精确地写为
$$
 \begin{aligned}
  \ell(y)
   &=\frac{\pi Q}{8\,\operatorname{Beta}(1/2,3/2+\delta)}
          (1+y^2)^{-2-\delta}\\
   &\quad\cdot\int_{\mathbb R}
       H\!\left(\delta,2+\delta;\tfrac12;
          \frac{y^2}{1+y^2}\frac{\sigma^2}{1+\sigma^2}\right)
                  \frac{\nu(d\sigma)}{(1+\sigma^2)^\delta},\\
    f(a)&=\frac8\pi\,a^3\int_0^\infty
               \ell\big(\sqrt{a^2-1+x}\big)\frac{dx}{\sqrt x},
                           \qquad a\ge1 .
 \end{aligned}                                                       \tag{1}
$$
各项非负。$f(1)=Q$，特别 $\int_{\mathbb R}\ell(y)\,dy=\pi Q/8$。

这个 $f$ 具有[原例 (3)](example.md#恢复旋度势)的旋度势表示。只需 $j=2$ 及两列维数
$$
              d=3+2\beta+2n,\qquad
                 \beta\in\{\alpha,\delta\},\quad n=0,1,2,\ldots .
$$
具体地，令 $S=a^2-1,\ Z_d=L_d/(2C_d),\ \lambda_d=(d-1)(d-2)$，则有实数 $\alpha_d$ 满足
$$
 \boxed{\quad
     f(a)=3S(a\partial_a-1)
                \sum_d\alpha_d\lambda_d Z_d(a),\quad a>1,
                 \qquad |\alpha_d|\lesssim d^{-4}.
       \quad}                                                        \tag{2}
$$
这里 $\alpha_d$ 是有号系数，与固定的 $\alpha$ 区分。最低的 $d=3+2\alpha$ 项非零，并有
$$
 \begin{aligned}
     \sum_d\alpha_d P_{d-2}(a)&=w+\frac Q6(1-a),
                              &&0\le a\le1,\\
         W_2=U_2=\sum_d\alpha_d&=w=-\frac Q6+
                            \frac{2\delta(1-v)}{3\pi}.
 \end{aligned}                                                       \tag{3}
$$
因此给出的[三角形等式](origin.md#逆积分)和[中点式](../pairball/bridge.md#结论)均成立。中点式用常数 $B_o=1-v$，此时 $h(z)=12w(1-z^2)$，$F(z)=\delta(1-v)(1-z^2)/4$。下面还会补上[标量线段等式](../pairball/joint.md#标量的角传播)。

谱与[三维首项 (1)–(3)](../pairball/polar.md#结论)相容。确实置 $A_{d,2}=N_{d,2}\alpha_d/C_d$，则 $2^d|A_{d,2}|\lesssim d^{-1/2}$。可取 $b_{d,2}=d^{q-9/4}$，满足[单位窗上界](../pairball/belt.md)，解出 $|r_{d,2}|\lesssim d^{-1/2-q}$。此处只要求 $r$ 可平方求和，未指定整份应力的二点常数。

## 正剖面的计算

先去掉尺度因子 $\sqrt{1-b}$，并将 $\alpha$ 换成任意 $\eta>0$，所得律记为 $\nu_\eta$。此时 $\sigma^2/(1+\sigma^2)$ 服从参数 $(1/2,3/2+\eta)$ 的 Beta 律。把权 $(1+\sigma^2)^{-\delta}$ 并入第二个参数，对 (1) 的级数逐项积分，所得超几何函数为
$$
    H(\delta,2+\delta;2+\eta+\delta;y^2/(1+y^2)).
$$
外乘 $(1+y^2)^{-2-\delta}$ 后作 Pfaff 变换，得到 $H(2+\eta,2+\delta;2+\eta+\delta;-y^2)$。另有常数
$\operatorname{Beta}(1/2,3/2+\eta+\delta)/
\operatorname{Beta}(1/2,3/2+\eta)$。在 Euler 积分里先算 (1) 的 $x$ 积分，每个超几何参数都减去 $1/2$。确切说乘数为
$$
   \frac{\sqrt\pi\,\Gamma(3/2+\eta)\Gamma(3/2+\delta)
                         \Gamma(2+\eta+\delta)}
     {\Gamma(2+\eta)\Gamma(2+\delta)\Gamma(3/2+\eta+\delta)} .
$$
最后用 Euler 变换消去 $a^3$。写 $s_0=a^2-1$，合并常数有
$$
          f_\eta(a)/Q=H(\delta,\eta;3/2+\eta+\delta;-s_0).
                                                                    \tag{4}
$$
恢复尺度只需展开密度中的 $(1-b/(1+\sigma^2))^{-2-\alpha}$，得到条件于 $b$ 的概率律
$$
          (1-b)^{3/2+\alpha}\sum_{m\ge0}
                         \frac{(3/2+\alpha)_m}{m!}b^m\nu_{\alpha+m}.
                                                                    \tag{5}
$$
因此 $f$ 是 (4) 的凸组合。特别 $f(1)=Q$，$f$ 在 $a>0$ 实解析，在 $a\downarrow0$ 时 $f,f'/a$ 均有有限极限。这也可用下节的积分直接读出。

## 拆成两个无穷远分支

以下简记 $s=a^2-1,\ t=a^{-2},\ c=3/2+\alpha+\delta$，定义
$$
             \Psi(y)=\int_0^1\chi(b)(1-b)^{3/2+\alpha}
                          H(3/2+\alpha,c;\alpha;by)\,db .
$$
用 (4) 的 Euler 积分对 (5) 求和，得
$$
  \frac{f(a)}Q=\frac1{\operatorname{Beta}(\alpha,3/2+\delta)}
      \int_0^1 v^{\alpha-1}(1-v)^{1/2+\delta}
                               (1+sv)^{-\delta}\Psi(v)\,dv .         \tag{6}
$$
有分解 $f/Q=F_\alpha+F_\delta$，满足
$$
            F_\beta(a)=a^{-2\beta}\Phi_\beta(a^{-2}),\qquad
          \Phi_\beta\ \text{在 }\mathbb C\setminus[1,\infty)
                         \text{ 全纯}.
                                                                    \tag{7}
$$
具体的第一支为
$$
   F_\alpha(a)=C\,s^{-\alpha}\int_0^1 v^{\alpha-1}(1-v)^{-\delta}
               (1+v/s)^{1/2+\delta}\Psi(-v/s)\,dv,\qquad
   C=\frac{\Gamma(c)\Gamma(\delta-\alpha)\Gamma(1+\alpha-\delta)}
              {\Gamma(\delta)\Gamma(3/2+\delta)
                         \Gamma(1-\delta)\Gamma(\alpha)} .
                                                                    \tag{8}
$$
在正 $s$ 上所有幂取实支。

给出分解的细节。单份 (4) 先变成
$t^\delta H(\delta,3/2+\delta;3/2+\eta+\delta;1-t)$。在 $t=0$ 展开为两支。$t^\delta$ 支的首系数为
$\Gamma(3/2+\eta+\delta)\Gamma(\eta-\delta)/
[\Gamma(3/2+\eta)\Gamma(\eta)]$，$t^\eta$ 支为
$$
  \frac{\Gamma(3/2+\eta+\delta)\Gamma(\delta-\eta)}
                  {\Gamma(\delta)\Gamma(3/2+\delta)}
              t^\eta H(3/2+\eta,\eta;1+\eta-\delta;t).
$$
这些连接系数也可直接由无穷远两解得到。主支系数在各自为最低幂时将 Euler 积分乘该幂的倒数取极限，再按参数解析延拓。两支指数之差均非整数。对末式作 Euler 变换，余下的函数为
$H(-1/2-\delta,1-\delta;1+\eta-\delta;t)$，幂因子为 $(1-t)^{-1/2-\eta-\delta}$。在此函数的 Euler 积分用变量 $1-v$，代入 (5) 即得 (8)。对 $|t|$ 小，两支分别收敛，第一支由 (8) 的收敛幂级数得到。对另一支可用固定小圆 $|t|=t_0$ 上 (4) 两岸的 Euler 积分界。具体地，(6) 中 $\Psi(v)$ 换成各单项后，连同外系数至多付 $m$ 的固定幂乘 $b^m$，而 $|1+sv|^{-\delta}$ 在这圆上的 $v$ 积分一致有界。已经算出的 $t^{\alpha+m}$ 支同样有可和界。相减再除 $t^\delta$，由最大模原理即得含 $t=0$ 的正常收敛。

(8) 改用 $t$ 后，$s^{-\alpha}=t^\alpha(1-t)^{-\alpha}$，$\Psi$ 的自变量为 $-tv/(1-t)$，在 $t$ 的割平面全纯。故第一支得到 (7)。第二支先在同一割平面再割去负实轴上由相减定义。两岸在 $t<0$ 的每个内点都有局部解析延拓，因为 (6) 的唯一内积分分支点可以从指定一侧绕开，$\Psi$ 在 $[0,1]$ 的共同复邻域内全纯。从 $t=0$ 附近已知两岸相接，故沿整条开负轴相接。这证得 (7)。

第一支的首项严格正。第二支的首项是 (5) 对
$\Gamma(3/2+\eta+\delta)\Gamma(\eta-\delta)/
[\Gamma(3/2+\eta)\Gamma(\eta)]$
的平均，$\eta=\alpha$ 项严格负，$\eta=\alpha+m,\ m\ge1$ 项严格正。因而若需第二支的首项非零，只须取 $\chi$ 的支撑充分靠近零。下文不依赖第二支首项非零。

## 两岸上界

在 $a$ 的闭右半面内，从上下两区分别取到边的值。写
$$
                  g_\beta(a)=Q F_\beta'(a)/a .
$$
则有
$$
 \begin{aligned}
       |g_\beta|+|g_\beta'|&\lesssim1
                      &&(|a|\le2,\ |a-1|\ge1/8),\\
   |g_\beta|+|a-1|\,|g_\beta'|&\lesssim |a-1|^{-\delta}
                      &&(|a-1|<1/8),\\
            |g_\beta'|&\lesssim |a|^{-3-2\beta}
                      &&(|a|\ge2).
 \end{aligned}                                                       \tag{9}
$$
第三行由 (7) 得到。前两行只需对 (6)、(8) 分别证明。

先说明光滑混合的作用。$\Psi(y)$ 在割线两岸分别光滑到边，各固定阶 $(y\partial_y)^i\Psi$ 都为 $O_i((1+|y|)^{-3/2-\alpha})$。无穷远用超几何方程的两根 $3/2+\alpha,c$，相差 $\delta$。有限割线内用 $b$ 作光滑化。确切地，$by=1$ 附近只有解析项与 $(1-by)^{-3-\alpha-\delta}$ 乘解析项，因指数差非整数。对后一项将幂因子写成 $b$ 的四阶导数作用在常数倍 $(1-by)^{1-\alpha-\delta}$ 上，再把导数移给测试。任意额外 $y\partial_y$ 微分可先以 $b\partial_b$ 移出。支撑在 $0<b<1$ 内，故在任意有限非零点都给出所述边值。若只取一枚尺度，这个光滑化便会失效。

当 $|s|$ 小时，(6) 正规。对 (8) 取一次或两次 $s\partial_s$，在 $v\ge1/4$ 的贡献均为 $O(|s|^{1-\delta})$，直接用无穷远上界。在 $v<1/2$ 用光滑分割，写 $K(x)=(1+x)^{1/2+\delta}\Psi(-x)$。有
$$
 s\partial_s\big(s^{-\alpha}v^{\alpha-1}K(v/s)\big)
               =-s^{-\alpha}\partial_v\big(v^\alpha K(v/s)\big).
$$
分部积分使一次以上的微分都在原积分中多出一个 $v$ 因子，端点为零。因 $|K(x)|\lesssim(1+|x|)^{-1-\alpha+\delta}$，这部分亦为 $O(|s|^{1-\delta})$。从而得到 (9) 的第二行。

当 $s$ 近 $-1$ 时，置 $u=1-v$，唯一要估的是 $u$ 小处。略去固定光滑因子，(6)、(8) 的积分依次为
$$
        \int u^{1/2+\delta}(u- a^2/s)^{-\delta}\,du,\qquad
        \int u^{-\delta}(a^2-u)^{1/2+\delta}\,du .
$$
以 $a^2$ 为变量取一阶导数有界，二阶为 $O(|a|^{-1})$。可在 $u$ 的二幂段 $u\asymp h$ 上看，$h\gg|a|^2$ 付 $O(h^{3/2-i})$，$h\ll|a|^2$ 用各自可积的零端幂。$h\asymp|a|^2$ 时把对分支幂的微分移给光滑截断及其它因子，原幂可积，一样得到 $O(h^{3/2-i})$。$\Psi$ 的有限段边值已按任意阶控制。远离 $s=0,-1$ 时同样的内点分部积分即可。这就给 (9) 第一行。

## 反解径向积分

按[径向积分 (3)](wave.md#径向因子到虚轴)，精确写成
$$
        Z_d(\cosh R)=
            \int_R^\infty \frac{e^{-(d-3/2)r}}{
                              \sqrt{2(\cosh r-\cosh R)}}\,dr .
$$
因此取
$$
        K_\beta(R)=-\frac{\sqrt2}\pi\,\partial_R
           \int_{\cosh R}^\infty
                    g_\beta(A)(A-\cosh R)^{-1/2}\,dA .
                                                                    \tag{10}
$$
先取 $R>0$。将 $K_\beta(r)$ 替代上式中的指数即还原 $g_\beta(\cosh R)$。这是两次右侧 Abel 积分等于 $\pi$ 倍的一次普通积分，求导可在平移积分变量后进行。

由 (7)，$g_\beta(a)=a^{-2-2\beta}G_\beta(a^{-2})$，$G_\beta$ 在同一割平面全纯。在 (10) 中写 $A=a u$，$a=\cosh R$，积分成
$$
      a^{-3/2-2\beta}\int_1^\infty
          u^{-2-2\beta}(u-1)^{-1/2}G_\beta(a^{-2}/u^2)\,du .
$$
故 $K_\beta(R)=e^{-(3/2+2\beta)R}k_\beta(e^{-2R})$，$k_\beta$ 在单位圆盘全纯。这里 $a^{-2}=4z/(1+z)^2$ 将 $|z|<1$ 送入所需割平面。

在 $0<\Re R\le1,\ 0\le\Im R\le\pi/2$ 内，(10) 的积分路径还可取 $A=a+e^{i\pi/4}x,\ x\ge0$，由正实轴上的路径变形及解析延拓成立。此时 $|A-1|\gtrsim |a-1|+x$，$\partial_R$ 在被积式只产生 $\sinh R$ 乘 $g_\beta'$。用 (9) 得
$$
                 |K_\beta(R)|\lesssim 1+|R|^{-2\delta}.
$$
确实在 $a$ 近一处付
$|\sinh R|\int_0^1(|a-1|+x)^{-1-\delta}x^{-1/2}dx$。
下半片取共轭路径。故 $k_\beta$ 在同心圆上的一阶绝对积分一致有界，因为 $2\delta<1$。其 Taylor 系数 $k_{\beta,n}$ 一致有界。代回 Abel 积分得
$$
               f'(a)/a=\sum_{\beta,n} k_{\beta,n} Z_{3+2\beta+2n}(a).
$$
取
$$
          \alpha_d=\frac{k_{\beta,n}}
               {3\lambda_d(\lambda_d-2)},\qquad d=3+2\beta+2n.
$$
由[自旋二导数 (4)](../pairball/axis.md#自旋二的一个标量)或 Legendre 方程即得 (2) 的导数等式。两边在无穷远都为零，故原式成立。

## 从导数读出轴值

令 $J(a)=\sum_d\alpha_d Z_d(a)$，$\mathcal L=\partial_a(S\partial_a)$。由上节
$$
           3\mathcal L(\mathcal L-2)J=f'/a,\qquad
           3S(a\partial_a-1)\mathcal L J=f .
$$
在 $0<a<1$ 的上岸，第二式的右边实，故 $\Im\mathcal LJ$ 正比于 $a$。又
$\Im J=-\frac\pi2\sum\alpha_d P_{d-2}$，所有边值由[径向积分](wave.md#径向因子到虚轴)逐项或按内段分布取得。于是 $\sum\alpha_d P_{d-2}$ 是仿射函数加上 $\mathcal L$ 的齐次解。齐次解中带对数的一项因在一端连续而消失。端值为 $w=\sum\alpha_d$，一端左导数为 $\sum\lambda_d\alpha_d/2$。可用[普通 Legendre 的余弦公式](origin.md#低正则的另一端)，在 $a\in[1/2,1]$ 上对 $P_{d-2}$ 一次微分至多付 $C d^2$。由 (2) 及 $S Z_d'\to-1$ 得 $\sum\lambda_d\alpha_d=-Q/3$。这里用实 $R>0$ 上 $|S Z_d'|+|S Z_d|\lesssim1$，直接由径向积分分 $dR\le1$ 和其补集得到。

再由 $\int_1^\infty Z_d\,da=1/\lambda_d$，这是对 Legendre 方程积分，得
$$
     -Q+\int_1^\infty\frac{f(a)}{a^2}\,da
                =\int_1^\infty\frac{f'(a)}a\,da
                =3\sum_d\alpha_d(\lambda_d-2)=-Q-6w .
$$
绝对换和使用 $Z_d>0$ 和 $\sum|\alpha_d|\lambda_d<\infty$。单份 (4) 的积分为
$$
      \int_1^\infty\frac{f_\eta(a)}{Q a^2}\,da
        =\frac{H(\delta,1;3/2+\eta+\delta;1)}{1+2\delta}
        =\frac{1+2\delta/(1+2\eta)}{1+2\delta}.
$$
第一步换为 $t=a^{-2}$ 并对 $H(\delta,3/2+\delta;3/2+\eta+\delta;1-t)$ 逐项积分，第二步用 Euler 积分。因 $1/(1+2\eta)$ 是 $\nu_\eta$ 的二阶矩，按 (5) 平均即得 (3)。

## 补标量等式

令 $\kappa=w/8+Q/48$。另取 $j=2$ 和 $j=0$ 的标量螺旋度，使
$$
      \sum_d u_{d,2}C_d P_{d-2}(a)=-\kappa,\qquad
      \sum_d u_{d,0}C_d P_{d-2}(a)=\kappa P_2(a)
                  \qquad(0\le a\le1).
$$
为免对频率集额外加假设，具体做法是**把标量螺旋度允许的维数扩充**到 $d=9/2+n,\ n\ge0$，两个自旋均如此，扩充项的二频系数取零。对 $-\kappa\cos(t/2)$ 和 $\kappa\cos(5t/2)$ 分别用[原例的余弦延长](example.md#构造)，使 $u_{dj}C_d$ 按任意次幂快降。相应的[标量首项 (5)](../pairball/balance.md#标量虚拟插入)可取多项式衰减的 $b_{d,j}>0$ 并解出平方可和的 $r^0_{dj}$。故
$$
       K_0(a,c)=\kappa(P_2(a)-P_2(c))
$$
给出整片的[标量等式及两螺旋度合并等式](../pairball/joint.md)。扩充不改变 (1)–(3)，也没有要求扩充的维数真的出现在某个四点函数里。

尚未把这些条件联合提升到质量坐标、全光面正测度及其局域性。特别，常数 $B_o$ 的[两质量例](../weakform/product.md)只实现了指定二阶矩的亏损，不自动实现 (1) 中的整份 $\nu$。

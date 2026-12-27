# 零漂移的 Dirichlet 型例子

**研究推导，待复核。** 本页在连续空间构造四线性型，用来区分[零漂移](drift.md#结论)中已经有的限制和仍需的输入。没有构造格点自旋列。取任意颜色数 $N\ge3$、任意盒和指数 $1<\beta\le2$。给出一个非零的平移不变四阶型，具有两对正性、[一对缩窗的精确系数](mean.md#结论)、[无穷远外腿](joint.md#结论)，并通过全部同一报告的三比一检验。这最后一项包括随位置变动的 Lorentz 方向。

## 四个磁势

在 $\mathbb R^3$ 上取
$$
            K=(-\Delta)^{\beta/2},\qquad G=K^{-1},\qquad
               \mathcal E(U,V)=\langle U,K V\rangle .
$$
$G(x)=c_\beta |x|^{\beta-3}$，可由
$|\xi|^{-\beta}=\Gamma(\beta/2)^{-1}\int_0^\infty t^{\beta/2-1}e^{-t|\xi|^2}\,dt$
作热核积分得到。它是正 Yukawa 混合，因 $r^{\beta-2}$ 在 $r>0$ 是非负测度的 Laplace 变换。$\beta=2$ 时 $\mathcal E$ 是梯度内积，$\beta<2$ 时有
$$
        \mathcal E(U,V)=\tfrac12\iint
           (U_x-U_y)(V_x-V_y)\,J_\beta(x-y)\,dx\,dy,\quad
        J_\beta(x)=c'_\beta |x|^{-3-\beta}.
$$
这由 $1-\cos(\xi\cdot x)$ 对 $J_\beta$ 的积分经旋转和缩放得到，常数按符号 $|\xi|^\beta$ 选取。

取实连续紧支窗 $f,g,h,k$，写 $F=G f,\ H=G h$ 等，逐点乘积用普通乘法。令
$$
 \boxed{\quad
        A(fg;hk)=\mathcal E\big((G f)(G g),(G h)(G k)\big),
        \qquad S(f,f;h,k)=\mathcal E(F H,F\,G k).
         \quad}                                                     \tag{1}
$$
$S$ 对前一对极化。它在两对内部对称，且交换两对不变，$A$ 恰是[正交配对](four.md#四阶型)的 $S(f,h;g,k)+S(f,k;g,h)-S(f,g;h,k)$。同窗时
$$
                        d(f)=\mathcal E(F^2,F^2)>0\qquad(f\ne0).
$$
这里势有界，属于齐次能量空间，乘积仍有有限能量。确实单个势的能量是 $G(f,f)$，可用 Fourier 变换或截去低频再过极限验证；乘积只用两项差分或梯度。双线性配对 $\mathcal E(Gf,U)=\int f U$ 同样可用于这些乘积。在任一固定盒内，所有上界按测试的一致范数控制。

按 $f(x)\mapsto f(x/r)$ 缩放四份测试，(1) 乘以 $r^{3+3\beta}$。于是 $d(B_r)\asymp r^3 p(r)^3$，$p(r)=\int_{B_r}G$，正是[零漂移的量级](drift.md#缩回一座内盒)。以下为检验测量方向，允许 $f$ 取任意实值，$h,k\ge0$。有
$$
                              S(f,f;h,k)\ge0 .                      \tag{2}
$$

## 两对正性和外腿

置 $L=G k$。在跳核情形逐边相乘得
$$
 \mathcal E(F H,F L)
     =\tfrac12\int F^2(hL+kH)
        +\tfrac14\iint (F_x-F_y)^2(H_xL_y+H_yL_x)\,J_\beta(x-y).
                                                                    \tag{3}
$$
这里以及下文略去双积分的 $dx\,dy$。$\beta=2$ 时末项换成 $\int HL|\nabla F|^2$。这就给 (2)。

对[无穷远的单位势窗](end.md#结论) $a_R$，$A_R=G a_R$ 一致有界，在每个固定紧集趋于一，且 $\|\nabla A_R\|_\infty\lesssim R^{-1}$，由 $\beta>1$ 直接积分势核的一阶导数。故对每个固定势 $H$，
$$
                       A_R H\longrightarrow H
                                \quad\text{在能量半范数下}.
$$
说明尾部。令 $B_R=A_R-1$，对跳核在 $B_R H$ 的差分中，含 $H_x-H_y$ 的项由支配收敛处理。其余项需
$$
           \int |H_x|^2\int |B_R(x)-B_R(y)|^2 J_\beta(x-y)\,dy\,dx
                                                   \longrightarrow0 .
$$
内积分按 $|x-y|$ 在 $R$ 处分开，至多 $C R^{-\beta}$，故 $|x|\le C_0 R$ 的费用至多
$C R^{-\beta}(1+\log R+R^{2\beta-3})$。在 $|x|>C_0 R$，取 $C_0$ 超过外窗支撑常数的四倍，$|x-y|\le|x|/2$ 时用
$|\nabla A_R|\lesssim R^{3-\beta}|x|^{\beta-4}\lesssim |x|^{-1}$，其余只用一致界。所以内积分至多 $C|x|^{-\beta}$，外部积分为 $O(R^{\beta-3})$。梯度情形用同样的两区一阶界即可。将该收敛代回 (1)，得
$$
 \begin{aligned}
     M_\infty(h,k)&=G(h,k),\\
     T_\infty(f;h,k)&=\tfrac12\int (G f)(h\,G k+k\,G h).
 \end{aligned}                                                       \tag{4}
$$

由于准确齐次性，从 $a_R$ 改成固定非负非零光滑外窗在小球的势单位，就直接得到[回归内盒的三式](origin.md#结论)。具体沿 $r\downarrow0$ 把 $a$ 变成大坐标的 $r^\beta a(z+r\,\cdot)$，其势在原点为 $(Ga)(z)$，小窗用 $r^{-\beta} f((\,\cdot-z)/r)$。四份这样变换的能量乘 $r^{3-\beta}$ 即得原单位的值。故[方差单位小球](touch.md#结论)有
$$
      \lim_{r\to0} S(e_{z,r},e_{z,r};f,h)
             =G(e_{0,1},e_{0,1})\, (Gf)(z)(Gh)(z) .                \tag{5}
$$
外窗带号时拆为正负两部分。$G$ 的一个整体常数或 $S$ 的正系数只影响上述系数的换算。

## 同一份报告上的精确正分解

令 $J=\operatorname{diag}(1,-1,\ldots,-1)$，用 $u\cdot v=u^\top Jv$，$u^2=u\cdot u$。取任意逐点实半正定的连续紧支矩阵 $Q=B^\top B$，满足 $I-BJG B^\top$ 有严格正底。对任意闭未来锥内的连续紧支输入 $n,m$，令
$$
 \begin{aligned}
    P&=(I-Q JG)^{-1},& f&=P n,\qquad h=P m,\\
    V&=G f,& W&=G h,\qquad q(V,V)=(JV)^\top Q(JV).
 \end{aligned}
$$
$G$ 仍逐色作用。由[逐点内积判别的必要方向](../frame/dual.md#锥内解与报告的正底)，$V,W$ 逐点在闭未来锥。可先在包含支撑与所观察点的固定大盒上取严格正输入，随后逼近。这一论证只用正 Yukawa 混合与报告正底。

由 (1)，[三比一检验](pump.md#同一报告的次序)所需的量除去一个固定正常数正是 $\mathcal E(V^2,V\cdot W)$。定义
$$
                        R_u v=2(u\cdot v)u-u^2 v .
$$
无论 $u$ 是否类空，$R_u$ 都把闭未来锥送入自身。事实上 $(R_u v)^2=(u^2)^2 v^2$，而时间分量为 $(u_0^2+|u'|^2)v_0-2u_0(u')^\top v'\ge0$。则跳核情形有恒等式
$$
 \boxed{\begin{aligned}
       2\mathcal E(V^2,V\cdot W)
       ={}&\int \big[V^2 V\cdot m+(R_V n)\cdot W
                                   +2(V\cdot W)q(V,V)\big]\\
          &+\iint (R_{V_x-V_y}V_y)\cdot W_x\,J_\beta(x-y)
                   \ \ge0 .
 \end{aligned}}                                                     \tag{6}
$$
在梯度情形将双积分换成
$2\sum_{j=1}^3\int (R_{\partial_j V}V)\cdot W$，仍非负。

为证先把第一行替换为 $\int[V^2 V\cdot h+(R_V f)\cdot W]$。由于 $h=m+QJW,\ f=n+QJV$，两份含 $V^2$ 的 $Q$ 项恰好相消，故与原式一致。按弱配对 $f=K V,\ h=K W$，将第一行每项都用能量写出。对跳核，分别以 $V_x,V_y$ 为 $v,v'$，以 $W_x,W_y$ 为 $w,w'$。两倍能量的单边代数式为
$$
 \begin{aligned}
 &2(v^2-v'^2)(v\cdot w-v'\cdot w')\\
 &\quad=(v^2 v-v'^2 v')\cdot(w-w')
       +(v-v')\cdot(R_v w-R_{v'}w')\\
 &\qquad\quad +(R_{v-v'}v')\cdot w+(R_{v-v'}v)\cdot w' .
 \end{aligned}
$$
直接比较 $w,w'$ 系数即可。乘 $J_\beta/2$ 积分得到 (6)，每项绝对收敛，因为两个差分的乘积可用能量 Cauchy 控制。对梯度情形取 $v'=v+t\partial_j V,\ w'=w+t\partial_j W$ 比较 $t^2$ 项即可。

所以即使把逐点精度和极化方向都留在同一份测试里，三比一的符号仍与非零的 (1) 相容。将整函数取为相应四次齐次式的指数时，没有可见根，高次倒根条件也是空的。本例没有声称这种指数可由真实零场配分在该单位下达到。

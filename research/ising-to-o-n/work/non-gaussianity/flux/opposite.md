# 从实轴外侧的奇偶性取得两腿相反推进

**研究推导，待复核。** 沿用[整个光锥外的边界等式](cone.md)的 $F,P,Q,b_R$ 和历史界 (1)，仍是假定四点 Wick 的三维最近邻零场周期极限，固定有限 $N\ge3$。本页先把同一坐标方向的两根磁腿分别沿相反方向推进，再和[同向推进的有限次数](boost.md#同时置零一个切坐标)合用。

## 结论

令 $\Lambda_s$ 是在 $(E_p,p_1)$ 上的快度推进。有统一整数 $D<\infty$ 及局部平方可积系数，使
$$
 \boxed{\quad
   F(\Lambda_s p,\Lambda_{-s}q)=\sum_{j=-D}^D e^{js} F_j(p,q),
           \qquad \mathcal R_\pi F_j=(-1)^j F_j .
          \quad}                                                   \tag{1}
$$
$\mathcal R_\pi$ 同时反转向量的第零、第一坐标。第二切轴也成立。于是对两根磁腿分别在两个切向作**单腿**推进时，都有 $e^s$ 的有限 Laurent 次数，上界不依赖质量和动量。这一步不使用带磁源的整数流高阶矩，也不要求有紧支实时间脉冲能够裁到单个质量。

## 拼接正负深度

记[同时间磁词的壳变换](cone.md#两个互换的时间坐标)为 $D_i(t,r)$。其中微分算子取
$$
        A=a(\Delta)\,\partial,\qquad B=b(\Delta),
      \qquad \partial\in\{1,\partial_0,\partial_1\}
$$
且 $a,b$ 是任意实多项式。记两微分算子合计在反转第零、第一坐标时的符号分别为 $\eta,\eta_1$，在向量分量 $i$ 上对应符号为 $\kappa_i,\kappa'_i$。固定 $u>0$ 和第二切坐标 $v,w\in\mathbb R$。写
$$
     t=u\cosh z,\qquad r=-\mathrm i u\sinh z,\qquad
     h_i(u,z)=
      \begin{cases}
        D_i(t,r),&\cos(\Im z)>0,\\
        \kappa_i\eta\,D_i(-t,r),&\cos(\Im z)<0 .
      \end{cases}                                                   \tag{2}
$$
两开集上都在绝对收敛的管域内。对每个固定 $u$，(2) 拼成整函数，有
$$
 \begin{aligned}
        h_i(u,z+2\pi\mathrm i)&=h_i(u,z),\\
        h_i(u,z+\pi\mathrm i)&=\kappa_i\kappa'_i\eta\eta_1 h_i(u,z),\\
        h_i(u,z)&=\sum_{|j|\le D_0} c_{i,j}(u)e^{jz}.
 \end{aligned}                                                       \tag{3}
$$
$D_0$ 可独立于多项式次数。第二式直接用 $r\mapsto-r$ 的空间反射。

先说明在拼接以前的增长界。对 $z=s+\mathrm i\theta$，实指数阻尼为
$$
 u|\cos\theta|\,\big[(E_p+E_q)\cosh s
                          -\operatorname{sgn}(\cos\theta)
                                   (p_1-q_1)\sinh s\big].
$$
方括号既不小于 $(E_p+E_q)e^{-|s|}$，也不小于 $m+n$，后者来自两枚推进后的能量下界。因此在 $u$ 的正紧区间上，
$$
       |h_i(u,z)|\le C e^{C_0|s|}|\cos\theta|^{-C_1}.               \tag{4}
$$
把一半阻尼按第二个下界付掉 $a(m^2)b(n^2)$，另一半用第一个下界、[壳平方积分](cone.md#两个互换的时间坐标)及单粒子测度的多项式增长。因而 $C_1$ 可依赖次数，$C_0$ 则与次数无关。若把多项式也全按总能量估计，下一节无法逐质量取回系数。

对 $u$ 乘任意光滑紧支于正半轴的测试并积分。由[边界等式 (4)](cone.md#两个互换的时间坐标)，沿 $\theta=\pi/2$ 的两侧分布边界相同。确实此处
$$
                   (\tau,r)=(u\sinh s,u\cosh s)
$$
为到 $r>|\tau|$ 的光滑换元，在测试内可用联合边界等式。核对从斜方向的趋近。将 $s,u$ 一起测试，在 $(\tau,r)$ 变量中振荡相位为
$\sin\theta\,[-\tau(E_p+E_q)+r(p_1-q_1)]$。阻尼为
$|\cos\theta|\,[r(E_p+E_q)\mp\tau(p_1-q_1)]$，
紧支上至少为 $c|\cos\theta|(E_p+E_q)$。故关于 $\tau$ 分部积分任意次，打到阻尼上的能量都可用同一指数支付，留下任意阶能量下降。这正给出前述联合分布边界。另一条接缝 $\theta=-\pi/2$ 同理。

一变量全纯函数有相同的分布边界时可直接拼接。为明确所用版本，在每条接缝的小矩形内对两侧各取超过 $C_1+1$ 次的全纯原函数。沿法线积分及 (4) 给出两边连续到边界的原函数。它们在边界的差有同阶分布导数为零，故为低次多项式。减掉后按 Morera 定理拼接再求导即可。拼接后取 $\epsilon>0$ 使 $\epsilon C_1<1$，将均值不等式用于绝对值的 $\epsilon$ 次幂，用 (4) 在固定小圆盘上积分，得到全平面界 $C' e^{C_0|\Re z|}$。故对 $u$ 配对后为 (3) 中的有限 Laurent 和，次数至多取 $\lceil C_0\rceil$。最后在实快度上用固定 $2D_0+1$ 个点插值，(2) 在开条带中关于 $u$ 连续，恢复每个 $u$ 的 (3)。

## 两种推进留下的谱变量

对固定 $v,w,u$，(3) 在把实快度 $s$ 换成 $s+\lambda$ 后仍是 $s$ 的同次、同奇偶 Laurent 和。只在积分中换元 $p\mapsto\Lambda_s p,\ q\mapsto\Lambda_{-s}q$，得
$$
 \begin{aligned}
 h_i(u,s+\lambda)
       &=\int e^{-u[L\cosh\lambda-D'\sinh\lambda]
                           +\mathrm i(vp_2+wq_2)}
              a(m^2)b(n^2)\,d_s(p)\,
             F_i(\Lambda_s p,\Lambda_{-s}q)\,d\gamma(p)d\gamma(q),\\
 L&=E_p+E_q,\qquad D'=p_1-q_1 .
 \end{aligned}                                                       \tag{5}
$$
三种 $d_s$ 分别为
$$
           1,\quad -E_{\Lambda_s p},\quad \mathrm i(\Lambda_s p)_1 .
$$
用 $\cosh s,\sinh s$ 作后两行的线性组合，即可将 $d_s$ 换成 $p_1$。此时次数增加至多一，$\pi\mathrm i$ 平移的符号则恰好恢复为无微分时的 $\kappa_i\kappa'_i$，因为原两行都多一个负号。

因此 (1) 中的任一插值等式及奇偶性等式，其两边之差对 (5) 的两类测试 $1,p_1$ 都为零。先用 $u,\lambda,v,w$ 的变换唯一性。$(u\cosh\lambda,u\sinh\lambda)$ 遍历未来开锥，正深度指数控制全部多项式。故可取回 $L,D',p_2,q_2$ 的联合测度。限制 $L\le L_0$ 后，两个质量都在 $[0,L_0]$，此时 $a(m^2)b(n^2)$ 的线性组合一致逼近任意连续质量测试，可再取回质量。这一步先固定能量带，且所有多项式共用同一组插值关系。

还须取回第一切动量。对给定的这些变量，$p_1$ 满足
$$
     \sqrt{m^2+p_2^2+p_1^2}
          +\sqrt{n^2+q_2^2+(p_1-D')^2}=L .
$$
略去 $m=p_2=0$ 或 $n=q_2=0$ 的零测例外，左端严格凸，至多两解。测试 $1,p_1$ 足以分别取回两支，重合处只需一个测试。可在有界能带上对有限测度作条件分解。回到原变量，就得 (1) 的局部平方平均等式。此处对任一固定快度用显式的有限插值系数即可，不需要在零测例外内逐点选快度。

## 合成单腿作用

[同向推进 (4)](boost.md#同时置零一个切坐标)给共同作用 $\mathcal C_s$ 的有限次数及 $\mathcal R_\pi$ 奇偶性。(1) 给相反作用 $\mathcal A_t$ 的同类结论。因这两种作用对易，先按 $s$ 的固定插值展开，再按 $t$ 展开，就知
$$
             \mathcal C_s\mathcal A_t F
                           =\sum_{j,k} e^{js+kt}G_{jk} .
$$
把 $s$ 或 $t$ 各自加 $\pi\mathrm i$ 都相当于作用 $\mathcal R_\pi$。故 $j,k$ 奇偶性不同的系数为零。取 $s=t$ 时只动第一根腿，快度为 $2s$，次数 $(j+k)/2$ 是整数。取 $s=-t$ 给出另一根腿。两个切向各自如此。

由此可以直接[确定每枚磁质量的电荷](diagonal.md)。

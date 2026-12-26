# 光面模平移的一次项与带漂移的区域包含

**研究推导，待复核。** 用[光面剖面代数](../action/horizon.md)、[连续剖面及二次矩](../action/moment.md)和[精确能量二次项](../action/speed.md)。令 $H=P_u$，$Q=P_{y^2}$，$\mathcal A_0=M(W)$，$U_h=e^{-iP_h}$，故 $\mathcal A_h=U_h\mathcal A_0 U_h^*$。沿用[差算子的自伴实现](oscillator.md)。以下不要求内部全词截锥等于外楔交。

## 抛物线的精确速度

对任意 $s\in\mathbb R$，令 $H_s$ 为[形式 $H+sL$ 的自伴实现](oscillator.md#算子域)。任给 $t>0$ 和有界 Lipschitz 剖面 $g$，
$$
 \boxed{\quad
      e^{itH_s}\mathcal A_g e^{-itH_s}
                         \subset \mathcal A_{g_{s,t}},\qquad
      g_{s,t}(y)=\inf_z\left(g(z)+
                \frac{(y-e^{st}z)^2}{b_s(t)}\right),
      \quad b_s(t)=\int_0^t e^{2sr}\,dr .
       \quad}                                                       \tag{1}
$$
取 $g=0$，每个 $H_s$ 的正时间群都把同一楔代数送入自身。所有 $H_s$ 消去真空，且
$$
       e^{-2isQ}H_s e^{2isQ}=H_{-s},\qquad
       V_r H_s V_{-r}=e^r H_{s e^{-r}} .                              \tag{2}
$$
第二式中的 $V_r$ 为沿 $x$ 推进。两式在 $s\ne0$ 时直接由 $H_s=e^{isQ}\overline{(H-s^2 Q)}e^{-isQ}$ 及 $H,Q$ 在推进下相反的权重给出，$s=0$ 由平移律给出。

## 逐步传递剖面

记
$$
       \mathcal T_a h(y)=\inf_z\{h(z)+(y-z)^2/a\},\quad a>0 .
$$
[光向位移](../action/cost.md#一个二次代价)的包含
$e^{iaH}\mathcal A_h e^{-iaH}\subset\mathcal A_{\mathcal T_a h}$
同样适用于 $h=c y^2+g(y)$，其中 $g$ 有界 Lipschitz，$1+ac>0$。为证此事，将 $h$ 的值截在 $[-R,R]$ 中，所得剖面有界 Lipschitz。在下确界中，$z$ 的二次项加代价有正系数；用 $\min(c,0)$ 给出统一下界。取 $z=y$ 给出上界，故极小点在每个紧的 $y$ 区间上留在固定紧集，变换后逐点收敛，仍有一致二次增长。由光面正测度的二阶矩，两个剖面群都强收敛。以相应群元从两侧搬回 $\mathcal A_0$，强闭性保留所需包含。

取 $a=t/n$，对[酉群乘积 (4)](oscillator.md#差算子的交换子界)逐步应用上述包含。从
$h_0=g+s y^2$ 出发，迭代 $h_{j+1}=\mathcal T_a(h_j+a s^2 y^2)$，最后减去 $s y^2$。每一步写成
$$
        h_j(y)=c_j y^2+
              \inf_z\left(g(z)+\frac{(y-\lambda_j z)^2}{d_j}\right),
$$
其中 $(c_0,\lambda_0,d_0)=(s,1,0)$，分母零时要求差为零。完全平方得
$$
 \begin{aligned}
       w_j&=c_j+a s^2,\qquad l_j=1+a w_j,\\
       c_{j+1}&=w_j/l_j,\quad
       \lambda_{j+1}=l_j\lambda_j,\quad
       d_{j+1}=l_j^2 d_j+a l_j .
 \end{aligned}
$$
这使用了连续做两次平方代价的下确界时两份分母相加。余项始终有界且 Lipschitz，因 $y$ 变动时可将 $z$ 同步移动。对 $0\le j\le n$，有 $c_j=s+O_{s,t}(a)$。事实上更新在 $c=s$ 处误差为 $O_s(a^2)$，在 $|c-s|\le1$ 上 Lipschitz 常数至多 $1+C_s a$；作几何级数求和，对大 $n$ 一直留在该区间。于是 $l_j>0$，
$$
                  \lambda_n\to e^{st},\qquad d_n\to b_s(t).
$$
后一式由递推展开成 Riemann 和。故 $h_n-s y^2$ 逐点趋于 (1) 的剖面，且有共同二次增长上盖。再用真空表示上的强收敛即可。

## 有界斜率场

令 $f$ 为实光滑有界函数，一、二阶导数有界。对任意 $s\in\mathbb R$ 在 $P_v$ 各有界谱段定义
$$
    H_{s,f}=
       U_{sf}^*\left(H-\tfrac{s^2}4 P_{(f')^2}\right)U_{sf}.
$$
中间为有界扰动。各段直和给出全空间的自伴算子，真空能量为零。[精确二次项](../action/speed.md#结论)给出相应段上的形式
$$
                          H_{s,f}[\xi]=H[\xi]+s L_f[\xi].
$$
对有界 Lipschitz 剖面 $g$，有
$$
 \boxed{\quad
    e^{itH_{s,f}}\mathcal A_g e^{-itH_{s,f}}
                            \subset\mathcal A_{g_{s,t}^f},\qquad
    g_{s,t}^f(y)=
      \inf_{\gamma(t)=y}\left\{g(\gamma(0))+
             \int_0^t\left|\dot\gamma(r)
                         -\tfrac s2 f'(\gamma(r))\right|^2dr\right\}.
       \quad}                                                       \tag{3}
$$
取所有有平方可积速度的绝对连续路径。取 $g=0$ 时，沿有界 Lipschitz 速度场反向解常微分方程给零代价，故仍是楔内移。

对中间括号用酉群乘积，先在每个有界谱段用有界扰动，再令各段穷竭。每个近似酉仍取整个 Hilbert 空间上的酉，按代数包含时不投到能带上。用 $a=t/n$，逐步添上 $a s^2(f')^2/4$ 并作 $\mathcal T_a$，两端分别加、减 $s f$。所得剖面为
$$
 \inf_{z_n=y}
 \left\{g(z_0)+s f(z_0)-s f(y)
       +\sum_{j=0}^{n-1}
         \left[\frac{|z_{j+1}-z_j|^2}{a}
                         +\frac{a s^2}4 |f'(z_j)|^2\right]\right\}.
$$
用常值路径比较，近似极小列的速度平方和有一致界。把 $z_j$ 作线性插值，沿子列在 $[0,t]$ 一致收敛且导数弱收敛。平方和下半连续，势项收敛到积分。反向对任一给定路径取等分点，并用 Cauchy 控制相应速度平方和。最后合入两端 $f$ 的差即得 (3)。各步剖面都有界 Lipschitz，终端剖面的一致有界性也由常值路径及上下界得到，故可在强极限保留包含。

(1) 和 (3) 所得都是代数包含。特别不能仅把 (1) 的参数 $s$ 放大、时间改成 $t/s$，便直接将极限写成 $L$ 的酉群；(1) 没有给这组酉在该极限的强收敛性。

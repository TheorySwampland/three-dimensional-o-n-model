# 两平面的有序耦合与所有平面的共同增压

**研究推导，待复核。** 取三维最近邻单位球面，固定 $N\ge5$、$\beta>0$，$m=\lfloor N/2\rfloor$。记 $g(t)$ 为[一个平面的体化学势增压](../../../ising-to-o-n/work/continuity/density-energy.md)，$f(t)=2g(t)/t^2$。本页给出[输运中点](interpolate.md)的另一种证明和大幅提高的范围。核心改动是直接在两份**不同平面偏移**的记录律之间作耦合。这时其余所有坐标都可保持相同，而且输运的代价恰等于一项单点各向异性。只需一次输运。

## 结论

假设 $M_\beta(h)\le C h^\alpha$，$0<h\le1$，$0<\alpha\le1/5$，写 $\theta=\alpha/(1+\alpha)$。任取 $p>1$，$j\ge0$ 为整数，$u=2^j p t\le1$。则
$$
       \boxed{\qquad
          f(t)\le\frac{p}{m} f(u)+C_{p,N,\beta}\frac{t^{4\theta}}{u^2} .
       \qquad}                                                       \tag{1}
$$
常数可依赖所给的磁化界。因而对每个
$$
               0<\nu<\frac{\log m}{\log(1/(2\theta))}
$$
都有 $f(t)\le C_\nu\log^{-\nu}(2/t)$。确实取 $b'<b<2\theta$ 和 $p>1$ 使 $m(b')^\nu>p$，选 $j$ 使 $t^b\le u<2t^b$。乘上 $\log^\nu(1/t)$ 后作几何和，见[同一迭代](interpolate.md#结论)。

特别地，用[记录熵与小场磁化](../anisotropy/modulus.md)可取任意 $\theta<1/30$。故**每个 $N\ge32$ 在任一零磁化温度，普通自由居中立方盒沿全部整数半边长在原点局部收敛到唯一平移不变 Gibbs 态**。有界长宽比的居中长方体也成立。因为 $m\ge16$ 时可以取 $\nu>1$，故[由增压回到柱端](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)和[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)适用。这仍未解决任意 Gibbs 态。

## 半径平方的单纯形

取偶周期长方图，体积 $V$。每点读出各平面半径平方
$$
           x_{ik}=r_{ik}^2,\qquad k=1,\ldots,m ,
$$
若 $N$ 奇，再读末轴有符号的 $Z_i$。省去末轴时下文的 $Z_i$ 固定为零。给定 $Z$，单点先验是在 $\sum_k x_{ik}=1-Z_i^2$ 上的均匀单纯形，$x_{ik}\ge0$。先验记作 $\sigma$，零偏移的真实记录律为
$$
 \begin{aligned}
    d\mu&=\frac{e^G\,d\sigma}{\sigma e^G},&
    G(x,Z)&=\sum_{k=1}^m F(x_{\cdot k})+
                 \beta\sum_{i\sim l} Z_i Z_l .
 \end{aligned}
$$
这里 $F(v)$ 表示键强为 $J_{il}=\beta\sqrt{v_i v_l}$ 的零场 XY 对数配分。任意有界的非负表上有
$$
                  |F(v)-F(w)|\le C\sum_i|v_i-w_i|.                  \tag{2}
$$
确实给定其余角后，点 $i$ 的角积分为 $\int e^{\sqrt{v_i}H\cdot e_\varphi}\,d\varphi/(2\pi)$，$H$ 一致有界。该对数关于 $\sqrt{v_i}$ 的导数在零点消失且二阶导数一致有界。平均回其余角，对 $v_i$ 的一阶导数也一致有界。

令 $a(v,t)$ 为这张条件 XY 图只在时间边加常偏移 $-\mathrm i t$ 的对数配分增量。跟[条件角比较](board.md#两种条件增压)一样，
$$
       0\le a(v,t)\le C V t^2,\qquad a(v,2t)\ge4a(v,t)
                           \quad(0<t\le1).
$$
还要用到 $a(v,t)$ 对每个 $v_i$ 不减。合并偏移图和无偏移图的两套守恒箭头，给定带编号无向副本 $B$，按[共同无向图](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)写两种定向 $\xi,\zeta$。第一套箭头由两种定向一致的副本给出，第二套由相反的给出。第一套的净读数是两次定向净读数之和的一半。故偏移后给定 $B$，两次定向仍独立同律，各自按一半偏移加权。因此
$$
      \partial_{\log J_e} a
        =\mathbb E\sum_{c\in B:\ e(c)=e}\xi_c\zeta_c
        =\mathbb E\sum_{c\in B:\ e(c)=e}
                            \mathbb E(\xi_c\mid B)^2\ge0 .
$$
零耦合由连续性处理。

## 两个不同平面的倾斜

定义
$$
       P(t)=V^{-1}\log\mu e^{a(x_{\cdot k},t)},\qquad
       d\lambda_k=e^{a(x_{\cdot k},t)-VP(t)}d\mu,\qquad
       D_t=D(\lambda_k\Vert\mu).
$$
$P(t)$ 和 $D_t$ 与 $k$ 无关，且 $D_t\le C V t^2$。对任意 $k\ne l$，两份 $\lambda_k,\lambda_l$ 的 $Z$ 律相同，记为 $\gamma$。两份律可耦合使 $Z$、所有其它平面及两平面的逐点半径平方和均相同，并有
$$
         x^k_{ik}\ge x^l_{ik},\qquad
         x^k_{il}\le x^l_{il}\qquad(\text{所有 }i).
$$
上标表示使用哪份倾斜。确实，先按交换对称性读取那些相同的数据，设平方和为 $d_i$。平面 $k$ 的表 $v$ 在 $\mu$ 下的条件密度正比于
$$
                    \exp[F(v)+F(d-v)]\qquad (0\le v_i\le d_i).
$$
这是 FKG 律，因 XY 的角二点和两条角键的协方差均非负，故 $\log$ 密度的异点混合导数非负。乘上 $e^{a(v,t)}$ 增大它，乘上 $e^{a(d-v,t)}$ 减小它，均按随机序。也可按固定顺序逐点用同一个分位数，前缀有序时基准条件律按 FKG 格条件有序，再分别作这两个方向的倾斜即可。

以同一 $Z$ 下 $\sum_{ik}|x_{ik}-x'_{ik}|$ 的最小期望记为 $W_1$，对 $Z$ 用 $\gamma$ 平均。于是
$$
       W_1(\lambda_k,\lambda_l)
          =2\,\lambda_k\sum_i (x_{ik}-x_{il})=:V A_t .             \tag{3}
$$
有序耦合达到右端，任意耦合按两个分量各自的一阶差得到同一下界。右端与不同的 $k,l$ 选择无关。

## 易轴压强控制这份距离

在 $\lambda_k$ 下用原零场角条件核补全自旋。所得真实概率对 $\mu$ 所在的零场全自旋律的熵仍为 $D_t$，并在平面 $k$ 及其整个正交补内各自旋转不变，因为倾斜因子只读 $x_{\cdot k}$。取平面 $k$ 内第一轴 $X$，由单点平方和，
$$
      A_t=\frac{4N}{N-2}
                 \left(V^{-1}\lambda_k\sum_i X_i^2-\frac1N\right).
$$
记 $P_{\rm ax}(s)$ 为齐次 $s X_i^2$ 的体压强增量减 $s/N$。熵变分和[易轴压强 (4)](../anisotropy/pressure.md#两个接触方向)给出
$$
       \limsup_V A_t\le\frac{C_N}s
                 [C t^2+P_{\rm ax}(s)]\le C(t^2/s+s^{2\alpha/(1-\alpha)}).
$$
先令所有周期长度趋于无穷，实轴二次场的体压强与形状无关。取 $s=t^{2(1-\alpha)/(1+\alpha)}$ 即有
$$
                       \limsup_V A_t\le C t^{4\theta}.               \tag{4}
$$
这里显式控制两份倾斜之间的距离，不要求任一份倾斜与原零场律的全表距离满足同一界。

## 有熵上界的一次输运中点

在一个固定紧单纯形的乘积上，以 $\sigma_0$ 表示仿射包中的均匀概率。给两份对 $\sigma_0$ 有限熵的律 $\rho,\rho'$，对代价 $\sum_{ik}|x_{ik}-x'_{ik}|$，存在一份最优耦合使直线中点 $w=(x+x')/2$ 的律 $\chi$ 满足
$$
             D(\chi\Vert\sigma_0)
              \le [D(\rho\Vert\sigma_0)+D(\rho'\Vert\sigma_0)]/2 .   \tag{5}
$$
以下说明一次代价的用法。在仿射包的差向量空间上用
$$
         c_\delta(z)=\sum_{ik}\sqrt{z_{ik}^2+\delta^2}+\delta |z|^2 ,
                    \qquad \delta>0 .
$$
它和凸共轭都二次连续可微，严格凸。对这份代价的最优映射 $T$，由 [Cordero-Erausquin，命题 4.7、定理 4.8](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/ccctransport.pdf#page=5)，有几乎处处的 Jacobian 公式，映射微分在 Aleksandrov 意义下具有非负实特征值。中点律有密度，见[同文定理 5.2](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/ccctransport.pdf#page=8)。

对中点映射 $S=(I+T)/2$ 要改用代价 $c_\delta(2z)/2$。它对于从首端到中点律的该代价最优，因为若能下降，按中点条件核补上原末端，用凸性即可下降原代价。也可在最优对偶势上直接看出，若 $\phi(x)+\psi(x')\le c_\delta(x-x')$，则
$$
   \phi(x)+\sup_{x'}\{\psi(x')-c_\delta(2w-2x')/2\}
                        \le c_\delta(2x-2w)/2 .
$$
在最优对和真实中点上等号成立。故仍可用同一个首端势，微分正是 $(I+dT)/2$。由实非负特征值，
$\log\det dS\ge\frac12\log\det dT$。两次使用 Jacobian 公式，即得 (5) 对这份耦合成立。最后令 $\delta\downarrow0$，代价在紧集上一致收敛，耦合取弱极限，熵用下半连续性，得到 (5)。

现在对每个给定的 $Z$ 作上述构造。这里各 $|Z_i|<1$ 几乎处处成立。平滑代价时最优计划唯一，故可测地依赖两份边缘，事实上边缘都在同一紧空间中且计划在弱极限下仍最优。也可先把平滑代价的条件计划按 $\gamma$ 积分，最后在含 $Z$ 的紧空间取子列。所得总费用是同 $Z$ 下的最小值，因平滑误差在全空间上一致。熵界对共同参考律 $\gamma(dZ)\sigma(dx\mid Z)$ 成立。若要换回 $\sigma$，两侧同加 $D(\gamma\Vert\sigma_Z)$ 即可。

用 (2)，在 $Z$ 相同的情况下有 $|G(x,Z)-G(x',Z)|\le C\sum_{ik}|x_{ik}-x'_{ik}|$。故 (5) 中改用 $\mu$ 作参考，右端只要增加 $C W_1(\rho,\rho')$。先对 $\lambda_1,\lambda_2$ 取中点，再与 $\lambda_3$ 取中点，直至 $\lambda_m$。每个中点与 $\lambda_1$ 的距离至多 $C_m V A_t$，由 (3)、三角不等式和中点与任一端的费用至多原来一半得到。逐步按条件核粘合，最终有 $x^k\sim\lambda_k$ 和共同的 $w\sim\chi$，使
$$
 \boxed{\quad
     w_{ik}\ge 2^{1-m} x^k_{ik},\qquad
     \mathbb E\sum_{i,l}|w_{il}-x^k_{il}|\le C_m V A_t,\qquad
     D(\chi\Vert\mu)\le D_t+C_m V A_t .
       \quad}                                                       \tag{6}
$$
所有表仍有相同的 $Z$。

## 角配分的交换

固定第 $k$ 个平面，简写 $x=x^k_{\cdot k},\ v=w_{\cdot k}$，$q=p/(p-1)$。给 $b_i=x_i^q v_i^{1-q}$，共同为零处取零。由 (6)，$b_i$ 一致有界且 $|b_i-x_i|\le C_{p,m}|v_i-x_i|$，因为 $(x,v)\mapsto x^q v^{1-q}$ 在 $v\ge2^{1-m}x$ 上为 Lipschitz。给 XY 图的每点作守恒箭头展开，半径平方按每点的入箭头数取幂，余因子与表无关。故在上述 $u=2^j p t$ 下，
$$
 \begin{aligned}
     4^j a(x,t)
          &\le a(x,2^j t)\\
          &\le \frac1p a(v,u)+\frac1p F(v)+\frac1q F(b)-F(x)\\
          &\le \frac1p a(v,u)+C_{p,m}\sum_i|v_i-x_i|.
 \end{aligned}
$$
第二步是 Hölder，第三步是 (2)。取耦合平均，按 (6) 对平面求和。利用
$\lambda_k a(x^k_{\cdot k},t)=V P(t)+D_t$，得到
$$
 \begin{aligned}
   m4^j[VP(t)+D_t]
       &\le p^{-1}\chi\sum_k a(w_{\cdot k},u)+C_{p,m}V A_t\\
       &\le p^{-1}\left[\log\mu e^{\sum_k a(x_{\cdot k},u)}+D_t\right]
                                                        +C'_{p,m}V A_t .
 \end{aligned}
$$
左端的熵项足以吸收右端的熵项。先送时间长度再送横截面边长，$P(t)\to g(t)$，而右端对数除以 $V$ 由[正交平面总荷](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)趋于 $g(u)$。用 (4) 并除以 $m4^j t^2/2$ 即得 (1)。

特别地，上述证明在撤掉 (4) 后原样给出 (1) 的右端误差为 $C_{p,m}\limsup A_t/u^2$。因此后续可以只改进单平面偏移诱导的各向异性，或保留 (6) 后对交换角配分所付费用中的抵消。这里的 $A_t$ 也可由带偏移的配对圈中各点属于两种颜色的访问次数差读出，见[有绕数的圈长](winding.md#绕圈的总长度)的类似边读数。

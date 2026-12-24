# 单窗接入质量不超过直返一访单位的常数倍

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)，假设 W。先送偶周期热力学极限。采用[共用单位](joint.md)的记号，内外二进尺度 $r\ll s$，$a s\le |w|_\infty\le A' s$。先在 $[r,s]$ 上假定[极大内盒](extreme.md)所用的一致条件。每一列中间二进尺度 $l$ 是相同常数、相同指数 $1<\rho<3/2$ 的向内二荷纪录，按 $g_l$ 定标的磁核为牛顿核，且 $l g_l/(s g_s)\to1$。允许 $sg_s\to0$ 和 $(b_s/g_s)/(b_r/g_r)\to0$。写 $\zeta=s^1+\mathrm i s^2$，$\alpha=1/\sqrt2$。

## 结论

取任意固定非零非负光滑紧支内磁窗 $f$，格点按 $r^{-3}g_r^{-1/2}$ 定标。有
$$
  \boxed{\qquad
       h_*=\langle\bar\zeta_w^2\zeta_f^2\rangle
                    \lesssim_f a_*=\frac{b_s^2}{b_r}.
          \qquad}                                                  \tag{1}
$$
因而在这些尺度上，[共用单位的实指数和逐腿界 (1)](joint.md#结论)可用 $a_*$ 作分母。反向界见末节，尚未给出比值的极限。

反设有一列 $h_*/a_*\to\infty$，按[改选内盒](extreme.md#在一座使比值最大的内盒上工作)取 $r$，仍记 $h=h_*$。在这个尺度上，外点的两根腿若直接接回，凡带至少一次时间标记的读数均可略去。若各接一枚普通内磁腿，则[平面有序式 (1)](ordered.md#结论)成立。下面说明这两项不能同时成立。

## 固定三枚二荷

在任意三个互离的定标小盒中各选格点 $x,y,z$，用格点计数测度乘 $r^{-9}$。定标后的连续位置记为 $\xi,\eta,\theta$，写
$$
    A=G(\xi-\eta),\quad B=G(\xi-\theta),\quad G(\xi)=|\xi|^{-1},
    \qquad P=G*p,\quad Q=G*q ,
$$
其中 $p,q$ 都是普通内磁窗，$m(p)=\int p$。设
$$
 \begin{aligned}
    S&=\zeta_x^2\bar\zeta_y^2\bar\zeta_z^2/(\alpha b_r)^3,
          \qquad W=V(w,0)/\sqrt{g_r},\\
    L_r(q)&=\langle\zeta_w S\zeta_q\rangle/W,\\
    H_r(p,q)&=\langle\zeta_w^2 S\bar\zeta_p\zeta_q\rangle/h,
            \qquad K_r=\langle\zeta_w^2 S\rangle/h .
 \end{aligned}
$$
由[单弱界](remote.md#结论)和[双弱界](joint.md#结论)，这些读数及各自再加固定枚普通磁窗的读数在分离区域一致有界。由[无直返标记矩](extreme.md#两种路径质量)，$K_r\to0$ 于位置 $L^1$。确实 $K_r$ 非负，位置按固定非负光滑包络积分后，所有项的两枚外腿都直接接回，并且至少经过一次时间标记。

### 单外腿的一次式

有位置强收敛
$$
 \boxed{\qquad
     L_r(q)\longrightarrow
           L(q)=4[(B^2+2AB)Q(\eta)+(A^2+2AB)Q(\theta)]
                   \qquad\text{于 }L^1 .
       \qquad}                                                       \tag{2}
$$
这里的强收敛用于同位置上两个乘积。取包含三个小盒和磁窗的较大盒。给 $S$ 乘任意格点位置权 $|\psi(x,y,z)|\le1$ 并求和，再乘 $\zeta_q$，所得读数有一致二阶范数。事实上展开平方，按平面源的非负系数把每份位置权换成光滑正包络乘积并用大母窗盖住 $q$，由[局部真二荷矩](charge.md)与磁窗矩界即可。故[真实单弱预测 (1)](../arrival/flux.md#两个远端可分别取真实预测)允许按位置的绝对误差积分，先把 $\zeta_w/W$ 换成盒内平滑磁窗 $\zeta_{k_j}$，$G*k_j$ 逼近在内盒上等于一的平衡势。

对每个固定 $j$，由[磁链分离式](../tensor/apply.md#结论)和[普通窗积分](../offdiagonal/window.md)，该平面表在分离位置一致趋于真二荷换成 $\alpha$ 倍磁 Wick 平方的值。$G*k_j$ 在三个小盒上趋于一于局部 $L^1$，由 Dirichlet 范数逼近和三维 Sobolev 不等式即可。算出 $Q(\eta)$ 项时，若预测端也接 $\eta$，则另两根腿在 $\xi,\theta$ 之间，有四种配法；若预测端接 $\theta$，则另两根腿从 $\xi$ 分到 $\eta,\theta$，有八种配法。$Q(\theta)$ 项相同。这就得到 (2)。

### 双外腿的交叉项

若 $m(p)=0$，有位置弱星收敛
$$
 \boxed{\qquad
      H_r(p,q)\ \overset{*}{\rightharpoonup}\
              H(p,q)=8P(\xi)[B Q(\eta)+A Q(\theta)] .
       \qquad}                                                       \tag{3}
$$
只须先对三份互离的光滑位置窗求积分。按[平面有序式 (1)](ordered.md#结论)，取 $v_+$ 在第一份窗、$v_-$ 在另两份窗，各带一个单独参数，求三线性系数。要在该页右端先乘回 $Z_T$，再除以 $\alpha^3$。在 $B_T(e_-p)$ 的零阶项为 $m(p)=0$，首个非零项须经过两枚标记。在 $B_T(e_+q)$ 的零阶项也为零，首项须经过一枚负标记。因此真空配分只取常数。若 $q$ 所在的臂经过 $y$，则 $p$ 臂从外点起依次经过 $z,x$，得 $(2\alpha)^3 B P(\xi) Q(\eta)$。另一种分配给 $(2\alpha)^3 A P(\xi)Q(\theta)$。这就得到 (3)。位置分离的一致上界让乘积测试延至全部可积测试。

## 稳定性强迫两行成比例

固定两枚非零非负光滑窗 $q_1,q_2$，先取 $p$ 非负。在每组格点位置，对以下各可选标号取多仿截断，
$$
 \frac1{\varepsilon W}
 \left\langle
   \zeta_w S
       \left(1+\frac{W}{\varepsilon h}d\,\zeta_w\right)
       (1+\varepsilon t\bar\zeta_p)
       (1+\varepsilon s_1\zeta_{q_1})
       (1+\varepsilon s_2\zeta_{q_2})
 \right\rangle ,
                \qquad \varepsilon>0 .
$$
原式已经按截断的形式写出。由[固定标号微分和多仿截断](charge.md#任意标号同时换表)，它对 $d,t,s_1,s_2$ 开右半平面稳定。按总荷恰为
$$
      \sum_i s_i L_r(q_i)
           + d\left[\frac{K_r}{\varepsilon^2}
                     + t\sum_i s_i H_r(p,q_i)\right]
           + \varepsilon^2 t s_1s_2 R_r ,
$$
其中 $R_r=\langle\zeta_w S\bar\zeta_p\zeta_{q_1}\zeta_{q_2}\rangle/W$ 在分离位置一致有界。

沿任意位置列使 (2) 的误差和 $K_r$ 均趋零，再取 $H_r(p,q_i),R_r$ 和定标位置的聚点。先固定 $\varepsilon$ 取该极限，再送 $\varepsilon\downarrow0$，得到稳定式
$$
             s_1 L(q_1)+s_2 L(q_2)+dt(s_1 H_1+s_2 H_2),
$$
其中 $H_i$ 是当前位置列的聚点，还没有用 (3)。因为 $L(q_i)>0$，关于 $d$ 的一次系数除以常数项的实部非负。允许 $t$ 在开右半平面中任取，故
$$
                 \frac{s_1 H_1+s_2 H_2}{s_1 L(q_1)+s_2 L(q_2)}
$$
只能取非负实值。它是全纯函数，只能是常数。于是 $L(q_1)H_2=L(q_2)H_1$。由 (2) 和 $K_r\to0$ 的位置强收敛，以及各项的一致上界，反选位置即得
$$
          L(q_1)H_r(p,q_2)-L(q_2)H_r(p,q_1)\longrightarrow0
                                          \qquad\text{于 }L^1 .
                                                                    \tag{4}
$$
这是线性于 $p$ 的式子，因而可对任意带号光滑 $p$ 使用，特别可取 $m(p)=0$。

## 与磁势的冲突

由 (3)–(4)，对每组这样的窗，在三处互离时按连续性必有
$$
    0=L(q_1)H(p,q_2)-L(q_2)H(p,q_1)
       =32P(\xi) AB(A-B)
               [Q_1(\eta)Q_2(\theta)-Q_2(\eta)Q_1(\theta)] .
$$
取 $\xi=0,\ \eta=e_1,\ \theta=2e_1$，则 $A\ne B$。取 $p$ 为在原点附近与远处的两份同形概率窗之差，$P(0)>0$。分别在 $\eta,\theta$ 附近取小的非负概率窗 $q_1,q_2$，自身势可任意大，另一处的势有界，方括号严格正。矛盾。这证明 (1)。

## 反向界只需两端

事实上还可取得
$$
                \boxed{\qquad h_*\gtrsim_f b_s^2/b_r .\qquad}       \tag{5}
$$
在这里仅要求两端各为可积牛顿纪录且 $s g_s/(r g_r)\to1$，无需其间的条件。还可将 $h_*$ 换成对任意固定光滑非负非零窗的响应。

反设有一列 $h_*=o(a_*)$，$a_*=b_s^2/b_r$。此时[共用单位](joint.md)为 $M\sim a_*$。在任意内紧盒上，所有固定光滑内磁窗的两接入桥质量相对于 $a_*$ 都趋零。为说明这一点，原窗 $f$ 在一座球上有正底。用[共用单位 (2)](joint.md#内盒三点的统一上界)，其平移误差 $(r/s)J=o(a_*)$。所以
$$
     \langle \bar\zeta_w^2\zeta_x\zeta_y\rangle=o(g_r a_*)
$$
对所用紧盒内的 $x,y$ 一致。特别，对任意光滑普通端积分后的两接入表，即使再读任意固定次的紧支时间和余图磁矩，其贡献也为 $o(a_*)$。确实这些高矩在 $M$ 单位有界，故用 Hölder 即可。

改用[有限图四项式](linear.md#有限图上的四个系数)的 $a=\bar\zeta_w,\ b=\zeta_x,\ P=\zeta_p,\ Q=\bar\zeta_q$ 和 $A,A',B,B',C,D,K$。取 $p,q$ 非负光滑，写
$$
           \widehat A=A/(W\sqrt{g_r}),\quad
           \widehat A'=A'/(W\sqrt{g_r}),\quad
           \widehat C=C/(b_r a_*),\quad
           \widehat K=K/(b_r a_*).
$$
$B,B'=O(W b_r)$，$D=o(a_*\sqrt{g_r})$，$\widehat A',\widehat C=O(1)$。且 $\widehat A\to1$，$\widehat K\to K_*>0$ 在内盒一致，外点 $w/s$ 可先取收敛的子列。$K_*$ 是外尺度牛顿二荷的分离值。由单弱普通四点，
$$
                   \widehat A'
                         \to G(p,q)+m(p)(G*q)(\xi)
$$
在位置 $L^1$ 中成立，$G(p,q)=\int p(G*q)$。可用[上面的真实盒预测](#单外腿的一次式)对 $x$ 作有界权积分，再用普通磁四点的分离极限和近点可积性；也可用[有限磁阶的第一项](linear.md#仍只用一对自由标号)。

按[有限图四项式](linear.md#有限图上的四个系数)中判别式以前的全实轴不等式，任意实 $l$ 均有
$$
           (\widehat A-l\widehat A')
                     (\widehat K-l\widehat C)\ge-o_l(1).
$$
故 $\widehat C\to K_*[G(p,q)+m(p)(G*q)(\xi)]$ 于位置 $L^1$。事实上在 $\widehat A'$ 已收敛的位置列抽取 $\widehat C$ 聚点，两实一次式乘积在全实轴非负且常数项均正，故二者斜率与常数项的比相同。

可是 $\widehat C$ 对任何固定光滑位置窗积分后的极限对 $p,q$ 必须对称。两外腿各接一枚普通腿时的项已经消失。若两外腿彼此直接接回，必须经过 $x$ 的真二荷切口，余下 $P,Q$ 在余图只读一次普通二点，逐图对称。选择 $p,q$ 均为质量一且在所问小盒上磁势不同，就给出矛盾。这证明 (5)。

## 两个端点已足以保证中间尺度的条件

(1) 所用的整段条件也可由 (5) 的两端条件推出。取两端为二进，写 $A_l=l g_l$，令 $F(l)$ 为[横向零动量差分](../arrival/flux.md#横向零动量的差分)的单轴元素。该差分不增，两端均有 $F(l)/A_l\to2\pi$，故
$$
          \sup_{r\le l\le s}|F(l)/A_r-2\pi|\to0 .                 \tag{6}
$$
考虑其间任意一列二进尺度 $l$，只要它已经满足与内端相同常数及指数的向内二荷纪录，[磁链](../tensor/apply.md#结论)即给按 $g_l$ 定标的普通两点分离核是正 Yukawa 混合
$$
                G_*(z)=\frac1{|z|}
                             \int_{[0,\infty)}e^{-m|z|}\,d\sigma(m),
          \qquad G_*(e_1)=1 .
$$
可先取任意具有此极限的进一步子列。若 $l=s$ 则已知是牛顿核，否则 $2l\le s$。对 $t=1,2$，由同一差分的横尾估计得到
$$
      F(tl)/A_l\longrightarrow
                        2\pi\int\int_1^2 e^{-m t a}\,da\,d\sigma(m).
$$
确实在 $|y|\le Mtl$ 内用分离核，在横尾用该文的 $O(A_l/M)$。横尾只用 $Lg_L\lesssim A_l$ 于 $L\ge l$，由[尺度比较](../../continuity/prediction.md#逐点的尺度比较)成立。对每份 Yukawa 核用柱坐标求两层差的积分，得到所写公式。两极限有限且严格正。(6) 使二者相等，故 $\sigma$ 支于零，$G_*$ 为牛顿核，且 $A_l/A_r\to1$。

现在从 $r$ 起逐次倍增。若纪录第一次在 $2l\le s$ 失败，则 $l$ 满足原纪录，刚才已证沿任何这种列其普通核为牛顿核。由[二荷余核消失](../plateau/selector.md#推导的两侧)，$b_{2l}/b_l\to1/2$。因此最终 $2^\rho b_{2l}>b_l$，$l$ 以内的原纪录继续成立于 $2l$。对 $l<j\le2l$ 还须控制非二进 $j$。分离核在 $[1,2]$ 上的一致极限给
$$
       \sup_{l\le j\le2l}(j/(2l))^\rho b_j/b_{2l}
                                   \le1+o(1).
$$
开始即把纪录常数固定放宽至至少二，并在整个归纳中用这同一个常数。这就排除了首次失败。因此所有中间二进尺度满足共同纪录，也已具备一致牛顿核与振幅条件。结合 (1)、(5)，在只给两个二进可积牛顿端点及 $A_s/A_r\to1$ 时也有 $h_*\asymp b_s^2/b_r$。

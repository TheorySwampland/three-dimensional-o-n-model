# 高根处扣掉完整桥后的倒响应比

**研究推导，待复核。** [完整辅助桥比较](../largefield/ratio.md)已得额外首根和活动响应按同一个比例改变。本页看这个比例的倒数。在极限中，它随整条辅助桥逐条揭晓是次鞅，条件均值每次最多增加第一份图的上冲。下界要点是对强场二点先减掉共同的高斯项，再对非负平方取极限，否则会碰到未加兼容权的奇异部分。

## 一条辅助桥

有限图列，固定整数 $N\ge2$，零场铁磁球面，实轴用 $X=\sqrt2s^1$，各腿含实际半径。初图 $V_0(f,f)=1$，$1-\langle X_f^4\rangle_0/3\to0$。先看一条主桥 $w\to f$，$w,f\ge0$，$V_0(w,f)>0$ 任意弱，除以此量后的概率记作 $\mathbb P_0$。按[比值律](../largefield/ratio.md#图与停法)在真实前缀停下，报告 $\omega$ 只看已走资料及独立随机数，停法不看辅助桥。只计成功且主桥未完，记 $q$ 为当前图，$i$ 为活动点，$p$ 为主桥末图。记
$$
   W=V_q(i,f),\qquad
   a=(V_q(f,f)-1)_+,\qquad
   \ell(g)=V_q(i,g)/W,\qquad
   G(h,g)=\mathbb E_0[V_p(h,g)\mid\omega].
$$
条件期望对全部已读资料取。$h,g$ 可为看过前缀以后选择的 $[0,f]$ 内任意两枚格点窗。

从 $q$ 开一条辅助桥 $\gamma:h\to g$，扣完它后用撇号标各量，置
$$
     Z=\frac{V_{q'}(i,f)}{V_q(i,f)},\qquad Y=\frac1Z,\qquad
   dU=d\mu_{hg}^{q}(\gamma),\qquad dC=Z\,dU .
$$
$U$ 不再续主桥，$C$ 将主桥余段放到最后读。两者都不另归一，$\|C\|=G(h,g)$。用初始主桥的报告边缘乘以 $C$，得真实共表边缘。可先对两端都是 $f$ 的辅助桥记下终点比，再乘相应的两个比值获得 $C$；若测试取决于报告，这只是一个可测的终端权。

在 $\mathbb P_0$ 的报告及按其加权的共表测度中取联合聚点，保留 $G,\ell,a$ 在所需窗上的值、给报告的任意固定紧度量读数以及共表中的 $Y$。以下在同一聚点读这些量，$C$ 仍指相对报告的条件测度，$0<Y<\infty$ 几乎处处，由[比值律 (1)](../largefield/ratio.md#图与停法)。$C$ 的总质量仍为 $G(h,g)$，因该条件均值按[末图磁矩](../unmarked/extra/weak.md#同窗磁矩)有统一的高阶矩。置
$$
                         D=a\ell(h)\ell(g).
$$
则在几乎每份成功报告上，对每个 $x>0$，
$$
 \boxed{\begin{aligned}
    \int\frac{dC}{Y+x}
          &\le\frac{G(h,g)}{1+x}+\frac{D}{x(1+x)^2},\\
       G(h,g)&\le\int Y\,dC\le G(h,g)+D,\\
    \int\frac{(Y-1)^2}{Y+x}\,dC
          &\le D(1+1/x).
 \end{aligned}}                                                      \tag{1}
$$
在 $a=0$ 时 $Y=1$，无需以下证明。第二行的积分在取限以后算。取限前，对全连通正半径图，$\int Y\,dC=\|U\|$，其极限恰为 $G(h,g)+D$，但不能直接将此等式传给无界函数 $Y$。

## 共表上的带场极限

先假设 $h\ge c f$，$c>0$。对固定 $s>0$ 取 $t=\sqrt{2s}$，在当前图以 $t h$ 作同轴实场。记
$$
 \begin{gathered}
      P_s=\langle e^{t X_h}\rangle_q,\quad
      K_s=\partial_s\log P_s,\quad
      K_s(g)=\frac{\langle X_g e^{t X_h}\rangle_q}{tP_s},
      \qquad R_s=P'_s/P_s ,\\
        b=a\ell(h)^2,\qquad B=G(h,h),\qquad u=1+b s .
 \end{gathered}
$$
撇号一直指换图，变化率写 $\partial_s$。由转动 $K_s(g)$ 是另一轴的 $h,g$ 二点，$K_s=K_s(h)$。
不带撇的一组在主桥报告中可取
$$
 \begin{aligned}
       P_s&\longrightarrow e^{Bs}u,\qquad
       K_s\longrightarrow B+b/u,\\
       K_s(g)&\longrightarrow G(h,g)+D/u,\qquad
       \partial_s K_s(g)\longrightarrow-bD/u^2 .
 \end{aligned}                                                       \tag{2}
$$
事实上对 $l=h+\lambda g$、$0\le\lambda\le1$，按[辅助角 (1)–(3)](phase.md#一次变终窗及一侧荷源)，$P_s$ 换 $h$ 为 $l$ 即得
$$
    \langle e^{t X_l}\rangle_q
       =e^{s G(l,l)}\{1+s a\ell(l)^2\}+o_{\Pr}(1).
$$
因为 $\mathbb E_0[d_p(f)\mid\omega]\to0$，当前 $V_q(f,f)$ 有界于概率意义；换终窗的密度有界，末图条件方差趋零，而 $V_q(f,f)-G(f,f)=a+o_{\Pr}(1)$。固定有界 $t,\lambda$ 的复邻域可用正磁矩系数，放大到 $f$ 的固定倍数及同窗根乘积控制。故可在选定聚点以后对 $\lambda$ 及 $s$ 求导，$\partial_\lambda\log P_s|_{\lambda=0}=2sK_s(g)$，得到 (2)。形式上先在稠密可数实参数处加入所需读数，再由紧集正规性取导数。对任意停法这给依概率小量。

在共表 $C$ 下，
$$
        P'_s\longrightarrow e^{Bs}(1+b s/Y),\qquad
        K'_s\longrightarrow B+\frac b{Y+b s} .                     \tag{3}
$$
由[允许前缀选择子窗](../largefield/ratio.md#允许前缀选择子窗)，$h$ 的条件末图方差预测不变，$\ell'(h)=\ell(h)$，$a'=a/Y$，均在聚点中。所引论证用 $f$ 到 $2f$ 间的窗，按固定倍数缩放或将换窗密度界改成 $1/c$ 即可。其条件末图误差先在辅助端都是 $f$ 时成立，乘终点比后仍成立。这给 (3)，并没有在未加权的 $U$ 上作同一假设。

## 反向实场

在每张有限图上，用[一根弱腿的两场亲和度](../arrival/linear.md#一根弱腿的两场亲和度)最后的带场行式，主场方向及探针都用 $h$，起腿用 $g$，不另除桥质量，得
$$
            \int R_s(K'_s-K_s)^2\,dU
                                      \le-\partial_s K_s(g)/s .
                                                                    \tag{4}
$$
同时标出一条接场的磁腿，有
$$
      \int R_s\,dU=K_s(g),\qquad
      \int R_s(K'_s-K_s)\,dU=\partial_s K_s(g).
$$
第二式是对第一式求导。于是
$$
 \int R_s(K'_s-B)^2\,dU
    \le -\partial_s K_s(g)/s
       +2(K_s-B)\partial_s K_s(g)+(K_s-B)^2 K_s(g).
                                                                    \tag{5}
$$
在左侧先只留 $Z>0$，用 $Y\,dC$ 代替 $dU$。按 (2)–(3)，在 $b>0$ 上得
$$
     \frac{b^2}{u}\int\frac{dC}{Y+b s}
         \le\frac{b^2G(h,g)}{u^2}
                            +\frac{bD}{s u^3}.                       \tag{6}
$$
这里左侧来自 $Y R_s\to(Y+b s)/u$。为在条件测度中使用 (6)，可在 (5) 乘非负连续报告测试，把右侧也作报告，并先用连续截断将它限制在有界集。左侧按非负量取下极限。右侧在 (2) 中的极限有限，故可放开截断并得到对几乎每份报告的式子。选可数个稠密的 $s>0$ 后用连续性即可取 $x=b s$，这给 (1) 首行。

在 $b>0$ 上，同样由
$$
         \int Y\,dC\le V_q(h,g)\longrightarrow G(h,g)+D
$$
得第二行上界。首行等价于
$$
            \int (Y-1)\frac{x}{Y+x}\,dC\ge -\frac{D}{1+x}.
$$
送 $x\uparrow\infty$ 得下界，最后一行按
$(Y-1)^2/(Y+x)=Y-(2+x)+(1+x)^2/(Y+x)$ 得到。

若 $h$ 没有正底，把 $h$ 换成 $h+\epsilon f$，允许用 $2f$ 放大，$\epsilon\downarrow0$。桥端的权对 $h$ 线性，$Y$ 与辅助端窗的选择无关。可在辅助端全是 $f$ 的聚点里一同保留终点权的极限和 $G,\ell$ 的相应读数。因此得到 (1) 的一般形式。

## 逐条揭晓的次鞅

回到每条辅助桥两端都取 $f$ 的情形。任从 $j=0$ 开始按编号给出完整辅助桥。令
$$
    q^{(j)}=q-\sum_{l=1}^j T^{\gamma_l},\qquad
       Y_j=\frac W{V_{q^{(j)}}(i,f)},\qquad
       a_j=(V_{q^{(j)}}(f,f)-1)_+ .
$$
取聚点时可给每个 $j$ 另记任意可数个仅依赖主桥前缀与前 $j$ 条辅助桥的紧度量读数。令 $\mathcal G_j$ 包含这些极限及此前各层的相应读数，含 $Y_j,a_j$。按所选成功报告边缘配共表条件概率，有
$$
 \boxed{\begin{aligned}
      &Y_0=1,\qquad a_j=a/Y_j,\qquad 0<Y_j<\infty,\\
      &0\le\mathbb E[Y_{j+1}\mid\mathcal G_j]-Y_j\le a,\\
      &\mathbb E\left[\frac1{Y_{j+1}+x}\ \biggm|\ \mathcal G_j\right]
             \le\frac1{Y_j+x}+\frac{aY_j}{x(Y_j+x)^2},\\
      &\mathbb E\left[\frac{(Y_{j+1}-Y_j)^2}{Y_{j+1}+x}
                              \ \biggm|\ \mathcal G_j\right]
                         \le a(1+Y_j/x)\qquad(x>0).
 \end{aligned}}                                                      \tag{7}
$$
尤其在 $\{a>0\}$，$1/a_j$ 是次鞅，条件均值一步最多上升一。讨论其可积性时先限 $a\ge\delta>0$。

第一行来自[一批完整桥的比值](../largefield/ratio.md#一批辅助桥)。为证其余，条件于已知的前 $j$ 条辅助桥，主桥与第 $j+1$ 条符合本页的一条情形。这里用给出前 $j$ 条辅助桥以后的图作初图。该图的 $f$ 方差趋一、亏损趋零，主桥停法仍合法，论证见[全段变差的多桥传递](interval.md#多条辅助桥)。以上归一条件可在给出的资料里把 $f$ 再按实际方差规范，缩放趋一。于是 (1) 中取 $h=g=f$，极限 $G(f,f)=1$，$D=a_j$，以 $Y_{j+1}/Y_j$ 代 $Y$，以 $x/Y_j$ 代 $x$。整理即得 (7)，所有非负项先截断，逐步由第二行得 $\mathbb E[Y_j\mid\mathcal G_0]\le1+j a$。若把同一断言放在更多条辅助桥的试验下，只给先前各条的全程末图乘一个固定阶的同窗矩，它在一次均值趋一，故相应边缘的极限一致。可对每个固定总数先取限，再作可数对角选择，不在有限图上要求辅助数随序列增长。

一项直接的极大界是
$$
       \Pr\{\min_{0\le j\le k}a_j\le r\mid\mathcal G_0\}
                  \le r(1/a+k)\qquad(a>0,\ r>0).
$$
确实在聚点下 $a_j=a/Y_j$，对非负次鞅用弱一阶极大不等式即可。这里没有证明倒响应比的漂移达到上界或趋零。

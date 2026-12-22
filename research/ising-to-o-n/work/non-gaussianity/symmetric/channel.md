# 独立加上一条桥很难被发现，共同余图需要多少信息

**研究推导，待复核。** 先给一个对任意确定权都成立的指数矩，再回到三、四分量的[两块投影](projection.md)。这页的两个振幅试验相差一条桥的实际时间。耦合中这条桥和余图有依赖。若只用独立的平移，存在一致的全变差上界。

## 一条桥的指数矩

取[平方根指数矩](exponential.md)的模型和条件，$N\ge3$，$g=g_R$，$B=R^3 g^2$。固定 $\rho<s<3-\rho$，用该文 $d(i,j)$，在 $I$ 上给任意 $v_i\ge0$，
$$
       W(v)=\sup_{i\in I}\sum_{j\in I}d(i,j)^{-s}v_j .
$$
则普通概率桥的实际时间 $T$ 满足
$$
    \boxed{\qquad
       \mathbb E\left(\sum_{i\in I}v_i T_i\right)^m
                             \le C^m m!\,[g W(v)]^m,\qquad
       \|W(T)\|_m\le C m R^3 g .
           \qquad}                                                  \tag{1}
$$
第一式只需在整数 $m\ge1$ 作证。互异标签用[任意加入次序](exponential.md#按任意加入次序求和)，第二条桥的权直接换成 $v$。按逆序求和，每一步至多付 $C W(v)$。重复标签时，若 $\sum v_iT_i\ge2m\max v_i$，互异部分至少为总和的一半的 $m$ 次幂。其余情形用 $\max v_i\le R^{-s} W(v)\lesssim g W(v)$。第二式为[一条桥上的势 (5)](exponential.md#一条桥上的势)。由此对固定的 $v$，归一化后的一次指数矩有统一上界。

## 允许给出其它资料的平移

令 $Y$ 为和 $T$ 同时给出的任意资料，边缘上的 $T$ 仍为上述概率桥。$Z$ 是独立标准高斯向量。记
$$
       S(Y,T)=\log\frac{d\mathsf P_{T\mid Y}}{d\mathsf P_T}(T)
$$
为信息密度，奇异部分取正无穷。对 $0<a\le1$，定义
$$
       \delta(a)=d_{\rm TV}\big((Y,Z+\sqrt{a/B}\,T),(Y,Z)\big) .
$$
这里全变差是事件概率差的上确界，$T$ 只在 $I$ 上平移。对 $L\ge1,\ u\ge0$，当 $aL(u+1)\le c$ 时有
$$
     \boxed{\quad
         \delta(a)\le
          \Pr\{S(Y,T)>u\}+C e^{-cL}+C\sqrt{aL(1+u)} .
           \quad}                                                   \tag{2}
$$
若 $T$ 与 $Y$ 独立，还直接有 $\delta(a)\lesssim\sqrt a$。

确实先去掉不满足 $W(T)\le L R^3g$ 或 $S\le u$ 的部分。在两种试验中去掉同一事件，其全变差贡献至多被去掉的概率。前者用 (1)。给定 $Y$ 后剩下的子概率 $\nu$ 相对原桥密度至多 $e^u$。取其另一个样本 $T'$。由 (1)，固定第一份好样本 $T$，
$$
       \nu\{T':\langle T,T'\rangle/B>z\}
                         \le\min(1,2e^{u-c z/L}).
$$
所以在上述小参数范围内
$$
             \iint (e^{a\langle T,T'\rangle/B}-1)
                              \,d\nu(T)d\nu(T')\le C a L(1+u).
$$
左侧正是平移混合密度与同质量标准高斯密度之差相对于标准高斯的平方积分。用 Cauchy 得 (2)。独立时不用截断信息密度，改取 $L=c'/a$，对固定 $T$ 的积分上界保留 $C a W(T)/(R^3g)$，再用 (1) 的一次矩和指数尾，得到所称 $\sqrt a$ 界。对负方向平移同样成立。

## 真实余图

现在 $N=3,4$，两块各至多二维。在[前方测量盒](../discovery/front.md#逐面测量)上取共同的非负磁窗和 $I$，$1<\rho<3/2$ 为二荷纪录。归一化到实轴方差一，记
$$
       D=de(1-\langle X_f^4\rangle/3),\qquad
        \Delta=D(1+\log_+(8/D)),\qquad
         \zeta=b_R/g_R,\qquad Y_R=R^3 b_R^2 .
$$
取一个 $f,f$ 普通概率桥，再按[同一条链的两种染色 (2)](../traceaxis/color.md#一份公共的底层测度)，给定 $T$ 后在平方半径 $1-T$ 的余图取第一块的平方振幅 $r$。令 $p=d/N$，$q^0=r-p,\ q^1=r+T-p$，下文只用测量盒内数值。每个固定 $R$ 可以先在有限偶周期图做此耦合，再对 $(T,r)$ 的相关有限坐标取聚点。两种 $q$ 的边缘是原零场振幅分别按第二块 $Y_f^2$ 与第一块 $X_f^2$ 倾斜的律。

对 $\theta=0,1$ 中任一个端点取一份带噪报告
$$
        O^\theta=\sqrt{2\tau/Y_R}\,q^\theta+Z .
$$
有固定 $C_0,c_0,c_1>0$，使得
$$
 \boxed{\quad
       C_0\Delta\le \tau\le c_0\zeta^2,\quad \tau>0
       \quad\Longrightarrow\quad
       \Pr\!\left\{S(O^\theta,T)>c_1\,\zeta^2/\tau\right\}
                                              \ge c_1 .
       \quad}                                                      \tag{3}
$$
只需时间表 $T$ 在 $I$ 上的限制作为信息密度的第二变量。特别在 $\zeta\gtrsim1$ 且 $D\to0$ 时，两种报告与桥在该盒的时间表之间的互信息都至少为 $c/\tau$ 于上述范围的小 $\tau$。由密度的负对数部分期望至多 $1/e$ 即得。若 $\Delta/\zeta^2$ 太大，(3) 可能没有合适的剂量。

证明取原振幅 $q$ 的报告 $O=\sqrt{\tau/Y_R}\,q+Z_0$。两份对应的端点报告在这个精度下的密度差，相对于 $O$ 的律正是 $\widehat J=\mathbb E[X_f^2-Y_f^2\mid O]$。由[两块投影 (1)](projection.md#单次报告)，取 $I$ 的等权振幅和 $H$ 归一到方差一，$\Delta/\tau$ 充分小时 $\mathbb E\widehat J\widehat H\ge c$。归一化所用等权方差 $\asymp R^6 b_R^2$，正投影由[同侧两端](../discovery/front.md)取得。若盒大小或归一化只使精度与所引文的参数相差固定倍数，调整 $C_0$ 即可。由 Cauchy 得 $\|\widehat J\|_2\gtrsim1$，且 $\|\widehat J\|_4$ 有界。故两端报告的全变差至少为 $c'>0$。

给定双倍精度的 $O^\theta$，加一份独立标准噪声再除以 $\sqrt2$，得到刚才的该端报告。若在所加噪声中另平移
$(1-2\theta)\sqrt{2\tau/Y_R}\,T$，则恰得另一端的报告。故 (2) 在 $Y=O^\theta,\ a=2\tau/\zeta^2$ 时左侧至少 $c'$。先取大固定 $L$，再取小固定 $c_0,c_1$，用 $u=c_1\zeta^2/\tau$ 即得 (3)。

## 中间比例所需的重叠

同一耦合还给另一种限制。允许 $q^\theta=r+\theta T-p$，$0\le\theta\le1$，仍按双倍精度定义 $O^\theta$。则只需 $\tau\ge C_0\Delta,\ \tau>0$，有
$$
     \int_0^1 \mathbb E\big\|\mathbb E[T\mid O^\theta]\big\|_2^2\,d\theta
                              \gtrsim Y_R/\tau .                    \tag{4}
$$
内层平方是对格点求和，即两份共同后验中独立重抽时间表的平均重叠。确实在单倍精度报告上取任意 $|F|\le1$。对 $\theta$ 微分其期望，把报告拆为 $(O^\theta+Z')/\sqrt2$。固定 $T,r$ 时，高斯分部积分可将整个平移导数放到独立噪声 $Z'$ 上，得到
$$
  \frac d{d\theta}\mathbb EF((O^\theta+Z')/\sqrt2)
       =\sqrt{2\tau/Y_R}\,
          \mathbb E\big[F((O^\theta+Z')/\sqrt2)
                         \langle Z',\mathbb E[T\mid O^\theta]\rangle\big].
$$
积分后用 Cauchy 及刚才的两端全变差下界即可。中间比例不是原球面同一染色，故 (4) 单独没有给出两个端点的平均重叠下界。以上说明了用独立平移替代真实余图时要补上的信息估计。

# 直接桥余量与末图的局部磁响应

**研究推导，待复核。** 在[单格点直接桥](polar.md#比较对象)的高根图上，直接桥对磁二点的改变量是一份逐项非负且半正定的型。它正好从真实终端和末图磁响应的乘积中扣掉。在仍待处理的极点同向情形，末图磁响应具有与余路时间相同的短距奇性，且这一系数没有条件涨落。

## 双线性余量

三维零场最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的周期热力学极限。假定 W，取 $3/2<\rho_0<2$ 的宽二荷纪录及磁链共同子列。下文在[高根切口](../returnpath/point.md#设置与记号)及[一阶插入 (3)–(4)](polar.md#一阶插入)的同一加权聚点，$d\ge\delta>0$，$G(F,F)=1$。$C(F,F)$ 可为零或正。$i$ 为活动点，$h=V_q(i,F)$，$x$ 为加权的格点，
$$
         A_x=V_q(x,F)+V_q(i,x)/h .
$$
用 $\mathbb E_\omega$ 表从当前图 $q$ 读 $i\to F$ 的条件期望，$I$ 为真实终点，$p$ 为末图。取
$$
      W_b=\frac{V_p(x,b)}{A_x},\quad
      \chi_a=\frac{a_I}{F_I},\quad
      J(a,b)=\lim\mathbb E_\omega[\chi_a W_b].
$$
$J$ 的两列有次序，其对角是[一访等式](polar.md#结论)中的 $J(b,b)$。磁窗均在 $F$ 的有限倍以内，允许固定实线性组合。以该文的 $L,\lambda,R,K$ 记极限读数。

在任一所需的可数窗表上共同取限，写
$$
                 \Gamma(a,b)=L(a)\lambda(b)-J(a,b).
$$
则
$$
 \boxed{\begin{aligned}
   \Gamma(a,b)&=\lim\frac{k_x}{A_x}\left\{
                         \mathbb E^q_{ix} V_{p_x}(a,b)-G(a,b)
                                               \right\},\\
   \Gamma&=\Gamma^\top\succeq0,\\
   0\le\Gamma(a,b)&\le
       \min\{L(a)\lambda(b),L(b)\lambda(a)\}
                              &&(a,b\ge0).
 \end{aligned}}                                                      \tag{1}
$$
$k_x=V_q(i,x)/h$，$p_x$ 是未另加时间的 $i\to x$ 单独普通桥扣完后的图。对于 $b\ge0$，
$$
      \boxed{\qquad
         \limsup \mathbb E_\omega[\chi_b W_b^2]
                                \le \lambda(b) J(b,b).
           \qquad}                                                  \tag{2}
$$
这里的上极限沿所取条件读数收敛的实现序列，可将条件二阶矩及所需的所有条件误差一同纳入聚点。以下使用可数表保证所有几乎处处结论同时成立。

## 用直接桥分开两列磁源

记 $Z_p(a,b)=\langle e^{z_a+\bar z_b}\rangle_p$，$z=(X+\mathrm iY)/\sqrt2$，含实际半径。在共表末图使用实剂量 $t$，场为 $\sqrt2 t X_F$。先说明
$$
                     \mathbb E_\omega W_F^2=O(1) .                  \tag{3}
$$
用 $K^p_{xF}(t)$ 表场下另一实色二点。场强中 $F$ 按同一系数作用于所有余表。[反向实场行式 (5)](segment.md#大场下去掉一根已走臂)恢复未归一因子即为
$$
 \mathbb E_\omega\left[
   Z_p(tF,tF)
     \left(\frac{K^p_{xF}(t)-K^q_{xF}(t)}{A_x}\right)^2\right]
   \le \frac{Z_q(tF,tF) K^q_{ix}(t)}{h A_x t^2}
                                 \frac{K^q_{xF}(t)}{A_x}.           \tag{4}
$$
取 $t=1$。右边第一个比值由直接桥的非负项放大到[反号插入 (4)](polar.md#一阶插入)的第三行，第二个比值由单弱腿交错至多一。$Z_p(F,F)$ 的条件均值有界，因主活动腿插入后去根。又
$$
     V_p(x,F)\le(1+V_p(F,F))K^p_{xF}(1),
        \qquad (1+V_p(F,F))^2\lesssim Z_p(F,F)
$$
由[单腿交错及磁矩](../overlap/relative.md#先不追求小量)，故得 (3)。

因 $|b|\le C_b F$，由 (3) 即可取上述条件律聚点，且 $J(a,b)=\mathbb E_\infty[\chi_a W_b]$。在 $p$ 上，固定磁窗的方差恢复初图数值且四点亏损趋零，按[末图二点恢复](../arrival/linear.md#结论)及[末图集中](../saturation/center.md#结论)可把这些条件概率误差同时取入读数。给正窗 $a,b$ 均在 $F$ 的两个固定正倍数之间，沿 $\xi a,\xi b$ 的复参数 $\xi$，按[单荷交错](../overlap/interlace.md#一边沿正荷源交错)有
$$
          \frac{\langle z_x e^{z_a+\bar z_b}\rangle_p}
                       {V_p(x,b)}
                            \longrightarrow e^{G(a,b)}
$$
依条件概率成立。确实普通磁配分按各阶混合系数趋于高斯，最大根参数趋零。添一枚正荷后除去原点因子，其根参数一次和的改变量至多为原最大根参数。零响应时按等式右边定义比值。也可直接先在 $a,b$ 支配 $F$ 的情形使用，后取极化。正系数及同向抽对给原比值至多 $Z_p(CF,CF)$，$C$ 只依赖窗。后者任意固定次矩有界，由幂 Jensen 及[任意弱端的整桥 (2)](../nullcone/orbit.md#有横向平面的有限图)用于 $q$ 上的普通桥。合并 (3)，得到
$$
  \mathbb E_\omega\left[\chi_a
              \frac{\langle z_x e^{z_a+\bar z_b}\rangle_p}{A_x}\right]
                         \longrightarrow e^{G(a,b)} J(a,b).
$$

在[反号插入 (4)](polar.md#一阶插入)中，$\bar z_i$ 接磁窗的部分正是这一项，余下为 $i,x$ 直接配上，故
$$
         \frac{k_x}{A_x}\mathbb E^q_{ix} Z_{p_x}(a,b)
             \longrightarrow e^{G(a,b)}(K+\Gamma(a,b)).
                                                                    \tag{5}
$$
上述按正开集取得的式子均可换成系数极限，由正系数放大至 $C F$ 后用复紧集有界性。取一次一次系数得 (1) 首行，特别 $\Gamma$ 对称。将非负 $a,b$ 同乘任意大常数，左侧非负，故 $\Gamma(a,b)\ge0$。再由 $J$ 非负得上界。$K=0$ 时由整桥界立得 $\Gamma=0$。若 $K>0$，按[一阶和二阶同时使用](polar.md#一阶和二阶同时使用)取该页的 $t=0$，此时无论 $C$ 是否为零，均有
$$
        (R(b)-dK L(b)-\lambda(b))^2\le4dK\,\Gamma(b,b)
$$
对一切实 $b$ 成立。因此 $\Gamma$ 半正定。

## 末图的一份条件方差

在 (4) 中改用 $b\ge0$ 作实场窗及终窗，保留原来的 $h,A_x$ 不变。左侧的被积式须另乘 $\chi_b$，其余符号中 $F$ 都换为 $b$。令 $v=L(b)>0$。固定 $t>0$，(5) 给右侧的
$$
     e^{-t^2G(b,b)}
             \frac{Z_q(tb,tb) K^q_{ix}(t)}{h A_x}
                            \longrightarrow K+t^2\Gamma(b,b).
$$
这里 $K^q(t)$ 改在 $\sqrt2t X_b$ 下计算，仅用横向二点的直接桥展开。按[一阶插入及其 $P$ 式](polar.md#一阶和二阶同时使用)，
$$
    \frac{K^q_{xb}(t)}{A_x}
       \longrightarrow H_t(b):=
           \frac{R(b)+t^2d\,v J(b,b)}{1+t^2d\,v^2}.
$$
在 $p$ 上，$Z_p(tb,tb)e^{-t^2G(b,b)}\to 1$ 且
$K^p_{xb}(t)/A_x-W_b\to0$ 依条件概率成立，后者用单腿交错及 (3)。两边消去指数后由非负函数的下半连续性得
$$
        \mathbb E_\infty\big[\chi_b(W_b-H_t(b))^2\big]
                     \le (K/t^2+\Gamma(b,b)) H_t(b).
$$
沿正整数 $t\to\infty$，$H_t(b)\to J(b,b)/v$，再用 $\mathbb E_\infty\chi_b=v$ 和 (1) 即得 (2)。$v=0$ 时 $\chi_b=0$ 几乎处处。

## 同向时的局部极点

设 $m(F)>0$，$F(\xi)>0$，$\xi=\lim x/R$。若
$\lambda=c\,m$，$c>0$，则有以下定量后果。按[真实时间极点](../returnpath/pole.md#与主桥的预报分开)，取非负小窗 $b_r$，支撑收缩至 $\xi$，按 $m(b_r)=1$ 归一，$v_r=L(b_r)\to0$。可以先把可数有理盒的光滑窗放入测试表，再在极限读数处选其正倍数。则
$$
 \boxed{\qquad
     R(b_r)\longrightarrow c,\qquad
          \mathbb E_\infty (W_{b_r}-c)^2\longrightarrow0 .
        \qquad}                                                     \tag{6}
$$
事实上由 (1)，$\Gamma(F,b_r)\le v_r\lambda(F)$，$\Gamma(b_r,b_r)\le c v_r$。故 $\mathbb E_\infty W_{b_r}=c-\Gamma(F,b_r)\to c$，而 (5) 后的判别式给 $R(b_r)\to c$。为得方差，在 (2) 中取 $b=F+n b_r$，其中 $n$ 是任一正整数。因 $\chi_b\ge1$ 和 $W_b\ge n W_{b_r}$，
$$
     n^2\mathbb E_\infty W_{b_r}^2
                       \le (1+n v_r)(\lambda(F)+cn)^2 .
$$
先令 $r$ 趋零再令 $n$ 趋无穷即证。

尤其若 $C=0$ 且 $\lambda=c\,m$，$c>0$，由[极化式 (1)](polar.md#结论)在多项式中约去 $m$，
$$
         2dL(b)m(b)-B(b,b)=(2d/c)\,\Gamma(b,b).
$$
(6) 说明此处局部极点的振幅在条件律中固定。要得全部窗上的一访等号，仍需排除直接桥留下的 $\Gamma$，单独只知短距离振幅不够。

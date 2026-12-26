# 物理光面上单侧改动的积分上界

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，沿任一方差单位磁聚点及同一超滤，取[物理网](../armmotion/boost.md)、[严格类空图传播](../armmotion/graph.md)、[直缝删除](../armmotion/seam.md)和[物理薄口 (1)](../pulserow/physical.md#先选原格放置再在同一物理空间回转)。光面切口使用[折线平面缺口对偶](../pulserow/notch.md)和[连续次二次剖面](../pulserow/profile.md)。沿用 [Ising 的局部余量](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Short/Room.lean#L16)和[横移求平均](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Pressure/Flat.lean#L67)的思路。这里把归一化后的上盖直接换为物理薄口，得到[固定横宽增长 (4)](../armmotion/growth.md#一张宽度下的剖面条件)，$G(\rho)$ 可取为常数。全程先证每一侧的费用有限，不使用两侧交换次序的恒等式。

## 剖面和结论

取[光坐标及两楔](../pulserow/frame.md#两种切口都在这一区间内) $q=z-t,v=z+t$ 和横坐标 $x$。记
$$
 \begin{aligned}
      U_g&=\mathcal F(\Gamma_-(g)),\\
      V_k&=\mathcal F\big(\{(q,x,v):(q-a,x,v)\in\Gamma_+(k)\}\big)
                     \qquad(a>0).
 \end{aligned}
$$
$Z$ 是时间零面两端尾部的物理代数。尾部为 $0<z<a$ 中满足 $x<-\sqrt{z(a-z)}$ 或 $x>L+\sqrt{z(a-z)}$ 的开片，取其整个发展。剖面 $i=(g,k)$ 有界 Lipschitz，在 $[0,L]$ 两头各留有正宽肩部，肩部及区间外 $g=0,k=a$，并有
$$
                   \inf_{x,y}\big[k(y)-g(x)+(x-y)^2/a\big]>0.
$$
这即为[有肩部的两轨](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/RailGuard.lean#L26)。$i'\le i$ 表示 $g'\le g,k'\ge k$。记
$$
       c(P,Q;Y)=
        \sup_{\Phi:M_d\to Y}\big[I(\Phi:Q)-I(\Phi:P)\big],
           \qquad P\subset Q\subset Y' ,
$$
用同一有限保单位完全正读数作差。各端是时空开集的代数，允许无界及不连通，适用[内部矩阵 (1)、(2)](matrix.md#结论)与[条件信息链 (2)](../fixed/matrix.md#定义与结论)。

给定 $i'\le i\le b=(g_b,k_b)$，若在 $g-g'$ 的闭支撑上均满足[上侧余量](../armmotion/growth.md#一张宽度下的剖面条件) $\operatorname{Room}(b,128,\rho,s,x)$，则
$$
 \boxed{\quad
       c(U_{g'},U_g;V_{k_b}\vee Z)
          \le \frac{C}{s\rho}\int_{\mathbb R}(g-g')\,dx .
        \quad}                                                      \tag{1}
$$
对下侧用 $(a-k_b,a-g_b)$ 的同样余量，得到 $c(V_{k'},V_k;U_{g_b}\vee Z)$ 的同一上界，被积函数换成 $k'-k$。两侧可分别只读更小的测试代数。常数对宽、高、肩部、斜率及聚点统一。特别，[两轨总费用](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Charge.lean#L33)
$$
  \begin{aligned}
       N(i',i)&=c(U_{g'},U_g;V_{k'}\vee Z)+c(V_{k'},V_k;U_g\vee Z)\\
           &\le \frac{C}{s\rho}\int_{\mathbb R}
                              (g-g'+k'-k)\,dx                       \tag{2}
  \end{aligned}
$$
只需在两侧各自的改动闭支撑检验余量。

即使事先未指定 $\rho,s$，任意这种 $i'\le i$ 上的两项仍有限。取 $b=i$，先取 $s$ 足够小，使 $s/128$ 不超过全局严格间隙。上侧的尾部间隔用
$$
          z+(u-y)^2/z\ge a+y^2/a\quad
                  (0<z<a,\ u\le-\sqrt{z(a-z)},\ y\ge0)
$$
及 $k(0)=a$，右侧取 $k(L)=a$。改动闭支撑到区间外有正距，故取 $\rho$ 充分小可保持这一余量，且 $\rho^2\le as$。在切向条件中可取 $B=0$，再减小 $\rho$ 用全局 Lipschitz 界。低尾部条件中横向距离有正下界，左侧的高度有界，故也只需减小 $\rho$。交换上下侧同样。这里的有限性不要求在不同的比较对上选同一份参数。

## 光向增量的单调性

使用如下平面输入。对[有限帐篷顶剖面及其斜平面](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Dilation.lean#L64)，取物理网的 GenericPlane 条件，即在任意小的正倾斜中，可选任意接近一的同位伸缩系数使两片构成该处的对偶切分。这由[紧支非负折线的平面和光面对偶](../pulserow/notch.md)给出。下文只需它给出的两项推论。

* 对连续次二次增长的剖面，$\mathcal F(\Gamma_+(h))'=U_h$。
* 对有界 Lipschitz 剖面 $w\le b$ 和有界非负 Lipschitz 增量 $f$，只要 $Y\subset U_{b+f}'$，就有
  $$
      c(U_w,U_{w+f};Y)\le c(U_b,U_{b+f};Y).                         \tag{3}
  $$

核查与既有证明的接口。[真实物理网的协变性](../armmotion/boost.md#正确的群律)给出 [Kinematics](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Inclusion/Kinematics.lean#L47) 所需的普通楔模推进、模镜像和 Weyl 运动。Weyl 运动取保真空的横移和零旋转及 $v$ 方向平移，乘法由真实群律给出。每个非空开集的真空循环、局域性及平移协变均在同一空间成立。故[从运动学构造 CutData](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Inclusion/Cut.lean#L25)适用，其中一根抛物线流的强连续来自半侧模包含，不需已知特殊共形作用。由[次二次剖面对偶](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Profile.lean#L41)得第一项。

再用[正侧的混合比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Pressure/Turn.lean#L28)及[反射后的外增量](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Pressure/Local.lean#L66)。正侧背景取 $-(b+f)$，两份非负方向为 $b-w,f$。背景有界，故有常数下界及抛物线上盖。反射把正侧切口送为反号的负侧切口，保真空且不改变有限矩阵端的互信息。所用 [Ising 单侧互信息](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordMutual.lean#L70)是同一[相对熵二次式](../action/information.md#相对熵二次式)对有限因子的积分，有限端同另一侧的张量全体可用有限矩阵块测试。由[内矩阵与完全正读数 (2)](matrix.md#结论)，就得到 (3)。这里调用的是该证明对一般切口系统的数学结论，不是原模型中已构造系统的特例。

## 平面上的一张固定上盖

用[物理薄口](../pulserow/physical.md#先选原格放置再在同一物理空间回转)的记号
$$
   D_r=(-4r,4r)\times(-2r,0),\qquad K_r=(-4r,4r)\times(0,2r),
   \qquad E_{r,d}=(-r,r)\times(0,d).
$$
令 $T_r=\mathcal R(\{z>0\}\setminus\overline K_r)$。由[沿直缝重接](../armmotion/seam.md)，
$$
      U_0\vee T_r=\mathcal R(\Pi\setminus\overline K_r)
                           =R^+(K_r)' .
$$
因此对 $0<d\le r/4$ 有
$$
         c(U_0,U_0\vee T_r;\mathcal R(E_{r,d}))\le C_0 d/r.          \tag{4}
$$
以下先证一份平直背景的积分上界。对 $e\ge0$ Lipschitz，支在 $|x|\le r/1024$，高至多 $r/1024$，
$$
                  c(U_0,U_e;T_r)
                             \le C r^{-2}\int e(x)\,dx.             \tag{5}
$$

取非负 Lipschitz 帽 $b$，在 $|x|\le r/32$ 平直，高 $b_0=r/128$，在 $|x|\ge r/16$ 为零，之间作线性插值。则
$$
                U_{2b}\subset U_0\vee\mathcal R(E_{r/2,r/8}).
$$
确实若 $(z,y,z)$ 是 $\Gamma_-(2b)$ 在时间零面上的因果影的一点且 $z>0$，则对某个 $u$ 有 $z<2b(u)-(y-u)^2/z$。这是对 $(-p,x,v)\in\Gamma_-(2b)$ 在 $u=(py+zx)/(p+z)$ 处使用切口条件，再用两段平方相加。于是 $z<r/64$ 且 $|y|<r/16+r/64$。在 $z=0$ 时直接有 $2b(y)>0$，用直缝删除补回邻域。负侧本已在 $U_0$ 内，故由[图面传播](../armmotion/graph.md)得包含。因而按条件对称性及 (4)，
$$
       c(U_b,U_{2b};T_{r/2})
          \le c(U_0,U_0\vee\mathcal R(E_{r/2,r/8});T_{r/2})
          \le C .                                                   \tag{6}
$$

记 $m=\int e>0$，取 $\delta=r/128$，$e_t(x)=e(x+t)$，$0\le t\le\delta$。平移后的 $T_r$ 落在 $T_{r/2}$ 内，且 $e_t\le b$。任取大整数 $n$，把 $e_t$ 分成 $n$ 份，按 (3) 将每份增量的背景都升到 $b$，得到
$$
              c(U_0,U_e;T_r)
                   \le n c(U_b,U_{b+e_t/n};T_{r/2}).
$$
取 $l=\lfloor n\delta b_0/(2m)\rfloor$，在 $[0,\delta]$ 等距取 $l$ 个 $t_j$。由一致 Riemann 和，
$$
       \frac1n\sum_{j=1}^l e_{t_j}(x)\le b(x)
$$
对充分大 $n$ 成立。的确这些项都支在平顶内，积分均值不超过 $m/\delta$。把上一个费用界对 $j$ 相加，用 (3) 把各份背景依次升到 $b+\sum_{i<j}e_{t_i}/n$。由同一测试代数上的[增量可加性](../pulserow/opening.md#一条收敛引理)，总和由 $n$ 倍的 (6) 上盖。除以 $l$ 再送 $n\to\infty$，即得 (5)。$m=0$ 时 $e=0$。

## 一次非平直背景的比较

设 Lipschitz 剖面 $h$ 在 $|x|<2r$ 上为零，至多线性增长，并且
$$
       \{0\}\times D_r\subset\Gamma_- (\lambda h),\qquad
       \{0\}\times K_r\subset\Gamma_+ (\lambda h)
                      \qquad (0<\lambda\le1).                      \tag{7}
$$
设 $Y$ 为与 $\{0\}\times\overline K_r$ 严格类空的开区的代数，满足 $Y\subset U_{h+e}'$。对上节的 $e$，有
$$
          c(U_h,U_{h+e};Y)\le c(U_0,U_e;T_r).                       \tag{8}
$$

按[共同开口的倾斜图 (6)、(7)](../pulserow/opening.md#沿背景取一张倾斜图)，取 $L_*$ 为 $h,h+e,e$ 的共同 Lipschitz 上界，
$$
 \begin{aligned}
   B_\lambda(q,x,v)&=(\lambda q,x,v/\lambda),\\
   P_\lambda&=\{(x,z):0<z<\lambda e(x)/(1-\lambda^2L_*^2/4)\},\\
   X_\lambda&=\mathcal F(B_\lambda\operatorname{dev} P_\lambda),
                \qquad X_*=\mathcal R(E_{r,r/4}).
 \end{aligned}
$$
$\lambda$ 充分小时 $X_\lambda\subset X_*$。若 $e$ 非零，分别取背景 $h$ 及零，所引因果影计算及直缝删除给出
$$
      U_{h+e}\subset U_h\vee X_\lambda,\qquad
      U_e\subset U_0\vee X_\lambda\subset
                       \tau_\lambda U_e\tau_\lambda^*,\qquad
                            \tau_\lambda\longrightarrow1
                             \quad\text{强}.
$$
第一处只需图 $q=\lambda^2(v-h(x))$ 严格类空及开口所在邻域 $h=0$。第二处多用一个趋零的平移，故无须对非平直背景证明反向包含。$U_h,Y$ 均与 $R^+(K_r)$ 对易，按[闭片的物理支撑](../pulserow/physical.md#区间内的背景)，用 (7) 及 $Y$ 的几何条件即可。于是 $X_\lambda$ 同两者都对易。令 $\Phi$ 遍历 $X_\lambda$ 中的有限输出。由条件对称性，
$$
 \begin{aligned}
 c(U_h,U_{h+e};Y)
   &\le \sup_\Phi\big[I(\Phi:U_h\vee Y)-I(\Phi:U_h)\big]\\
   &\le \sup_\Phi\big[I(\Phi:U_0\vee T_r)-I(\Phi:U_0)\big]+O(\lambda)\\
   &=c(U_0,U_0\vee X_\lambda;T_r)+O(\lambda).
 \end{aligned}
$$
第二步的正项用 $U_h\vee Y\subset R^+(K_r)'=U_0\vee T_r$。负项用 $B_\lambda^{-1}$ 将同一 $\Phi$ 送回高至多 $2\lambda r/1024$ 的平面薄片，两份背景成为 $\lambda h$ 和零。由 (7)、切口对偶及[物理薄口的区间比较](../pulserow/physical.md#区间内的背景)，两者均夹在 $R^+(D_r)$ 与 $R^+(K_r)'$ 之间，故损失至多 $C\lambda$。

最后由 (4) 及条件对称性，$c(U_0,U_0\vee X_*;T_r)<\infty$。$U_0\vee X_\lambda$ 的单位球弱极限都在 $U_e$ 内，因它们夹在 $U_e$ 和其趋零平移之间。用[保留有限总量的收敛 (2)](../pulserow/opening.md#一条收敛引理)，即得 (8)。

## 在有余量处取物理坐标

回到 (1) 的上侧，写 $g_b=g_0,\ k_b=k_0$，固定有余量的一点 $x_0$，记 $C_*=128$。按[平台构造](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Short/Flatten.lean#L58)，选余量条件给出的同一个 $B$，置
$$
 \begin{aligned}
   \alpha&=(64C_*^2)^{-1},\qquad r=\alpha^2\rho/(10^6 C_*),\\
   l(u)&=g_0(x_0)+2B(u-x_0)+s/(4C_*),\\
   d(u)&=\min\left\{\frac{s}{2C_*},
                  \frac{s}{\rho}\big(\rho/C_*-|u-x_0|\big)_+,
                                  (l(u)-g_0(u))_+\right\},\\
   b(u)&=g_0(u)+d(u).
 \end{aligned}
$$
这里 $b$ 暂指上侧的标量剖面。它有界 Lipschitz，$b\ge g_0$。在 $|u-x_0|\le\alpha\rho$ 时，切向条件给
$$
        |g_0(u)-g_0(x_0)-2B(u-x_0)|\le C_*s(\alpha+\alpha^2)
                                 <s/(4C_*),
$$
故 $b=l$。作[横移、零旋转及推进](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Short/Platform.lean#L51)
$$
 \begin{aligned}
    Q&=(s/\rho)q,\qquad X=x-x_0+Bq,\\
    V&=(\rho/s)\big(v-g_0(x_0)-2B(x-x_0)-B^2q-s/(4C_*)\big).
 \end{aligned}                                                       \tag{9}
$$
它保持两点间的 $(\Delta q)(\Delta v)+(\Delta x)^2$，由物理 Poincaré 群保真空实现。$b$ 及给它的增量 $f$ 分别变成
$$
              h(y)=(\rho/s)\big[b(y+x_0)-l(y+x_0)\big],
           \qquad e(y)=(\rho/s)f(y+x_0).
$$
$h$ 在 $|y|\le\alpha\rho$ 上为零，在全轴有
$$
                |h(y)|\le 4C_*\rho(1+(y/\rho)^2).
$$
它虽可线性增长，仍有整体 Lipschitz 常数。对 $|u|\le4r$，$0<z\le2r$，若 $|y|\ge\alpha\rho$，则 $(u-y)^2/z\ge y^2/(8r)>4C_*\rho(1+(y/\rho)^2)$。故 (7) 对全部 $0<\lambda\le1$ 成立。这里 $r$ 只取物理横宽的一个固定倍数，没有使用尺度协变性。

给 $b$ 的任意非负 Lipschitz 改动 $f$，若
$$
              \operatorname{supp} f\subset
                     [x_0-r/1024,x_0+r/1024],
             \qquad \|f\|_\infty\le sr/(1024\rho),                   \tag{10}
$$
则 $e$ 符合 (5)。还须核查 $Y$ 为 $V_{k_0}\vee Z$ 经 (9) 后的代数时满足 (8) 的条件。

* 对下侧开域中任一点 $(q,x,v)$，有 $q>a$，且
  $$
      v+(x-u)^2/q
        \ge k_0(y)+(u-y)^2/a,\qquad
                        y=(ax+(q-a)u)/q .
  $$
  这是下侧在 $y$ 处的切口条件及两段平方相加。故每个 $u$ 上左边都至少为 $g_0(u)$，在 $|u-x_0|\le\rho/C_*$ 上至少为 $g_0(u)+s/C_*$。对时间零面尾部的每一点，左边也有同样的两个下界。第一个用前述尾部不等式，对 $u$ 在 $[0,L]$ 外直接用 $g_0(u)=0$；第二个用余量定义。由于 $d+f$ 仅在这一邻域增加，且严格低于 $s/C_*$，两类点同 $\Gamma_-(b+f)$ 严格类空。具体对 $(-p,x',v')\in\Gamma_-(b+f)$，在 $u=(px+qx')/(p+q)$ 处相减即得。故 (9) 后 $Y$ 与 $U_{h+e}$ 对易。
* 对 $|u|\le4r$，由相同的加强间隙及 $b=l$ 有
  $$
    V+(X-u)^2/Q
       =(\rho/s)\big[v+(x-u-x_0)^2/q-l(x_0+u)\big]
       \ge \rho/(2C_*).
  $$
  考察闭半框上的点 $(z,u,z)$，$0\le z\le2r$。若 $Q>z$，则 $(Q-z)(V-z)+(X-u)^2>0$。当 $V\le z$，用上式乘 $Q$ 后加上 $z(z-V)$ 即可；当 $V>z$ 则直接为正。下侧开域全部在此情形，因为 $Q>as/\rho\ge\rho$。
* 余下只有尾部的 $0<Q\le z$。此时 $q\le2r\rho/s\le\rho^2/(C_*s)$，由同一 $B$ 的低尾部条件，
  $$
                |X|\ge\rho/C_*,\qquad
                V\le C_*\rho(1+(X/\rho)^2).
  $$
  因而 $(X-u)^2\ge X^2/4$，前一项的负部至多 $2r C_*\rho(1+(X/\rho)^2)<X^2/4$。这证明该处仍严格类空。没有假设尾部的法向坐标有正下界。

以上涉及尾部的两处严格类空都传给整个发展。事实上若发展内一点有因果联系，沿连线延长或截到原平面，即有一枚其平面影子中的点也有因果联系；若两点在同侧且连线不交平面，可按先后次序取因果链，或从较远的点向较近的点延长至平面。也可直接用发展点在平面上的闭因果影全含在原片内。之后经 (9) 整体送出即可。

合并 (5)、(8) 和 (9)，在 (10) 下得到
$$
               c(U_b,U_{b+f}; V_{k_0}\vee Z)
                   \le C r^{-2}(\rho/s)\int f
                   \le \frac{C'}{s\rho}\int f .                     \tag{11}
$$
常数只取决于固定的 $C_*$ 和物理薄口常数。$L_*$ 仅决定为证明 (8) 要取多小的 $\lambda$，没有进入 (11)。

## 任意高度及两侧

改动 $g-g'$ 连续非负，闭支撑紧。取有限个上节小开区间覆盖它，作非负 Lipschitz 单位分解，得到有限份非负增量，每份均在对应的 (10) 的支撑内。每份再等分有限次，使高度也满足 (10)。从 $g'$ 出发逐份加入，当前背景始终不超过 $g_b$，因而不超过对应的局部平台 $b$。每次可由 (3) 将背景升到该平台，对易条件已由上节核查。用增量可加性和 (11) 求和，积分之和正是 $\int(g-g')$，证得 (1)。上述有限份数允许依赖全部几何和剖面。

交换两侧只需 $q\mapsto a-q,\ v\mapsto a-v$，保持 $x$。此运动在时间零面上将 $z$ 变成 $a-z$，两端尾部保持不变。物理模镜像及平移实现它，反酉时对矩阵读数同取复共轭，不改变信息。新的上侧剖面为 $a-k$，故同一推导给出下侧公式。两式对更小的测试代数单调，遂得 (2)。

本页的 (2) 是两次增量的和的上盖。把 $N$ 作为有序可加费用时还要用两条不同轨道间的平衡等式，该式不包含在单条轨道上的 (3) 内。

## 不读两端和有帽时的相加

对[交叉增量 (1)](../armmotion/balance.md#四个端点)中没有尾片的几何，两轨可在紧段外分别为任意常数，只须每条轨道在比较前后的外部常数相同。上面单侧有限性的证明直接略去 $Z$ 和全部尾部条件。改动仍有紧支撑。由严格间隔选小 $s$，由 Lipschitz 界选小 $\rho$ 及 $B=0$，上述平台、(9) 的坐标和 (11) 的积分仍成立。特别允许把一只小横段上的 $h$ 升到略高的平直值，只要新剖面 Lipschitz、保持严格间隔和紧支改动。该项可先于交叉增量计算。

反过来，一旦取得[交叉增量的有帽版本 (2)](../armmotion/balance.md#四个端点)，对 $i_1\le i_2\le i_3$，(2) 中的费用满足
$$
                    N(i_1,i_3)=N(i_1,i_2)+N(i_2,i_3).
$$
在右边先把第一对的第二步与第二对的第一步交换，涉及的最大两端为 $U_{g_3}$ 与 $V_{k_2}$，它们有 $i_3$ 的严格间隔。再对各自固定的测试代数用增量链式即得。这里的相加使用了另外的交叉计算，单侧上界和有限性独立成立。

## 测量端另含远离标记点的有限臂

以下版本用于[一只开臂的局部费用](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Pressure/Budget/Arm.lean#L19)。固定一份有肩部的 $(g_0,k_0)$，标记点 $p=(0,x_0,g_0(x_0))$，$0<x_0<L$。令 $E$ 为有界时空开集，满足
$$
             [\mathcal F(E),U_{g_0}]=0,\qquad
             \overline E\ \text{与 }p\text{ 严格类空}.
$$
$E$ 可为两只有限臂的并。置 $Y=V_{k_0}\vee Z\vee\mathcal F(E)$。存在 $x_0$ 的开邻域 $J$、$\xi>0$ 和 $C_p<\infty$，使得对有界 Lipschitz $g_-\le g_+$，若
$$
       \operatorname{supp}(g_+-g_-)\subset J,\qquad
       g_+\le g_0\ \text{于 }J^c,\qquad
       g_+\le g_0+\xi\ \text{于 }J ,
$$
则
$$
       \boxed{\qquad
                Y\subset U_{g_+}',\qquad
                c(U_{g_-},U_{g_+};Y)
                     \le C_p\int(g_+-g_-).
               \qquad}                                              \tag{12}
$$
特别在 $J$ 内可先给标记点加一个小闭邻域，再允许有统一上界的少量竖直抬高。若 $\overline E$ 都在同一与 $p$ 严格类空的紧集中，且有上述对易，$J,\xi,C_p$ 可对这批 $E$ 一致。下侧按同一反射得到。

先取含 $p$ 的小开盒 $O$，其闭包仍与 $\overline E$ 严格类空。若 $b_1\ge g_0$ 为 Lipschitz，且全部增加的竖段连同闭包
$$
       \{(0,x,v): x\in\operatorname{supp}(b_1-g_0),\,
                              g_0(x)\le v\le b_1(x)\}
$$
都在 $O$ 内，则 $U_{b_1}\subset U_{g_0}\vee\mathcal F(O)$。确实取严格类空图 $q=\lambda^2(v-g_0(x))$，令 $L_*$ 上盖两份 Lipschitz 常数。与 $\Gamma_-(b_1)$ 因果相连的图上点在 $q<0$ 时属于 $\Gamma_-(g_0)$，其余满足
$$
            0\le v-g_0(x)<(b_1-g_0)(x)/(1-\lambda^2L_*^2/4)
$$
如上面的开口计算。故对充分小的 $\lambda$ 它们均在 $O$ 内，包括零缝。用[整图传播](../armmotion/graph.md)即得包含。这一步只须原来与 $U_{g_0}$ 对易，无须把这个对易改写为额外的几何包含。

在 (9) 取切向参数 $B=0$，即不用零旋转，仍保留横移和推进。先取 $s$ 充分小，再取 $\rho$ 充分小，使上侧余量成立，如第一节所证。平台 $b$ 的整个改动横宽至多 $2\rho/C_*$，高度至多 $s/(2C_*)$。还可要求其抬升以及再加任意 (10) 后的竖段都在上述开盒内，因 $g_0$ 连续。归一化后 $\{0\}\times\overline K_r$ 的原像也在此开盒内，因为原坐标中
$$
       0\le q\le 2r\rho/s,\quad |x-x_0|\le4r,\quad
       |v-g_0(x_0)|\le s/(4C_*)+2rs/\rho .
$$
这样 $\mathcal F(E)$ 同 $U_{b+f}$ 对易，且在新系满足 (8) 的闭片几何要求。故 (11) 在测试端加上 $\mathcal F(E)$ 后仍成立。

最后 $b(x_0)-g_0(x_0)=s/(4C_*)$。缩小 $J$，使 $J$ 严格含在 (10) 的横段内并使 $b-g_0\ge\xi=s/(8C_*)$ 于 $J$。于是 $g_+\le b$，按 (3) 及竖直等分得 (12)。若在更长的紧支改动中每一处都满足标记点的条件，可取有限子盖和同一份单位分解，得到总增量有限。这里单侧局部估计也先于交叉增量使用。

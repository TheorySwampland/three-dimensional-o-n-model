# 三枚降层标量的真格长变分

**条件推导，待复核。** 取[唯一三次底荷 (1)](lower.md#以特殊共形通量把真实散度降成一枚标量)的 $P$，记 $Z$ 为该单位点场，$e$ 为时间轴单位向量。用以下有限位置的四点数，
$$
     I_\alpha(P)=\operatorname{Fp}\int_{\mathbb R^3}
                    [Z(y)Z(0)Z(e)Z(2e)]\,d^3y .                    \tag{1}
$$
在三个有限点各删球后取常数项，逐个或同时缩球均可。因为[两份磁接触 (1)](collision.md#两份磁接触)所用的角平均三次项为零，各点仅扣负幂。无穷远处由反演为 $O(|y|^{-6})$。三个点同时改为 $0,Le,2Le$ 时整体乘 $L^{-9}$。本页无需将第三枚点由有限位置送到无穷远。

## 结论

取 $\nu$ 充分小，保留[全段伸缩系数](rate.md)。有有界非负、局部绝对连续的 $v$ 和前述 $d$，满足
$$
 \boxed{\quad
     c\,a\le v\le C a,\qquad |v'+dv|\le C(a^2+\sigma),\qquad
                             |d'|\le C a .
      \quad}                                                       \tag{2}
$$
只需在两端各撤不足一个时间单位后成立。另有由真实格长读数给出的比值 $c_3(t)$，使在趋于 $P$、离两端趋于无穷、$\sigma(t)/a(t)\to0$ 的任何时刻列上，
$$
 \boxed{\quad
            c_3(t)\to0,\qquad
            c_3(t+1)-c_3(t)=-3 I_\alpha(P)\,v(t)+o(a(t)).
      \quad}                                                       \tag{3}
$$
(3) 在间距一的读数点上使用。$v(t)$ 的方向取正，与格上梯度接近 $+\partial Z$ 还是 $-\partial Z$ 无关。特别如果 (1) 非零，固定充分小邻域后，在 $a(t)\ge\sigma(t)^{1/2}$ 且离段端充分远的读数点，(3) 的差具有固定符号，绝对值下界为 $c a(t)$。

## 两点与三点读数

设 $r>0$ 是固定小数，$r<10^{-4}$，令 $s=1$。取固定充分大正整数 $L$，使下文相邻中心有足够的壁间余量，且[二次接触 (3)](collision.md#结论)可以对 $s$ 与其它外点应用。对 $m=2,3$ 写 $x_i=iL e,\ 0\le i<m$。取 $\lambda=\exp u,\ 0\le u\le1$，定义
$$
    F_m^t(u)=\lambda^{3m} E_p\prod_{i=0}^{m-1}
                              \tau^*_{\lambda x_i R} U_{\lambda r}.
$$
$\tau^*$ 在相邻两个整格平移间线性插值。整个右侧用时刻 $t$ 的网及 $R$，只移动壳半径和球心。$F_m^t(0)$ 记作 $F_m(t)$。由[降层式 (3)](lower.md#原格两份壳)及切口有
$$
    |F_m^t(u)|\le C a(t)^m,\qquad
         F_m(t+u)=F_m^t(u)+O(h^\epsilon).
                                                                    \tag{4}
$$
第二式来自换单位及不同网距的固定幂比较。$F_2^t(u)\ge0$，因 $U$ 实且关于过原点的时间反射偶，相邻整数距离均可用真实热步的反射平方。置
$$
     \eta_t=L^3\sqrt{F_2(t)},\qquad
     v_t=(\eta_t^2+\sigma(t)^2)^{1/2},\qquad
     c_3(t)=L^9 F_3(t)/\eta_t^3
$$
末式仅在 $\eta_t>0$ 时使用。由[显著时刻](lower.md#显著时刻不丢质量)，$v_t\asymp a(t)$。确实反例须有 $\sigma/a\to0$，而此时 $F_2(t)/a(t)^2$ 有一致正下界。故在 (3) 的时刻列上可以取 $\eta=\eta_t$ 用[二次接触](collision.md)。在任何取定符号的超滤上
$$
            \frac{L^6 F_2^t(u)}{\eta_t^2}\to1,\qquad
            \frac{F_3^t(u)}{\eta_t^3}\to0,\qquad d(t)\to0.          \tag{5}
$$
这是因为 $\alpha^3\ne1$。凡涉及 $u$ 的极限对 $[0,1]$ 一致，可先按任取的 $u$ 列抽出极限位置。对 $U$ 的真实半径移动亦可用其导数的共同 $m$ 界。

## 有外孔而无内孔的伸缩式

令 $y_i=\lambda x_i$，以 $U_i$ 简记 $y_i$ 处的 $U_{\lambda r}$。$D_s^{(i)}$ 是同中心伸缩壳。各处中心在格上先取最近格点。取紧支无散 $v_i$ 在以 $y_i$ 为心的十倍单位立方体内等于 $y_i$，在十四倍立方体外为零，由[内测平移式](translation.md#结论)的线性用法可行。置
$$
          q(y)=y-\sum_i v_i(y)
                    -\sum_i \chi_s(y-y_i)(y-y_i).
$$
$q$ 在每个球心的单位邻域内恒为零。记 $\lambda r$ 的对数半径导数为 $\dot U_i$。取 $\Lambda=\rho(t)^{-1}$，$\chi_\Lambda$ 为外截断。对几乎处处的 $u$，
$$
 \begin{aligned}
   (\partial_u+m d(t)) F_m^t(u)
    =\lambda^{3m}\bigg\{&
      R^{-3}\sum_z \chi_\Lambda(y) q(y)\cdot
                              E_p\!\left[X(z)\prod_i U_i\right]\\
      &+\sum_i E_p\!\left[
        \big(\dot U_i-(D_s^{(i)}-3-d(t))U_i\big)
                                \prod_{j\ne i} U_j\right]\bigg\}
                             +O(\rho(t)^\delta),\qquad y=z/R
 \end{aligned}                                                       \tag{6}
$$
其中 $\delta>0$ 固定。$X$ 是未归一的真实散度。

为证 (6)，在乘积导数中把整枚 $U$ 的平移差商换成一格中央差分，并把所有插值位置换至最近格点。误差至多 $C R^{-1} h^{-C}$，因为 $U$ 是两处真实模板的乘积及固定几何的加权和，各自有[任意固定阶格差的粗矩](../copy/stress.md#格差与单镜的基本估计)。$\dot U$ 同样成立。然后按[平移 Ward (2)](translation.md#结论)换成 $\partial v_i:T$，其余各腿各切一只自由盒，误差仍有 $h$ 的正幂。把 $\sum_i\partial v_i:T$ 写成
$$
             -\partial q:T-\sum_i
                       \partial\chi_s(y-y_i)\otimes(y-y_i):T .
$$
这只用 $T$ 无迹。第一项对 $\chi_\Lambda q$ 作一次格上分部求和，误差至多 $C R^{-1}h^{-C}\Lambda^C$。外壁项在半径 $\Lambda$ 的环上，$T$ 的 $m$ 费用 $C\Lambda^{-3}$，已与体积抵消。把 $\prod U_i$ 合到共同的固定壁，$m$ 至多 $C a^m$。减去全格均值后，它是内部反号偶读数，故由[偶预测 (4)](../pulse/direction.md#原格的一个偶读数估计)送到 $\Lambda$ 的固定小倍数只付 $C\Lambda^{-1-\epsilon}a^m$。与 $T$ 的均值项本来为零。这就给 (6)，含常数 $3$ 的项来自 $\lambda^{3m}$。近端因整枚内读数可以平移而留固定大小的壳，未对每枚原格自旋截小孔。

在大半径 $l$ 的二进环上，散度预测为 $O(l^{-4+\nu}a)$，另乘体积 $O(l^3)$、位移 $O(l)$ 和中心团减均值后的 $O(l^{-1-\epsilon}a^m)$。故远尾按 $C l^{-1-\epsilon+\nu} a^{m+1}$ 可和，所用[相对尺寸预测 (3)](../copy/speed.md#相对尺寸上的两份预测)覆盖到 $\Lambda$ 的固定倍数。有限区域用各处正距及[伸缩系数 (1)](rate.md#结论)即可。得到
$$
             |(\partial_u+m d(t))F_m^t(u)|\le C a(t)^{m+1}.         \tag{7}
$$
其中 $\rho^\delta$ 比任意固定次 $a$ 小。

## 同一正速度跨越小值段

在 $m=2$ 时积分 (7)，再用 (4)，得
$$
             \eta_{t+1}^2=e^{-2d(t)}\eta_t^2+O(a(t)^3).
$$
加上 $\sigma^2$ 后开方，用 $v_t\asymp a(t)$ 和 $a(t+1)\asymp a(t)$，
$$
             v_{t+1}=e^{-d(t)}v_t+O(a(t)^2+\sigma(t)).
$$
在间隔一的读数点上令 $v(t)=v_t$。两点间取
$$
         v(t+u)=e^{-u d(t)}
                     \big((1-u)v_t+u e^{d(t)}v_{t+1}\big).
$$
$d$ 有界，$|d(t+u)-d(t)|\le C a(t)$，故得 (2)。

## 三点导数的主项

在 (3) 所取时刻用 $m=3$ 的 (6) 除以 $\eta_t^4$。第一行的和由[多处物理极限 (2)](lower.md#一处真空向量确定任意多处的读法)及上述远尾给出
$$
         \int q(y)\cdot[\nabla Z(y)\prod_i Z(y_i)]\,d^3y .
$$
来自四份归一标记的符号乘积为一。孔内 $q=0$，远处反演给边界项趋零。又 $\operatorname{div}q=3-\sum_i L_s(y-y_i)$，故上式等于
$$
     -3\operatorname{Fp}\int[Z(y)\prod_i Z(y_i)]\,d^3y
                       +\sum_i[M_s^{(i)}\prod_{j\ne i} Z(y_j)] .
$$
$M_s^{(i)}$ 是[磁接触 (1)](collision.md#两份磁接触)在该点的平移。可先作相同的球删再相加，孔内全部体积系数准确相消。第二行由[接触相消 (3)](collision.md#结论)恰给最后一和的负值。外面另两腿的符号乘积仍为一。于是乘回 $\lambda^9$，
$$
     \frac{L^9}{\eta_t^4}
         (\partial_u+3d(t))F_3^t(u)\longrightarrow-3 I_\alpha(P).
$$
这些式子对任意变化的 $u$ 在导数存在处成立，求积时也有 (7) 的共同上界。应用到
$$
              \frac{L^9 F_3^t(u)}{(L^6 F_2^t(u))^{3/2}}
$$
的导数，$d(t)$ 项严格相消。分母余项按 (7) 另乘 (5) 中的趋零比值，仅为 $o(a)$。由 (5) 及 $v_t/\eta_t\to1$，导数为 $-3 I_\alpha(P)v_t+o(a)$。积分并用 (4) 恢复两个端点，得 (3)。

上述显著时刻的推导都可按任意反例时刻列取极限，其他上盖在[壁直线](line.md#壁传递)及[全段伸缩系数](rate.md#结论)已在一个固定邻域成立。因而若 $I_\alpha(P)\ne0$，缩小邻域并把格长及距端点门槛提高，即得到结论最后的统一符号和下界。固定邻域中的 $d$ 与 $v$ 只要求逐段存在，固定几何的 $F_m(t),c_3(t)$ 则不依赖这两项的选取。

# 真实桥造成的横向响应差

**研究推导，待复核。** 在[同一条桥的磁化下降](drop.md)上加上单一 Yukawa 核
$$
       G(x)=c e^{-\mu |x|}/|x|,\quad \mu\ge0,\qquad
                \mathcal L=(-\Delta+\mu^2)/(4\pi c).
$$
特别包括牛顿平台。仍取 W、可积纪录、$G(f,f)=1$，$p=G*f$，每个固定场强先取热力学及格距极限。第一块 $A$ 含 $X,Y$ 两根轴，维数为 $2\le d<N$，另一块 $B$ 取一轴 $Z$，场为 $tX_f+s Z_f$。取下列任一情形：

* $N\ge3$，$t,s$ 都趋于无穷，无须比较增速。
* $N=3,4$，$d=2$，$t$ 趋于无穷，$s\ge0$ 任意固定，允许零。

用 $\mathbb M$ 表[整图 $f,f$ 桥](drop.md#两份振幅)连同末图平方半径表的未归一律，$r^+=a+T$，$r^-=a$。$C_r(h,k)=\widehat{Y_hY_k}$ 在给定 $r$ 的 $A$ 角图上取，场仍为 $tX_f$。取两个光滑实函数 $q_j$ 紧支于 $\{f>0\}$，置
$$
     h_j=\mathcal L(pq_j),\qquad
     u=\mathcal L(pq_1q_2),\qquad W_u=L(u/p)/\alpha .
$$
$L(v)=\sum_i T_i v(i/R)/m_R$ 仍指实走时间。则
$$
  \boxed{\qquad
      t^2\big(C_{r^+}(h_1,h_2)-C_{r^-}(h_1,h_2)\big)
                                   - W_u\longrightarrow0
                             \quad\text{于 }L^2(d\mathbb M).
      \qquad}                                                        \tag{1}
$$
这一步要把给定原表时的横向二点误差再放大一阶。由[首阶涨落](../rotation/projection.md)直接相减尚不足以得到 (1)。

## 用含补块场的纵向预测

以下先取 $q_1=q_2=q,\ h_1=h_2=h$，最后极化。以 $\mathbb P$ 表未开桥的有场振幅律，写 $x_g=X_g-\mathbb E X_g,\ z_g=Z_g-\mathbb E Z_g$，帽表给定原表 $r$。对 $d=2$ 令 $\lambda=2/N,\ P=P_A$，将[平方等式](../rotation/rate.md#固定场强的平方等式)中的误差量换作
$$
     B_g=\frac{D_{P-\lambda I}^\circ(g/p)}{\alpha(1-\lambda)}
                      -t x_g+\frac{\lambda}{1-\lambda}s z_g,\qquad
     S_g=t(x_g-\widehat x_g),\qquad S'_g=s(z_g-\widehat z_g).
$$
则
$$
     \widehat B_g=B_g+S_g-\frac{\lambda}{1-\lambda}S'_g .
$$
按[原图的误差界](drop.md#原图的有界误差)，这些量的所有固定阶矩一致有界。这里中心磁场和张量按 $(tX+sZ)_f$ 平移，减去两个线性项后 $B_g$ 与中心磁场合用的所有矩与原来相同。这个论证也适用于有任一固定 $s$ 的情形。

平方等式 (1) 保持原样。确实其 (3) 由上述平移保持。在 (4) 的证明里，新项 $S'_g$ 与 $Y_h^2$ 正交，因为给定 $r$ 两块独立而 $S'_g$ 条件中心。余下计算只用 $A$ 图自身的角流式和中心磁窗的高斯律。于是由该文的 (2) 和条件收缩，
$$
 \begin{aligned}
     J(r)&= t^2\big(C_r(h,h)-G(h,h)\big)
                   -t\big(m_A(u;r)-tG(f,u)\big),\\
                  \limsup_R\mathbb E_{\mathbb P} J(r)^2&\le C,
                            \qquad t\ge1,\quad s\ge0 .              \tag{2}
 \end{aligned}
$$
这里 $m_A(u;r)=\langle X_u\rangle_{A,r,tf}$。差中用极限的确定中心与原图真实中心等效，因为 $s,t$ 在格距极限固定。对 $d>2$，先只给 $XY$ 平面的振幅，再给 $d$ 维块的振幅。两表都给定时平面内角分布只由前一份决定，因为场在平面中且其余场在 $A$ 外。因此大块的 $J$ 是平面 $J$ 在大块振幅上的条件均值，亦得 (2)。

还要用
$$
        t\operatorname{cum}_r(X_f,Y_h,Y_h)
                            \longrightarrow -\int f p q^2
                                   \quad\text{于 }L^2(d\mathbb P).   \tag{3}
$$
[条件角图的纵横累积量 (2)](conditional.md#结论)的证明对两块场适用。具体对维数 $d$ 取 $\lambda=d/N$，$B_g,S_g,S'_g$ 同上。该证明最后作多项式有界性时，$S_g+Q_g(Y)$ 现在是
$$
    \widehat B_g-(B_g-Q_g(Y))+\frac{\lambda}{1-\lambda} S'_g .
$$
多出的一项在横向正规指数下各偶矩仍有同一上界，按两块条件独立、$\widehat{(S'_g)^{2l}}$ 的一致高矩及纯横向条件矩收敛即可。次数限制与有界性证明中其它各项不变，角配分的解析估计本就在 $A$ 内。先用于第一窗为 $\eta_\epsilon f$ 的三阶式，$\eta_\epsilon$ 在 $f\le\epsilon$ 取零、在 $f\ge 2\epsilon$ 取一，在中间光滑且在 $[0,1]$ 内。撤掉截断时 $S_{(1-\eta_\epsilon)f}$ 的四阶范数上极限趋零，因为对同窗的 $B$ 先用平移公式和二荷矩，再在 $\widehat B-B$ 中给定本块角变量和振幅取期望。乘回 $Y_h^2$ 用八阶磁矩。这就给 (3)。

## 两份边缘的二次费用相同

写 $C_A(r)=m_A(f;r)/t$，$C_B(1-r)$ 为第二块的 $f,f$ 桥质量。按[两份振幅](drop.md#两份振幅)，$r^+,r^-$ 相对 $\mathbb P$ 分别有这两个密度。断言
$$
      \int\big[J(r^+)^2-J(r^-)^2\big]d\mathbb M
          =\mathbb E_{\mathbb P}[(C_A-C_B)J^2]\to0 .                 \tag{4}
$$
先看 $C_A-1$。格距极限后只须估计 $\mathbb E[x_f J^2]/t$。在 $|x_f|\le\sqrt t$ 用 (2)，在其余部分用 Cauchy。由 $J$ 的定义、Jensen 和高斯磁矩，$J$ 的四阶范数至多 $C(1+t^2)$，而 $x_f$ 有高斯尾。

若 $s\to\infty$，$C_B-1$ 项同理需估计 $\mathbb E[z_f J^2]/s$。这里避免用 $t$ 的多项式上界。因为 $J$ 是给定振幅的 $A$ 图函数，完全不随 $s$ 改变，故在格距上极限
$$
       \mathbb E_{t,s} e^{\pm z_f} J^2
               \le e^{1/2}\limsup_R\mathbb E_{t,s\pm1}J^2
               \le C e^{1/2}\qquad (s\ge1).
$$
首式指左侧亦取 $\limsup_R$，常数来自整图在固定场下的磁矩母函数。由 $|z_f|\le e^{z_f}+e^{-z_f}$ 即得所需。若第二块维数至多二且 $d=2$、$s$ 固定，则改用[两块条件磁矩表的独立性](one.md#三四分量的反向权重)。固定 $t,s$ 时 $J^2$ 只用第一块，$C_B$ 只用第二块，故 $(C_B-1)J^2$ 的期望在格距极限为零。

## 在第一份表下读出漂移

固定 $r=r^+$，记 $\nu_{ff}$ 为 $A$ 角图场 $tX_f$ 的普通桥。若在同一张图的 $Y$ 轴另加 $\delta Y_h$，$X_f$ 仍须接到一枚 $tX_f$ 场端。由[指定场腿公式](drop.md#磁化变化的二阶矩)的同一配对，或直接对比 $\delta^2$ 项，
$$
     \int\big[C_r(h,h)-C_{r-T}(h,h)\big]d\nu_{ff}
                        =-t^{-1}\operatorname{cum}_r(X_f,Y_h,Y_h).
$$
这里不接场端的指定桥只用第一色，不会经过任一 $Y$ 标签。再减去纵向的[磁化变化式 (3)](drop.md#磁化变化的二阶矩)，得
$$
    \int[J(r)-J(r-T)]d\nu_{ff}
       =-t\operatorname{cum}_r(X_f,Y_h,Y_h)
                   - C_r(f,u)+\operatorname{Cov}_r(X_f,X_u).
$$
第一项由 (3) 趋于 $\int f p q^2=G(f,u)$，第二项由转角公式 $C_r(f,u)=m_A(u;r)/t$ 趋于其相反数，末项用 $S$ 的界。故整式在 $L^2(d\mathbb P)$ 趋零。乘 $J(r)$ 积分，由 (2) 得
$$
             \int J(r^+)[J(r^+)-J(r^-)]d\mathbb M\to0 .
$$
与 (4) 相减即得差的平方积分趋零。最后用[双大场](drop.md#两份振幅)或[一块大场](one.md#结论)下的 $D_A(u)-W_u\to0$，证明 (1)。

## 源端流的下降

当 $d=2$，记 $K_r(\theta)$ 为[双角图的源端流方差](../rotation/current.md#只扭源边时的物理导数)，取 $q_1=q_2=q,\ \theta=h/f$，在零集取零。则
$$
  K_{r^+}(\theta)-K_{r^-}(\theta)
       =L\!\left(\frac f{\alpha p}(\theta-q)^2+
                             \frac{|\nabla q|^2}{2\pi c\,\alpha}\right)
                            +o_{L^2(d\mathbb M)}(1).
$$
由源端流的表达式、(1) 和[乘积法则](../rotation/energy.md#能量恒等式)即得。左侧按[相位曲率的单调性](../../lee/phase/rayleigh.md#任意偏移的比较)逐图非负。右侧两项分别只在端点相位与其势之比不符处、以及势之比变化处积实走时间。这里的左侧差只改了实际平方半径，场强和端窗没有重采样。

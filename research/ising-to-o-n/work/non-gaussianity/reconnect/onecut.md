# 两个有号反端之间指定一次真实切口的正部

**研究推导，待复核。** 用[同点二次插入](../positive/jet.md)的有限零场铁磁单位球面图和 $(V,S,\theta,H,\zeta)$，固定有限整数 $N\ge3$。本页的一访是同图两条指定桥中第一条的实际时间。两根反端取同一个有号窗，故积分可以为负。这里只控制其正部。

## 有限图

给非负窗 $P,I$ 和实窗 $F$。记
$$
 \begin{gathered}
         G=V(P,I),\quad p=V(P,F),\quad v=V(I,F),\quad
         X=S_P(F,F),\quad s=S(P,I;F,F),\\
         c_0=\theta(P,P),\quad e=\theta(P,F),\quad \theta=\theta(F,F),
             \qquad
         \theta(A,B)=\tfrac12\langle z_I^2\bar z_A\bar z_B\rangle .
 \end{gathered}
$$
沿用[三角配对](../plateau/triangle.md#结论)的记号，取
$$
                 J(F)=\Pi(P,F;\ P,I;\ I,F).
$$
当 $I=\delta_i$ 时，这等于 $\int T_i^1\,d\Pi(P,F;\ P,F)$，见[实际时间切口](../traceaxis/active.md#普通链的绝对时间)。记 $T_P$ 为固定正源 $P$ 后的[第三阶对数导数](../plateau/pencil.md#三阶型与目标)。设 $G>0,\ v=0$，令
$$
              w_0=\frac{T_P(F,F,I)}{2G}\in[0,X].
$$
则对任意 $a>0$，
$$
  \boxed{\begin{aligned}
       2a\big(J(F)-p e\big)
            \le{}& a^2 c_0+|\zeta(F)|
                       +\sqrt X\big(2a |e|+|H(F)|\big)\\
                &+|\theta|\left(w_0+\frac{s X}{aG}\right).
       \end{aligned}}                                               \tag{1}
$$
$H,\zeta$ 由 $\langle z_I^2 e^{x z_P+\bar z_F}\rangle/\langle e^{x z_P+\bar z_F}\rangle=\theta-H(F)x+\zeta(F)x^2+\cdots$ 定义。关键是对 $\theta$ 的那一项只付 $w_0$ 和一个含 $s$ 的余项。用固定常数倍 $X$ 代 $w_0$ 会丢掉后面的平均收益。

## 含两种方向的固定实平移

令 $\omega=e_1+\mathrm i e_2,\ \omega'=e_1-\mathrm i e_2$，取
$$
      \xi=(1+a)e_1+\mathrm i\big((1-a)e_2+2\sqrt a\, e_3\big).
$$
三个方向均自乘零，$\omega\cdot\xi=2a,\ \omega'\cdot\xi=2$。考虑
$$
    Z(x,y)=\left\langle
          \exp\big\{-\mathrm i(x\,\omega\cdot s_P+
                            y\,\xi\cdot s_I-\omega'\cdot s_F)\big\}
                                          \right\rangle .
$$
它有实稳定多项式逼近。确实按[球面实锥](../../continuity/cone-source.md#实铁磁图)，$x,y$ 都沿闭锥正向，而 $F$ 只是稳定变量的**实平移**，无需逐项非负。逼近中每个点可先加一个沿开锥的虚平移再取回边界。恒零情形由 $Z(0,0)=1$ 排除。记下列比值均在 $y=0$，
$$
          R=Z_y/Z,\qquad K=Z_{yy}/Z_y,\qquad Q=Z_{yy}/Z=RK .
$$
在每份非退化的实稳定逼近上，$R,K$ 都把上半平面映到闭下半平面，因它们是关于 $y$ 的对数导数。注意 $Z(x,0)=\langle e^{x z_P+\bar z_F}\rangle$，这是由平面总荷取等。

配对计数给
$$
 \begin{aligned}
             R(x)&=v-u x+w x^2-z_3 x^3+\cdots,
                                      \qquad u=aG+s,\\
             Q(x)&=\theta-\big(2a e+H(F)\big)x\\
                   &\qquad+\big(a^2 c_0+2a(p e-J(F))+\zeta(F)\big)x^2
                              +O(x^3).
 \end{aligned}                                                       \tag{2}
$$
事实上固定一枚 $\xi$ 后，它接一枚 $P$ 的项为
$$
      -a x\left.\partial_I\log
                    \langle e^{z_P+\bar z_B}\rangle\right|_{B=xF} .
$$
其余项是 $a=0$ 时的 $R$。对两枚 $\xi$，都接 $F$ 的项是 $a=0$ 的 $Q$。都接 $P$ 时最低次为 $a^2 x^2 c_0$。各接一枚时，按本页所取 $-\omega'\cdot s_F$，来自 $P$ 的系数为 $-\mathrm i$，来自 $F$ 为 $\mathrm i$，两枚标记本身给 $(-\mathrm i)^2$。因此分子最低两次为 $-2a x e-2a x^2 J(F)$。第二项有两种 $\xi$ 编号、两种 $P$ 编号和两种 $F$ 编号，除以 $(2!)^2$ 后只余二。除去 $Z(x,0)$ 再加 $2a x^2 p e$。这证明 (2)。

## 零点本身有一枚极点

以下的倒数根估计在有限逼近上完成，再取极限。$Z(x,0)$ 的零点倒数平方和趋于 $X$。对 $R$ 的实轴简单极点取留数，或者直接将多变量稳定多项式在实边界取对数导数，每枚留数非负，一次多项式的斜率非正。因此
$$
                0\le z_3\le u X,\qquad w^2\le u z_3 .              \tag{3}
$$
确实 $u,w,z_3$ 是正权下零、一次、二次矩，权为留数乘极点倒数平方，一次项的负斜率放在零，矩变量取负极点倒数。把同一估计分别用于 $a=0$ 和只留 $\xi$ 接 $P$ 的方向，得
$$
            z_3\le a T_P(F,F,I)/2+s X,\qquad 0\le w_0\le X .
$$
后一方向可直接取 $\xi=\omega'$。这一步不取两份上界的差。

由 $v=0$ 及 $u>0$，$R$ 在零处有简单零点。$K=Q/R$ 在此至多有一阶极点。展开为
$$
               K=-\frac{\theta}{u x}+r_0-Bx+O(x^2),\qquad B\ge0 .
$$
非负性可直接在极限解释。$K$ 在开上半平面虚部非正，去掉零点的主部后仍然如此。具体地，取零点附近一个小圆，使 $Z(x,0)$ 在其闭盘内无零，而 $Z_y(x,0)$ 在盘内只有这个简单零点。充分好的有理逼近在盘内也恰有一枚实零点，可能为可去极点。减去这一枚极点的留数分式后，其余实轴极点留数仍非负，实一次项斜率非正。留数和位置由小圆上的一致收敛传递，撤去该项后的解析函数亦在更小闭盘上一致收敛。这就给出 $B\ge0$。若 $\theta=0$，上述留数取零。

记 $Q_j=[x^j]Q$。由两式相乘，
$$
          Q_2=u B-\frac wu Q_1+
                         \theta\left(\frac{z_3}u-\frac{w^2}{u^2}\right).
$$
用 (3) 及 $u\ge aG$ 得
$$
               Q_2\ge-\sqrt X\,|Q_1|
                            -|\theta|\left(w_0+\frac{s X}{aG}\right).
$$
代入 (2) 得 (1)。此处 $u B$ 的符号只给 $J$ 的一侧。

## 壳内切口的平均

现在用[二进段的参数 (7)–(8)](../positive/jet.md#二进段内的格点平均)，其中 $s$ 改回大半径，有限图上记作 $s$ 的四腿量在本节写作 $s_i$。三维最近邻、偶周期磁化率端点 $\beta_*$ 及 $\limsup R g_R>0$，先取热力学极限。取相同的 $t,r,s,m,\nu,U,W,D,c,X_*$，另令 $P$ 支在 $Q_{t/1000}$，而 $i$ 的概率 $\pi$ 支在 $t/2\le|i|_\infty\le t$，仍要求高度 $O(t^{-3})$。写 $I=\delta_i,\ q=t\pi$，下标 $i$ 表所用的切点。要求
$$
                    t b_t\lesssim c .
$$
这里 $b_t^2=\langle z_0^2\bar z_{te_1}^2\rangle$，$c=\theta_0(U,U)\asymp r b_r$。例如 $r/t$ 在 $m^{-1}$ 和 $m^{-C}$ 之间时这项由[相邻振幅的对数差 (1)](../plateau/drift.md#结论)及 Cauchy 得到，只须将可和列加入该页 $\eta^2$ 和向前固定步数的平移。事实上所经的步数为 $O(\log(1/m))$，对数差之和为 $O(\sqrt{m\log(1/m)})$。

记
$$
        X=S_P(D,D),\qquad
        Y=\frac{|\theta_0(D,D)|}{c},\qquad
        X_*=m^{3/4}+X+Y .
$$
则对任意 $\delta>0$，
$$
       \boxed{\qquad
         t\,\mathbb E_\pi [J_i(D)]_+
              \le c\left[C_\delta m^{3/4}
                +\big(\delta+C S_P(q,q)^{1/4}\big)X_*\right].
                  \qquad}                                           \tag{4}
$$
更精确地，最后的 $S_P(q,q)^{1/4}X_*$ 可换为 $S_P(q,q)^{1/4}\sqrt{XY}$。该项适用于 $q$ 的亏损在此前已被限制在一个小常数以内的段。这里还没有从右边去掉 $Y$。

### 逐点消去一次响应

以
$$
                F_i=D-\frac{V(I,D)}{V(I,U)}U
$$
保证 $V(I,F_i)=0$。因 $V(0,D)=0$，将 $I$ 移回原点后按正窗的平移误差有 $|V(I,D)|\lesssim t/r\le m$，且 $V(I,U)=1+O(m)$。同样 $|V(P,D)|\lesssim m$，故
$$
        |p_i|=|V(P,F_i)|\lesssim m,\qquad
        S_P(F_i,F_i)\lesssim X+m^2.
$$
另外有 $G_i=V(P,I)\asymp 1/t$。由[近端及远端三点 (3)](../twoplane/regular.md#结论)，
$\theta_i(P,P)\lesssim b_t/t\lesssim c/t^2$，且 $\theta_i(P,U)\lesssim b_t$。有
$$
              |e_i|=|\theta_i(P,F_i)|\lesssim b_t\sqrt m
                                             \lesssim c\sqrt m/t .
$$
为证，局部净一荷 $z_i^2\bar z_P$ 在六张距原点 $2^5t$ 的面上反射范数至多 $C b_t/\sqrt t$，见[一访 (3)](relative.md#正牛顿分支的一访下界)的证明。由[近面传到远面](../../continuity/prediction.md#结论)移至 $r/2$ 面后至多 $C b_t/\sqrt r$。再用[局部通量 (6)](../arrival/weight.md#读出盒缝的局部函数)，未作磁规范时的差至多 $C b_t\sqrt m$。两个规范分母的差也至多 $C\sqrt m$，改成 $F_i$ 的额外误差只付 $C m b_t$。

可在二进段估计中对 $F_i$ 使用 (6)，即
$$
 \begin{aligned}
        |\theta_i(F_i,F_i)|&\lesssim c(Y+m),&
        \mathbb E_\pi s_i&\lesssim m,\\
        \mathbb E_\pi |H_i(F_i)|&\lesssim c\sqrt{X_*}\,m^{3/4},&
        \mathbb E_\pi\sqrt{|\zeta_i(F_i)|}
                              &\lesssim\sqrt{c X_* m^{3/4}}.
 \end{aligned}                                                       \tag{5}
$$
其中 $s_i=S(P,I;F_i,F_i)$。具体对[该页 (4)–(5)](../positive/jet.md#平均后出现的四分之三次幂)把 $D$ 换成 $F_i$。两窗的 $\theta_i$ 误差为 $O(cm)$。对 $s_i$ 用半范数三角，$H_i$ 的正次系数由平移参数 $y$ 更改 $O(m)$ 得到，仍由原正次系数控制。由此按表中同一 $X_*$ 应用该页 (6)。又由[一访上界 (1)](clock.md#结论)，
$$
                   |J_i(F_i)-J_i(D)|\lesssim m b_t .
$$
确实各项可用正窗 $U+W$ 同时支配。若要估计带两种不同尺度的正和，可把该页一次时间的证明直接用于 $U+W$。所需 $\theta_i(U+W,U+W)$ 至多 $C t b_t$，各同窗项用普通三点估计，异窗项用 $C s g_s r b_r\lesssim t b_t$。

### 优化两个一次项

令 $l=a/t$，使得 $aG_i\asymp l$。定义
$$
       D_i=\frac{|\zeta_i(F_i)|+\sqrt{X_*}|H_i(F_i)|}{c}
                      +(Y+m)\,\frac{T_P(F_i,F_i,I)}{2G_i}.
$$
用 (1) 和上面的估计，得对每份 $i$ 及一切 $l>0$，
$$
          \frac{t}{c}[J_i(F_i)]_+
              \lesssim l+\sqrt{mX_*}+\frac{D_i}{l}
                                     +\frac{s_i X_*^2}{l^2}.
$$
选 $l=\sqrt{D_i}+(s_i X_*^2)^{1/3}$，零值用极限。由 (5) 只需估计 $D_i$ 的末项。对每个 $I$，$T_P(\cdot,\cdot,I)$ 半正定，且由 $w_0$ 的上界，
$$
       T_P(F_i,F_i,I)\le 2T_P(D,D,I)+C m^2 G_i S_P(U,U).
$$
平均并用[三阶型的估计 (2)](../plateau/pencil.md#三阶型与目标)，有
$$
       \mathbb E_\pi\frac{T_P(F_i,F_i,I)}{2G_i}
                   \lesssim T_P(D,D,q)+m^2
                   \lesssim X\sqrt{S_P(q,q)}+m^2 .
$$
因此 Cauchy 和 (5) 给出
$$
       \frac t c\,\mathbb E_\pi[J_i(D)]_+
            \lesssim \sqrt{m^{3/4}X_*}+(mX_*^2)^{1/3}
                                   +S_P(q,q)^{1/4}\sqrt{XY}.
$$
这里 $S_P(q,q)\lesssim1$ 由 $V(P,q)\lesssim1$。前两项用 Young 得 (4)。本页的有号结论没有把带差窗的桥表当成正测度。

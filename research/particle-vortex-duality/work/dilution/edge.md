# 正平台的谱边与距离费用的次项

**分析定理，研究推导待复核。** 固定原 GG 的连续参数，设[物理恒源平台](../current/width.md#结论)半宽 $h=h_*>0$。记
$$
         F(s)=A(s e_1)-hs\qquad(s\ge0).
$$
它非负凸，$F(0)=F'_+(0)=0$。使用[真实单位对有限部分](../match/part.md#单点减除)的极小值 $M(D)$，两点为 $0,D e_1$，$D>0$。记 $H(D)=M(D)-hD$。由[距离导数](smooth.md#结论)，$H$ 凹、非降，$H'(\infty)=0$。

## 结论

固定任意 $c>0$。存在加法常数 $K$，使 $D\ge4$ 时
$$
 \boxed{\quad
    H(D)+K\ \asymp\
       1+\inf_{0<s\le c}
          \left\{ D\frac{F(s)}s+
                   \int_s^c\frac{\sqrt{F(u)}}{u^2}\,du \right\}.
 \quad}                                                            \tag{1}
$$
常数允许依赖物理参数和 $c$。从而[绝对质量带费用](spectral.md#不除以二点的能带)在谱边 $x=h$ 有
$$
 \boxed{\qquad B(h)<\infty
        \quad\Longleftrightarrow\quad
                     \int_0^c\frac{\sqrt{F(u)}}{u^2}\,du<\infty .
 \qquad}                                                           \tag{2}
$$
这里 $B(h)=\Theta+\lim_{D\to\infty}H(D)$ 是大荷谱率在边缘的值。即使其有限也不能推出任一固定荷的不变质量在该点有原子。

例如在 $s\downarrow0$ 有 $F(s)\asymp s^p$，$p>1$，则
$$
 \begin{array}{c|c|c}
    & H(D),\quad D\to\infty & B(h+\delta),\quad\delta\downarrow0\\ \hline
    1<p<2&\asymp D^{(2-p)/p}&\asymp\delta^{-(2-p)/(2(p-1))}\\
    p=2&\asymp\log D&\asymp\log(1/\delta)\\
    p>2&\text{有限极限}&\text{有限极限}.
 \end{array}                                                       \tag{3}
$$
第一行还有 $M'(D)-h\asymp D^{2/p-2}$。原点有真实线性段，即磁压强在平台右端的右导数非零时，(2) 同样给有限值。临界的二次幂若改为 $F(s)\asymp s^2\log^{-\eta}(1/s)$，则边缘有限恰在 $\eta>2$。这些是可检验的条件分支，未预设 GG 的起压类型。

## 余项和有向长度

对任一有限费用场 $v$，记 $\Omega$ 为两个单位球的外部，$x=(t,y)\in\mathbb R\times\mathbb R^2$，$v=(v_1,v_\perp)$。使用 $h>0$，$v$ 可积，故
$$
      \int_{\mathbb R^2}v_1(t,y)\,dy=\mathbf1_{(0,D)}(t)
                                                 \quad\text{几乎处处}.
$$
这由散度方程先在横向截断再趋无穷，最后用可积性排除常数。两单位球内分别写 $v=g+w$，$g$ 是各自的带号 Coulomb 端，$w$ 无散。由[球内超额 (3)](smooth.md#端内的改进估计)，超额从下控制 $c_1\int |w|^2-C_1$。因 $g$ 可积，Cauchy 不等式给某个 $K$ 使
$$
 \mathcal I(v)-hD+K
     \ \ge\ 1+\int_\Omega F(|v|)+
                     h\int_{\mathbb R^3}(|v|-v_1).
                                                                    \tag{4}
$$
实际只须球内超额加固定常数控制 $h\int_{\Omega^c}|v|$。此处保留 $|v|-v_1$ 的系数，没有丢成一个较小的正常数。

## 下界

取 $c=1/(8\pi)$，记
$$
       q(R)=\frac{F(c/R^2)}{c/R^2},\qquad
       U(R)=\int_1^R\sqrt{q(r)}\,dr\qquad(R\ge1).
$$
$q$ 有界、连续、非增并趋零。由 $s=c/R^2$，(1) 右边与
$$
                   1+\inf_{R\ge1}\{Dq(R)+U(R)\}
                                                                    \tag{5}
$$
可比。$c$ 换成任意正常数也不影响可比性。确实改变积分上限只加有界项，超过较小上限的试值 $s$ 可截到该上限，第一项不增。

定义
$$
               R(t)=1+\int_{x_1<t}|v_\perp(x)|\,dx .
$$
对几乎处处 $0<t<D$ 有
$$
             \int_{|y|\le2R(t)} |v_1(t,y)|\,dy\ge\tfrac12 .       \tag{6}
$$
事实上可对全部正有理 $r$ 同时把 $\chi_r(y)=(1-|y|/r)_+$ 代入散度方程并积分至 $t$，得到
$$
          \int \chi_r(y)v_1(t,y)\,dy
                =1+\int_{x_1<t}\nabla\chi_r\cdot v_\perp
                \ \ge 1-(R(t)-1)/r.
$$
由光滑近似及可积性可用该 Lipschitz 测试，再由有理 $r$ 逼近 $2R(t)$ 得 (6)。这一界允许任意回流。在 $1<t<D-1$ 的整片上用凸性和 (6)，
$$
      \int F(|v(t,y)|)\,dy\ge
                     4\pi R(t)^2 F(c/R(t)^2)=q(R(t))/2 .
$$
另一方面由逐片三角不等式，在 $0<t<D$ 有
$$
          \int (|v|-v_1)\,dy\ge\sqrt{1+R'(t)^2}-1.
$$
$t<0$ 时右边可换为 $R'(t)$。故 (4) 控制 $R(1)$ 及
$$
      \int_1^{D-1}\left[\min\{R'(t)^2,R'(t)\}+q(R(t))\right]dt .
$$
因 $q$ 有界，括号控制 $\sqrt{q(R)}R'$。置 $R_*=R(D-1)$，用 $U(R(1))\lesssim R(1)$ 及 $q(R(t))\ge q(R_*)$，立得 (5) 下界。

## 上界

给任意目标 $R_*\ge1$，从 $t=1$ 起取 $R(1)=1$、$R'(t)=\sqrt{q(R(t))}$，到达目标或 $q=0$ 即停，最迟用到 $t=D/2$。可在 $q>0$ 区间按分离变量构造。后半段作镜像 $R(t)=R(D-t)$。取固定足够大 $L$，在 $1<t<D-1$ 置 $r(t)=L R(t)$，用截面均匀的流
$$
       \rho(t,y)=\frac{\mathbf1_{|y|\le r(t)}}{\pi r(t)^2},\qquad
                v=(\rho,\rho\, y\,r'(t)/r(t)).
$$
每个单位圆盘点沿 $y(t)=r(t)y_0$ 移动，故满足连续性方程，穿过截面的积分为一。取 $L$ 使 $\sqrt{1+L^2q(1)}/(\pi L^2)\le c$，即有 $|v|\le c/R^2$。每片按 $F(s)/s$ 的单调性及 $\sqrt{1+u^2}-1\le u^2/2$ 得
$$
           \int [A(v)-h v_1]\,dy
                      \le C[q(R(t))+R'(t)^2].
$$
扩张段积分至多 $C' U(R_*)$，停止段至多 $C' D q(R_*)$。若未到目标便 $q=0$，停止段也不收费。

两端以固定费用封口。例如在 $0$ 端先截断单位点的 Coulomb 场于半径 $1/2$ 内，得散度 $\delta_0-\xi$，$\xi$ 为光滑概率密度。另取 $t<1$ 且接近 $1$ 的直圆柱，轴向密度为半径 $L$ 的均匀盘乘 $\psi(t)$，$\psi$ 从零增至一，到 $t=1$ 接上原圆柱。两项的内部散度误差 $-\xi+\psi'(t)\rho(1,y)$ 有界且紧支在 $t<1$，总和零。在固定盒上沿三个坐标逐次积分减去各坐标平均，取有界紧支场抵消即可。具体地，求散度为 $f$ 的场时先沿第一坐标积分 $f-\chi(x_1)\int f(u,y)du$，其中 $\chi$ 为该坐标区间内单位积分光滑函数。余下两坐标同理，最后的总积分项恰为零。另端反射取反。修正场在点处有界，故球内超额有限。点附近及直柱初末各段只用固定费用。合并即得 (1)。

若积分发散，则任何使 (1) 右边有界的 $D\to\infty$ 试值必满足 $F(s)/s\to0$。积分发散已排除任意正长度线性段，故 $s\to0$，与积分项有界矛盾。若积分收敛则 $s\downarrow0$ 即得共同上界，证 (2)。

最后 $F(s)\asymp s^p$ 时，$q(R)\asymp R^{2-2p}$。前两行分别以 $R=D^{1/p}$、$R=\sqrt D$ 作试值。第一行再按 $R\ge D^{1/p}$ 与否分开作下界，第二行按 $R\ge D^{1/4}$ 与否分开即可。第三行直接用 (2)。谱边一列对 $\Theta+\sup_{D>0}\{H(D)-\delta D\}$ 代入双边界优化即得。第一行的斜率上界用 $D/2,D$ 的弦，斜率下界取 $D,L D$ 的弦，固定 $L$ 充分大使后者两项的幂次界严格分开。

# 对每个磁点对先将全格真键响应逐项取绝对值

研究推导，待复核。三维最近邻零场，固定有限 $N\ge2$，逆温在正紧集。取可和点的偶周期极限，$G(x)=\langle s_0\cdot s_x\rangle$ 按点积归一。记
$$
 g(l)=G(le_1),\quad s=\sum_xG(x),\quad
 d=1\vee |x|_\infty,\qquad X_d=\sum_{|y|_\infty\le d}G(y).
$$
写 $H=1+p''(\beta)$，$K=K_0(\beta)$ 为[二阶差商上确界](contrast.md#实方向上的估计)，$H\lesssim K$。对磁点对 $0,x$ 置
$$
 b_e(x)=\operatorname{Cov}(s_0\cdot s_x,E_e),\qquad T(x)=\sum_{e}|b_e(x)| .
$$
这里是全格每条真实最近邻键的响应。将键按离两磁点的最短最大范数距离加一 $r$ 分成 $r<C_*d$ 与其余两部分，$C_*$ 为充分大的固定常数。

## 结论

有
$$
 \boxed{\begin{aligned}
 T_{\rm 近}(x)&\lesssim \sqrt{K G(x) X_d},\\
 T_{\rm 远}(x)&\lesssim \sqrt{H g(d)\,s},\\
 \sum_x T(x)^2&\lesssim K s^2 .
 \end{aligned}}                                                     \tag{1}
$$
因此[同温二次型 (5)](../targetclock/quadratic.md#可和处的实际斜率)的位移平方和在将 $H$ 换成 $K$ 后，允许对每个磁点对**分别**选择一整张任意号表，并在任何有限或无限子集求和。近部保留点积本身。远部只读同温比热，也有下面的逐壳交叠界。这里不假设各真键响应有共同符号。

## 远部保留两份真实谱

以下 $t$ 按二幂取值。用[真键的反射范数 (2)](../targetclock/energy.md#保留平方和的逐点估计)，距真键至少 $ct$ 的任一坐标整面对其中心化预测的二范数至多 $B(t)$，且
$$
                    \sum_t t^3 B(t)^2\lesssim H .
$$
这一步用可和点处[零场能量和等于压强曲率](../pressure/remainder.md#立方体的全部线性组合)。对磁核则有
$$
                   \sum_{t\le L}t^3 g(t)\lesssim X_L .              \tag{2}
$$
说明 (2) 的证明以避开非轴位移的下界。取[轴点附近的步差](../../../ising-to-o-n/work/periodic-threshold/chord.md)中的小邻域平均。该段的反射步差只用谱收缩和 $G(v)\le g(|v|_\infty)$，不需发散假设。将其中平均的点限在 $Q_t$ 内、距 $t e_1$ 至多 $\eta t$，有
$$
        t^3g(t)\le C\eta^{-3}\sum_{t/2\le|v|_\infty\le t}G(v)
                       + C\eta\, t^3 g(\lfloor c_0 t\rfloor)
$$
于大 $t$。把末项的轴距降为不超过它的最大二幂，乘上固定常数后是更小一档。先固定 $c_0$，再选小 $\eta$，二进求和吸收，有限小半径可用 $G(0)=1$。这证明 (2)。

当 $t\le r<2t$、$t\ge C_*d/2$，在键与磁点对间沿最大坐标取中间的过点平面反射。两点 $0,x$ 及其镜像 $0',x'$ 形成两团，任何跨团点积至多 $g(\lfloor c t\rfloor)$。磁点积的中心化预测二范数平方是
$$
             \operatorname{Cov}(s_0\cdot s_x,s_{0'}\cdot s_{x'}).
$$
写 $A=g(\lfloor ct\rfloor)$。该协方差的绝对值至多
$$
                       C[G(x)A+A^2]\le C g(d) A .                  \tag{3}
$$
事实上取[三种收缩 (2)](../targetclock/quadratic.md#三种收缩)的 $S$，四个位置缩记为 $i,j;k,l$，前两处为第一团。用单实色归一的正交亏损
$a(ij;kl)=S(i,k;j,l)+S(i,l;j,k)-S(i,j;k,l)$。
前两项各至多 $C G(x)A$，末项至多 $C A^2$。点积协方差等于 $-N^2a(ij;kl)$ 加两种跨团指定实配对各乘 $N$，后两项由[四点配对和 (5)](../disorder/mixed.md#从混合荷读出普通键)至多 $C A^2$。这些收缩也适用于 $N=2$，配对和只用 $S(\cdot,\cdot;i,j)$ 的半正定性。最后一步用轴值不增，取 $C_*$ 保证 $\lfloor c t\rfloor\ge d$。

因此逐壳有
$$
 \boxed{\quad
   \sum_{e:t\le r<2t}|b_e(x)|
           \lesssim \sqrt{g(d)}\,
              [t^3g(\lfloor ct\rfloor)]^{1/2}[t^3 B(t)^2]^{1/2}.
       \quad}                                                       \tag{4}
$$
只用反射 Cauchy 和壳中键数。对两份非负表作 Cauchy，按 (2) 及比热平方和相加得到 (1) 的远部。尤其若要远部达到该量级，磁核与能量预测的两份归一化谱预算必须在同一批半径上保留共同质量。

## 近部保留原点积

固定 $x\ne0$，取 $a_d=X_d/d^3$。用[每壳的投影分组](../targetclock/holder.md#一张表在同一个空带内)及[壳上的实割线](../pressure/shear.md#一壳的两个估计)，这里只改成真实键并保留起始值。具体地，每一档 $t\lesssim d$ 中按空带分为固定多组，每组的任意支撑函数 $F$ 满足
$$
        |\langle (s_0\cdot s_x)F\rangle|\le C\sqrt{a_t a_d}\,\|F\|_2 .
$$
对组内取任意 $|v_e|\le1$，$V=\sum v_e E_e$。在变量 $w$ 上函数
$$
    \mathcal F(w)=\left\langle(s_0\cdot s_x)
                 e^{\sum_e \beta(e^{w v_e/\beta}-1) E_e}\right\rangle
$$
取对数为凸函数，由实配对展开逐系数非负。对 $0<u\le c$，用[真键实指数矩 (2)](contrast.md#实方向上的估计)及
$\sum_e|\beta(e^{\pm u v_e/\beta}-1)\mp u v_e|\lesssim u^2 t^3$，得到
$$
         e^{\mp u\langle V\rangle}\mathcal F(\pm u)
                   \le C\sqrt{a_t a_d}\, e^{C K u^2t^3}.
$$
由零处切线，取 $u=\sqrt{\mathcal L/(K t^3)}$，其中
$\mathcal L=1+\log_+(a_d/G(x))+\log_+(d/t)$。因 $a_t/a_d\lesssim\max\{1,(d/t)^3\}$，
$$
         \sum_{e:t\le r<2t}|b_e(x)|
                  \lesssim G(x)\sqrt{K t^3\mathcal L}.             \tag{5}
$$
若所选 $u>c$，直接用[指定配对的单边计数](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)给 $C t^3 G(x)$，仍被右侧控制。按二进相加，由 $G(x)\lesssim a_d$ 以及 $u(1+\log_+(1/u))\lesssim1$ 于有界正区间，得到 (1) 的近部。

最后 $X_d\le s$，而 $\sum_x g(1\vee|x|_\infty)\lesssim s$ 由 (2)。两部分分别平方求和即得。$x=0$ 时响应全为零。这个估计还未把近部费用从 $K$ 降为 $H$，也没有将 $T(x)$ 的位移一次和控制到磁化率单调所需的量级。

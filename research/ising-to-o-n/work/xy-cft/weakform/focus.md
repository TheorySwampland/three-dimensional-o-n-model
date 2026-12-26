# 一枚固定输入的锥模割线与正时极限

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$ 只取 [W](../normalization.md)。写
$$
      H=P_u,\quad p=P_v,\quad Q=P_{y^2},\qquad
          V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q .
$$
按[抛物线的精确速度](../modular/oscillator.md#算子域)记 $H[e^{-itQ}v]=H[v]+t L[v]+t^2 Q[v]$，$L$ 在 $V$ 为连续 Hermitian 形式。令 $G_s$ 实现 $(u,v,y)\mapsto(e^{2s}u,v,e^s y)$，取
$$
    A_b=e^{-ibH}e^{-iQ/b},\qquad U_b(s)=A_{be^{-s}}^* A_b,\qquad
                          W_b(s)=G_s U_b(s)\qquad(b>0,\ s\ge0).
$$
$A_b$ 把右楔移至尖端在原点、截面 $u=-b$ 的[外截锥](../atlas/detector.md#结论)。

## 一个有限比值的检验

取 $0<\theta<1$。只对一组固定的 $\mathcal C\subset V$，要求它在 $\operatorname{Dom}\sqrt H$ 图范数中稠密，假设每个 $v\in\mathcal C$ 有
$$
 \boxed{\qquad
    \liminf_{b\downarrow0}
     \frac{Q[e^{-i\theta b H} e^{-iQ/b}v]
          -(1-\theta)^2 Q[v]+\theta(1-\theta)b L[v]}
                    {\theta^2 b^2}
                         \ \le\ H[v] .
       \qquad}                                                       \tag{1}
$$
每个向量可沿自己的序列，不要求随 $b$ 改变的测试或误差速率。特别可用右楔中有界、紧支、庞加莱群光滑的局域制备 $A\Omega$。由[楔内高矩](../pairball/moment.md#微分后的制备)它们在 $V$ 中。它们的 $\sqrt H$ 图稠密性只需先用右楔循环性及小支撑群平均在原空间逼近，再沿 $u$ 正方向作光滑紧支时间平均。固定时间核从 Hilbert 空间有界到 $\sqrt H$ 图域，撤去时在图域内强趋恒等，且仍为同类制备。不需要它们是 $Q$ 的图核心。此检验加上[二进压强前缀均值有界](../entropy/mean.md)就给全阶磁矩共形，证明续见[平均收缩的预解式](average.md)及[从平均收缩到平移分裂](division.md)。下文从 (1) 得到一族只在平均后收缩的等距楔端同态。未从 W 证明 (1)。

具体地，令 $T=-\log(1-\theta)$，$d\mu(s)=e^s\,ds/(e^T-1)$ 于 $[0,T]$。等价地可把 (1) 替换为
$$
               \liminf_{b\downarrow0}
                   \int_0^T H[W_b(s)v]\,d\mu(s)\le H[v].
                                                                    \tag{2}
$$
以下证明在 (2) 中把 $\mu$ 改为该段上任一有严格正密度下界的概率也适用。则 $U_b(s)$ 在每个紧正时间段上强一致收敛于强连续等距半群 $U_s$。$W_s=G_s U_s$ 亦为等距半群，给右楔和反楔上的保真空正规端同态，与 $G_r$、模推进、$p,k=P_y$ 和所有光面位移 $U_f=e^{-iP_f}$ 交换，且
$$
          \boxed{\qquad
                \int_0^T H[W_s v]\,d\mu(s)\le H[v]
                          \qquad(v\in\operatorname{Dom}\sqrt H).
                \qquad}                                            \tag{3}
$$
在 $v\in V$ 时 $U_s v\in L^2([0,T],ds;V)$，有沿 $V$ 到其对偶的弱导数
$$
                  \frac d{ds}\langle w,U_s v\rangle
                            =-iL(w,U_s v)\qquad(w\in V).
                                                                    \tag{4}
$$

## 为什么是割线

对 $x\in V$ 记 $q(r)=Q[e^{irH}x]$，$q'(r)=L[e^{irH}x]$。这只用[余弦传播与位置的一阶界](curvature.md#把下界用在整条平移轨道上)，先在该处光滑测试上求导再按 $V$ 图逼近；此处不需要曲率假设。由相位公式
$$
      r^2 H[A_r^*x]=q(r)-r q'(r)+r^2 H[x],\qquad
      H[A_r^*x]=\frac d{dr}\big(rH[x]-q(r)/r\big).
$$
括号内正是[锥模生成元](../coboundary/mellin.md#将截面向过去送)中扣掉共同楔推进的部分，改用外楔交时 $Q$ 取外二次矩，这也可直接按 $A_r$ 共轭模推进计算。只用这个二次形式的差，不要求每个输入都在推进域中。

取 $x=A_b v,\ a=b e^{-T}$。由 $G_{-s} H G_s=e^{-2s}H$，有
$$
 \begin{aligned}
     \int_0^T e^s H[W_b(s)v]\,ds
          &=\frac1b\int_a^b H[A_r^*x]\,dr\\
          &=\frac1b\big((b-a)H[x]-q(b)/b+q(a)/a\big).
 \end{aligned}
$$
代入 $H[x]=H[v]+L[v]/b+Q[v]/b^2,\ q(b)=Q[v]$ 并除以 $e^T-1$，就是 (1) 中取下极限前的商。因 $rH[x]-q(r)/r$ 对 $-1/r$ 的导数为 $r^2H[A_r^*x]$，(1) 比较的是这条割线与右端切线。若在每个 $b$ 对所有输入要求无误差上界，换元 $w=e^{-iQ/b}v$ 后就是
$$
       Q[e^{-i\theta bH}w]\le Q[w]-\theta b L[w]+\theta^2 b^2 H[w].
$$
于是对 $b$ 趋零取二阶差可得[完整的反向曲率上界](onto.md)。该上界也给这条无误差不等式，先在余弦平滑试验上对时间二阶导数积分，再作图逼近即可。固定 $v$ 的 (1) 没有要求这份一致性。

## 两条轨道的配对

每个 $b>0$，$U_b(s)$ 在 $V$ 上强连续，在 $V^*$ 有弱导数
$$
          \frac d{ds} U_b(s) v
                      =-i(L+b e^{-s}H)U_b(s)v.                     \tag{5}
$$
确实 $e^{irH}$ 和 $e^{itQ}$ 都保持 $V$ 且图强连续，前者用上述一阶界，后者用相位公式和图弱连续性。各自的导数是从 $V$ 到其对偶的形式。对 $A_r=e^{-irH}e^{-iQ/r}$ 两槽求导，得 $A_r^* A'_r=-i(H+L/r)$，其中两个 $Q/r^2$ 抵消。用 $r=be^{-s}$ 即得 (5)。此计算只在 $V$ 中乘酉及用其对偶作用搬动形式，导数也可在两槽配对内逐因子取差商。对后文所用的 $V$ 值平方可积、弱导数在 $V^*$ 中平方可积的连续 Hilbert 轨道，内积的乘法法则仍然成立；在开区间先按时间平滑，用两份平方可积性通过分布导数，再用连续性读端点。

对 $v\in V$，令 $z_b(s)=U_b(s)v$。由 (5) 及 $|L[z]|\le2\sqrt{H[z]Q[z]}$，有
$$
 \begin{aligned}
  \big|\langle z_b(s),z_c(s)\rangle-\|v\|^2\big|
            &\le |b-c|\int_0^s e^{-r}\sqrt{H[z_b(r)]H[z_c(r)]}\,dr,\\
   \sup_{0\le s\le T}\big(\sqrt{Q[z_b(s)]}+b\sqrt{H[z_b(s)]}\big)
            &\le C_T\big(\sqrt{Q[v]}+b\sqrt{H[v]}\big).             \tag{6}
 \end{aligned}
$$
首行中 $L$ 正好消去。次行先在
$z_b=e^{iQ/a}e^{-i(b-a)H}e^{-iQ/b}v,\ a=be^{-s}$
用 $\sqrt Q$ 沿平移至多增加 $(b-a)\sqrt{H[e^{-iQ/b}v]}$，再对最外侧相位用 $\sqrt H$ 至多增加 $a^{-1}\sqrt{Q[z_b]}$ 即得。

## 从各自的下极限到同一条强极限

固定 $v\in\mathcal C$，沿一列 $b\downarrow0$ 实现 (2) 的下极限。由密度下界知 $z_b$ 在 $L^2([0,T];V)$ 有界；(6) 首行给 Hilbert 范数下一致 Cauchy。故有连续极限 $z(s)$，在 $L^2([0,T];V)$ 中也弱收敛。由 (5) 在分布上得到 $z'=-iLz$，$z(0)=v$。

现令 $b$ 取任意正数，按 (5) 对 $z_b,z$ 作共同配对，误差至多为
$$
        b\int_0^T e^{-s}|H(z_b(s),z(s))|\,ds .
$$
此量趋零。事实上由 (6) 第二行，被积函数连同前因子由 $C_{v,T}\sqrt{H[z(s)]}$ 控制。在 $z(s)\in V$ 的每个时刻，将第二槽逼近为 $\operatorname{Dom}H$ 向量，逼近误差由同一上界控制。对于固定的算子域向量，$H$ 移到第二槽后用 $\|z_b(s)\|=\|v\|$ 及因子 $b$ 即得零。支配收敛给断言。故 $z_b\to z$ 对全部 $b\downarrow0$ 在 $[0,T]$ 上一致强收敛。没有要求不同向量公用一条好列。

由等距性及稠密性，得到全空间的 $U_s$ 及强连续性。用
$$
                  U_b(s+t)=U_{b e^{-s}}(t) U_b(s)
$$
得半群律及任意紧时间段的强收敛。$G_r$ 和模推进的共轭只把 $b$ 乘固定正因子，故 $U_s$ 与二者交换，$W_s=G_s U_s$ 也是等距半群。由 Fatou 和 (2) 得 (3) 于 $\mathcal C$。再按 $\sqrt H$ 图范数逼近和 Fatou 得到 (3) 全域成立。(4) 先已对 $\mathcal C$ 得到，待核对光面位移后再延拓。

## 两面楔和光面读数

对有界实 Lipschitz 读数 $l$，记 $\mathcal A_l=e^{-iP_l}\mathcal M e^{iP_l}$。由[二次剖面平移](../modular/drift.md#逐步传递剖面)，令 $a=be^{-s}$，则
$$
 \begin{aligned}
 U_b(s)^* \mathcal A_g U_b(s)&\subset\mathcal A_{\tilde g},\\
 \tilde g(y)&=\inf_z\left\{ g(z)+
                  \frac b{a(b-a)}(z-ay/b)^2\right\}\qquad(s>0).
 \end{aligned}
$$
取 $g(y)=l(e^s y)$，有 $\|\tilde g-l\|_\infty\le C_{s,l} b$。将 $g$ 加上 $C_{s,l}b$，即可令 $\tilde g\ge l$。取对易代数并用 $G_s$ 共轭，得到
$$
          W_b(s)\mathcal A_l' W_b(s)^*
                             \subset\mathcal A_{l+C_{s,l}b}' .
$$
右侧只差趋于恒等的光向平移。故按[真空强收敛](semigroup.md#右楔上的端同态)，$W_s$ 在 $\mathcal A_l'$ 上给保真空正规端同态。对固定 $X\in\mathcal A_l'$，可先将右侧常数平移撤去，再在真空上取强极限，最后以对面循环向量集取得强星极限。先用 $l=0$ 的情形。$W_s$ 交织反楔的 Tomita 算子，先在 $\mathcal M'\Omega$ 上由端同态直接计算，再取图闭包。它又与反楔模群交换，故由 Tomita 极分解在模算子平方根的稠密像上与模共轭 $J_W$ 交换，进而在全空间交换。由 $J_W\mathcal A_{-l}'J_W=\mathcal A_l$ 得同一 $W_s$ 也在 $\mathcal A_l$ 上给端同态。

因此 $W_s$ 与每个 $\mathcal A_l$ 的模群交换。确实在 Tomita 算子及其伴随的代数核心上，$W_s$ 分别交织两者，由闭包延至各自的域，故交织模算子及其预解式。用[同一光面上的模群差](../action/horizon.md#结论)，得到与 $U_l$ 交换，继而按谱逼近对一切连续至多二次增长的剖面成立。这里有界 Lipschitz 剖面的公式由折线一致逼近或局部一致逼近加共同上界取得。

$p$ 已与每个近似酉交换。对横移可在 $p>0$ 上拆出 $H_Y=k^2/(4p),\ Q_Y=pY^2$ 的一维因子。该因子上 $L_Y=i(Y\partial_Y+1/2)$，$U_b(s)$ 的横向部分为
$$
                   e^{-isL_Y}e^{-ib(e^s-1)H_Y}.
$$
在各 $p$ 纤维的 Schwartz 空间代入 (5) 即可验证，因 $e^{isL_Y}H_Y e^{-isL_Y}=e^{2s}H_Y$，再作强延拓。$G_s$ 撤掉第一项，第二项本来就与 $k$ 交换，故 $W_s$ 与 $k$ 交换。以上性质由半群律延至所有正时间。

## 只按能量图逼近

最后验证 (4) 的全域延拓。选第一槽 $w$ 有界 $Q$ 支撑且由[余弦平滑](curvature.md#把下界用在整条平移轨道上)取得任意阶 $H$ 矩，这些向量在 $V$ 图稠密。$Hw$ 仍有界 $Q$ 支撑，且 $Qw\in\operatorname{Dom}\sqrt H$，因为可在支撑外把 $Q$ 作为 $\sqrt Q$ 的光滑有界截断，见[根号相位](../modular/oscillator.md#根号的有限传播)。所以
$$
              L(w,u)=i\big(H(Qw,u)-\langle QHw,u\rangle\big)
                                  \qquad(u\in V).
$$
先在两槽都有界 $Q$ 支撑时取相位的一次导数，再按 $V$ 连续性延拓。因此固定这样的 $w$，右边只用 $u$ 的 $\sqrt H$ 图范数即可控制。

对 $v\in V$，取 $v_n\in\mathcal C$ 只按 $\sqrt H$ 图范数趋于 $v$。由 (3) 得 $U_s v_n\to U_s v$ 在 $L^2([0,T];\operatorname{Dom}\sqrt H)$ 中成立，所以对已选 $w$ 可在 (4) 的分布等式取极限。另一方面 $W_s$ 与 $Q$ 交换，故 $Q[U_s v]=e^{-2s}Q[v]$，于是极限本身在 $L^2([0,T];V)$ 中。再将第一槽按 $V$ 图范数逼近即可得到完整的 (4)。

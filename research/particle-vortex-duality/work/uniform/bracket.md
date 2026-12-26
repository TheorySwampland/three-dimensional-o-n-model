# 规则格上所有电荷与实磁通母函数的冻结夹逼

**研究推导，待复核。** 保持[普通齐次标量 Maxwell 格点作用](../lattice/maxwell.md#有限环面和方向)。这里允许任意格点电荷 $g>0$，只在标量优选半径上设下界。比较与整个环面体积、荷表大小及源的支撑无关。它可接近冻结 Villain 的磁化率边界，尚不识别该边界上的余弦 XY 极限。

## 记号与结论

取三维立方环面，$T=*d$，$c=g^2/(4\pi^2)$。标量势为 $\lambda(r^2-v^2)^2$，梯度取标准协变近邻形式。$n=*m$，$X=n+Tb/(2\pi)$，两者的净流出均为 $q$。也允许给定任意整线性约束
$$
                \mathcal A n=\alpha,\qquad \mathcal A T=0 .
$$
例如只给散度，或再指定一个、两个、三个截面周期。$0$ 指同一组约束的右端全为零。按无源零约束配分归一，写
$$
   G_v(\alpha;t)=[\alpha;e^{(t,X)}]_v,\qquad
   \phi_v(h)=G_v(0;ih).
$$
对实正定矩阵 $C$，写冻结量为
$$
    G^{\rm V}_C(\alpha;t)=
       \frac{\sum_{\mathcal A n=\alpha}
                 e^{-(n,C^{-1}n)/2+(t,n)}}
            {\sum_{\mathcal A n=0}e^{-(n,C^{-1}n)/2}},
        \qquad \phi^{\rm V}_C(h)=G^{\rm V}_C(0;ih).
$$
下标为数时乘单位阵。方差矩阵分别记作 $V_v,V^{\rm V}_C$，在 $\alpha=0,t=0$ 处取。

用[和差正核](kernel.md#结论)的绝对常数 $K,v_0,L_0$。若 $v\ge v_0,\lambda v^2\ge L_0$，令
$$
 \begin{aligned}
       u&=K/v^2,\qquad B=\frac{u}{2\pi^2}TT^\mathsf T,\qquad
       \delta=\frac{u\|T\|^2}{2\pi^2}\le C_0/v^2,\\
       C&=cI+B,\qquad D=cC^{-1},\qquad U=c(I-D).
 \end{aligned}
$$
对一切实 $t,h$ 有
$$
\boxed{\begin{aligned}
   G^{\rm V}_c(\alpha;t)
    &\le G_v(\alpha;t)\le
           e^{(t,Ut)/2}G^{\rm V}_C(\alpha;Dt)
       \le e^{(t,Ut)/2}G^{\rm V}_{c+\delta}(\alpha;Dt),\\
   \phi^{\rm V}_c(h)
    &\ge \phi_v(h)\ge
              e^{-(h,Uh)/2}\phi^{\rm V}_C(Dh)
       \ge e^{-(h,Uh)/2}\phi^{\rm V}_{c+\delta}(Dh),\\
   V^{\rm V}_c&\preceq V_v\preceq U+D V^{\rm V}_C D
                      \preceq U+D V^{\rm V}_{c+\delta}D .
\end{aligned}}                                                     \tag{1}
$$
特别地 $0\preceq U\preceq B$。在恒源或任一 $T^\mathsf T t=0$ 的方向，$Dt=t$，$Ut=0$。全部点单极、整数周期的配分比以及不分周期时的恒源压强，都直接夹在同一环面的两个标量参数 $c$ 和 $c+O(v^{-2})$ 之间。此处[小电荷全体积比较](../mass/cold.md)用的是相对对数误差，在其适用区间解决了另一种定量问题。

## 由两份不同的键权比较

对两份偶的非负链角权 $W_1,W_2$，假设
$$
                    W_1(B_1+B_2)W_2(B_1-B_2)
$$
是 $B_1,B_2$ 的半正定核。两者分别给出上面同一种 Maxwell 积分，把消去半径后的 $W$ 换成 $W_i$，记各自测度为 $\mu^i_\alpha$。每一份都以自己的真空配分归一。按[和差换元](../gauge/duplicate.md#和差核)，对 $S=X_1+X_2,D'=X_1-X_2$ 取
$$
 K((p,f),(q,h))=
   \int \overline{f(S)} h(D')\,
         d\mu^1_{(p+q)/2}(X_1)d\mu^2_{(p-q)/2}(X_2).
                                                               \tag{2}
$$
分数指标非整数或不可实现的项置零。这仍是半正定核。确实，原整数表的和、差仅需同奇偶。固定每一面的共同奇偶后，两份整数和分别只受 $\mathcal A n=p$ 和 $\mathcal A n=q$ 限制。每个 $B_i$ 取主值时的整跳由 $\mathcal A T=0$ 吸收，Gaussian 因子各自为 $e^{-\|S\|^2/(4c)}$ 及 $e^{-\|D'\|^2/(4c)}$。给定奇偶的两次整数求和分别形成同一映射下的两个函数，再用假设的正核作内积即可。绝对收敛由有限图高斯和给出。

在 (2) 中用 $(p,f)=(\alpha,e^{(t,\cdot)/2})$ 及 $(q,h)=(-\alpha,e^{-(t,\cdot)/2})$，对角项均为 $G_1(\alpha;t)$，非对角项为 $G_2(\alpha;t)$。因此 $G_1\ge G_2$。取零约束，配一对相反复相位 $e^{\pm i(h,\cdot)/2}$，两对角项都是 $\phi_2(h)$，非对角项为 $\phi_1(h)$，故 $\phi_2(h)\ge |\phi_1(h)|$。

令 $W_1=W$ 是软标量跳跃，$W_2$ 为零链角的点质量，核为 $W(2B_1)\delta(B_1-B_2)$，正性显然。这给 (1) 的第一侧。点质量可直接在和差变量的 Haar 积分里限制到 $B_1=B_2$，此时 $2B_1$ 仍为 Haar。另一侧用 $W_1=W_u,W_2=W$ 的[混合正性](kernel.md)。$W_u$ 是独立方差 $2u$ 的实高斯链角取模 $2\pi$ 的密度。把取模的整数平移吸收进 $n$ 后，$X=n+Y$，先验 $Y$ 为协方差 $B$ 的中心高斯。在 Maxwell 权中积掉 $Y$，$n$ 恰有冻结矩阵 $C$。给定 $n$ 时，$X$ 的条件均值是 $Dn$，协方差是 $U$。这在 $B$ 的零空间仍是正确的退化高斯公式。至此尚余 $C$ 和 $c+\delta$ 的比较。

## 冻结矩阵的序

若 $0<C_2\preceq C_1$，对两份冻结整数流仍有 (2) 的正性。固定和差共同奇偶，指数中除两个单独的负二次式外，只余
$$
         \tfrac14 (S,(C_2^{-1}-C_1^{-1})D').
$$
这个双线性式的指数是正核，由每个张量幂的 Gram 表示即得。故 $G^{\rm V}_{C_1}\ge G^{\rm V}_{C_2}$，$\phi^{\rm V}_{C_2}\ge |\phi^{\rm V}_{C_1}|$。取 $C_1=(c+\delta)I,C_2=C$ 证明 (1) 的前两行。真空实矩母函数在零点作二阶比较给第三行。

## 长波与场强单位

若只约束散度，真空协方差在动量 $p$ 处横向。面心 Fourier 约定下取
$$
     \omega(p)=\sum_i4\sin^2(p_i/2),\qquad b=\frac{u}{2\pi^2}.
$$
$TT^\mathsf T$ 在横向为 $\omega(p)I$，在纵向为零。因此在每一横向有
$$
 V^{\rm V}_c(p)\preceq V_v(p)
   \preceq \frac{c b\omega(p)}{c+b\omega(p)} I+
         \left(\frac c{c+b\omega(p)}\right)^2
                            V^{\rm V}_{c+\delta}(p).               \tag{3}
$$
零动量上 $TT^\mathsf T=0$。无限体积时，$\delta$ 可从一开始用 $12b$，上面各式的第二个冻结上界不变。对有限支撑表取极限，$D$ 为固定格距指数可和的卷积核，亦可用多项式一致逼近 $(c+b\omega)^{-1}$。真空高斯支配给平方可积窗上的连续延伸，于是 (3) 对共同平移不变极限的几乎处处动量成立。

上式的附加局部项在长波处为 $O(v^{-2}\omega)$。直接用 $U\preceq\delta I$ 会漏掉这个消失阶数。这里热核只用来建立正序，(1) 与 (3) 中的 $X$ 始终是标准余弦协变梯度下的真实磁通。若改用单位电荷面场 $*F$，方差全式同乘 $4\pi^2$。

## 保留带荷实相位

同一个正核 (2) 还给一个联合比较。记 $z_i=G_i(\alpha;0)$，$Z_i(\alpha;h)=G_i(\alpha;ih)$。则
$$
  |Z_1(\alpha;h)-Z_2(\alpha;h)|^2
      \le 2z_1\phi_2(h)
               \left(z_1\phi_2(h)-z_2\phi_1(h)\right).
                                                               \tag{4}
$$
确实在核内取
$$
   A=(\alpha,e^{-i(h,\cdot)/2}),\quad
   B'=(\alpha,e^{i(h,\cdot)/2}),\quad
   C'=(-\alpha,e^{-i(h,\cdot)/2}).
$$
三个对角项都是 $z_1\phi_2(h)$，$K(B',C')=z_2\phi_1(h)$，$K(A,B'-C')$ 是所求差。由 Cauchy–Schwarz 即得。所用三份模型都有 $0\le z_i,\phi_i\le1$。对软标量与冻结用 (4)，再代入 (1)，有
$$
 |Z_v(\alpha;h)-Z^{\rm V}_c(\alpha;h)|^2
   \le 2\big[
       G^{\rm V}_{c+\delta}(\alpha;0)-G^{\rm V}_c(\alpha;0)
      +\phi^{\rm V}_c(h)-e^{-(h,Uh)/2}\phi^{\rm V}_{c+\delta}(Dh)
     \big].
$$
故只需比较两端的带荷总质量和真空特征函数，就能恢复两者的任意重叠相位，右端没有小特征函数的倒数。

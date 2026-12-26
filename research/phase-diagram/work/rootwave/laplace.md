# 互补荷和实场横核的一份联合正测度

研究推导，待复核。三维最近邻单位球面，固定整数 $N\ge2$。偶周期立方盒沿第一格轴平分，两半的符号记为 $\sigma$，$A=L^2$。对 $z\ge0$ 和实 $a$ 定义
$$
 D_{L,z}(a)=\frac1A\log
       \frac{\left\langle
           \exp\sum_i(\sqrt{z+a^2}\,X_i+\mathrm i a\sigma_iY_i)
               \right\rangle_0}
            {\left\langle\exp(\sqrt z\sum_i X_i)\right\rangle_0}.
$$
$z=0$ 时给[互补单荷表面压强](surface.md)的有限盒读数。$z=h^2>0$ 时是强度 $h$ 的两半实场施加相对虚角 $2\operatorname{arsinh}(a/h)$ 后的增压除以单面面积。按两组自旋和的旋转对称性，$N\ge3$ 时也等于在正交于 $X,Y$ 的实场 $h$ 背景里加 $a(X_i+\mathrm i\sigma_iY_i)$ 的对数配分比除以 $A$。确实两组的复场向量在这两种写法下有相同双线性 Gram 矩阵，逐阶球面矩展开即可。

## 结论

极限 $D_z(a)=\lim_{L\to\infty}D_{L,z}(a)$ 存在。有唯一正测度 $\nu$ 在 $(0,\infty)^2$ 上，使 $\int\min(b^2,1)\,d\nu(t,b)<\infty$，且
$$
 \boxed{\begin{aligned}
      D_z(a)&=\int e^{-zt}(1-\cos(ab))\,d\nu(t,b),
                             &\Sigma(a)&=D_0(a),\\
      J(h)&=\frac{h^2}8\int b^2 e^{-h^2t}\,d\nu(t,b),
                             &J(h)&=\frac{h^2}2\sum_x|x_1|T_h(x).
 \end{aligned}}                                                      \tag{1}
$$
$T_h$ 是齐次实场的一根横核。对每个实 $a$，$D_z(a)$ 关于 $z$ 完全单调。固定 $z>0$ 后，在 $a=0$ 的每个非零偶次 Taylor 系数乘上交替符号，也都关于 $z$ 完全单调。

对 $0<\alpha<2$ 还有
$$
 \begin{aligned}
    \int_0^\infty\Sigma(h) h^{-\alpha}\frac{dh}h
       &=C_\alpha\int b^\alpha\,d\nu,\\
    \int_0^\infty J(h)h^{-\alpha}\frac{dh}h
       &=\frac{\Gamma(1-\alpha/2)}{16}
                             \int b^2 t^{\alpha/2-1}\,d\nu ,
 \end{aligned}                                                       \tag{2}
$$
其中 $C_\alpha=\int_0^\infty (1-\cos v)v^{-1-\alpha}dv$。允许无穷，等式来自 Tonelli。取 $\alpha>2/3$ 后无穷大场的一端均可积，用[大场首项](surface.md#大源的局部首项)和[正向比较](moment.md#方向和常数)即可。两行惟一的变量权差是 $(b^2/t)^{1-\alpha/2}$。因此反向积分比较需特别控制 $t\gg b^2$ 的区间。

## 有限矩阵

取[三元矩阵束 (2)](pencil.md#一张矩阵的两次压缩)的逼近，记其中的实对称可逆矩阵为 $C$，$S$ 为实对称对合。置
$$
        P=C^2,\qquad Q=CS+SC,\qquad
                   B_z=(P+zI)^{-1/2} Q(P+zI)^{-1/2}.
$$
将行列式的 $x,y$ 取为 $\mathrm i\sqrt{z+a^2},\mathrm i a$，得 $D_{L,z}(a)$ 是以下量的极限，
$$
  \frac1{2A}\Re\log\frac{\det(P+z I+\mathrm i a Q)}{\det(P+z I)}
       =\frac1{4A}\operatorname{Tr}\log(I+a^2 B_z^2).
                                                                    \tag{3}
$$
对单位向量 $v$ 有 $|v^{\mathsf T}Qv|\le2|Cv|$，故 $\|B_z\|\le1/\sqrt z$ 于 $z>0$。从 $B_z$ 到 $B_{z'}$，$z'\ge z$，只是左右各乘一个压缩，故各奇异值不增。特别 $0\le D_{L,z}(a)\le D_{L,0}(a)$。

下面使用 [Stahl 的 BMV 定理](https://arxiv.org/abs/1107.4875)，即 Hermite 矩阵 $U,V$ 且 $V\succeq0$ 时 $\operatorname{Tr}\exp(U-rV)$ 是非负半轴上正测度的 Laplace 变换。此处对每个 $t>0$ 取 $U=-tP$，$V=t(Q+\|Q\|I)$，随后把变量平移，得到正测度 $\eta_t$ 使
$$
                \operatorname{Tr}e^{-tP-\mathrm i a t Q}
                       =\int_{\mathbb R}e^{-\mathrm i a b}d\eta_t(b).
$$
确实平移前先在右半平面用恒等定理，再从右侧取虚轴边值。测度质量为 $\operatorname{Tr}e^{-tP}$，随 $t$ 弱连续由特征函数得出。将 (3) 左边按标量 Frullani 公式应用于各本征值，因 $P$ 正定，所有所用本征值实部严格正。于是有限矩阵的 (1) 首行成立，$\nu$ 取 $d\eta_t(b)\,dt/(2At)$ 经 $b\mapsto|b|$ 推前，忽略 $b=0$。

## 面积极限和两个边界

在 $z=h^2>0$，(3) 关于 $a$ 的二次系数在有限盒极限为
$$
         \frac{2B_L(h)}{A h^2},\qquad
       B_L(h)=h^2\sum_{i\in+,\,j\in-}T_{h,L}(i,j).
$$
由[实场的切面计数](../response/release.md#真正的两半盒)及[正场统一指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)，$B_L(h)/A\to2J(h)$。故由 $\|B_z\|\le1/h$ 及平方迹界，(3) 在 $a\in\mathbb C\setminus(\mathrm i[h,\infty)\cup-\mathrm i[h,\infty))$ 有以原点为基准的全纯对数，体积归一改为上文的面积归一后，在每个紧集上一致有界。这里先对固定盒送矩阵逼近趋于极限。

在零点的每一固定阶导数都有面积极限。确实在两半实场相对角的参数中，对数导数由正场下固定数目局部场腿的累积量组成。在全图作同一转角读数恒定，故可以先对一半的角求导，再用另一半的负角替换余下一次导数。一次项由反射为零，其余项均含横跨两半的连通量。由[正场下的局部收敛及连通量尾的用法](surface.md#紧支源和齐次参考)，每个固定阶有关于位置直径的统一指数尾。除以 $A$ 后可按相对位置求和，再按离两缝的距离求和。角度换成 $a$ 只用有限阶链式法则。由正规族唯一性得 $D_z$ 及其所列二次系数 $4J(h)/h^2$。$z=0$ 的存在性用[零背景的表面压强](surface.md#结论)。

还有
$$
      D_z(a)\uparrow\Sigma(a)\quad(z\downarrow0),\qquad
      D_z(a)\downarrow0\quad(z\uparrow\infty).
                                                                    \tag{4}
$$
第二式用 (3) 的二次上界 $D_z(a)\le4a^2J(h)/h^2$，以及 $4J(h)\le\Sigma(h)$。为证首式取 $a>0$，在[反向比较的近处源](reverse.md#保留近处并补足实场)取 $l=\sqrt z/2$，大荷强度改记为
$c=(a+\sqrt{a^2+z})/2$，则小荷强度为 $l^2/c$，且 (5) 左边除以 $A$ 正是 $D_z(a)$。不使用 (5) 右边的二次上界。该节后半的截断证明给
$$
             D_z(a)\ge\Sigma(c)-C D_{\rm far}/A
                               -C\Sigma(l)-C K P(\sqrt z).
$$
此处 $K$ 为任意固定截断层数，$D_{\rm far}/A$ 读作面积归一的上极限，$P(\sqrt z)$ 表示体实场增压。用[远支撑的粗上界](surface.md#逐层的粗上界与截断)，该远项至多 $C_a\log^2(2K)/K$，对邻近的 $c$ 一致。固定 $K$ 先撤场，再让 $K\to\infty$ 即得 (4)。$a<0$ 用偶性。

## 传递正测度

在固定 $z\ge0$，把 (3) 里的 $B_z$ 非零奇异值的倒数各记为 $r$，每枚权 $1/(4A)$。先取矩阵逼近再取面积极限，所得谱测度 $\Gamma_z$ 满足
$$
        D_z(a)=\int_{(0,\infty)}\log(1+a^2/r^2)\,d\Gamma_z(r).
                                                                    \tag{5}
$$
给出取极限的细节。可沿逼近及盒宽的对角线使 (3) 在有理 $a,z$ 处收敛，在 $z=0$ 包括任意所用的正实 $a$。对固定 $z$ 先按 $\log(1+1/r^2)$ 重权，在 $[0,\infty]$ 上弱紧。零端若有原子，将给每个 $a>0$ 同一常数项，因 $D_z(a)\le\Sigma(a)\to0$ 被排除。无穷端的原子给二次项，由 $\Sigma(a)=O(a^{2/3})$ 于 $a\to\infty$ 排除。对 $a$ 的平方求导用 Stieltjes 唯一性即知极限唯一。$z=0$ 正是[接缝谱](area.md#两组根)。

取有限矩阵的联合测度按 $1-\sin b/b$ 重权，在 $[0,\infty]^2$ 上取弱极限。其 $b$ 边缘在固定矩阵中有明确密度，去掉重权后为
$$
                   \frac2b\int e^{-br}d\Gamma_0(r).
$$
事实上 (3) 对余弦积分逐项化为这一形式，由
$\log(1+a^2/r^2)=2\int_0^\infty (1-\cos(ab))e^{-br}db/b$，表示的唯一性也可直接对 $a$ 取对称二阶差，再用有限测度 Fourier 唯一性。重权后的总质量至多为 (3) 在 $a=1,z=0$ 的值，因为 $1-\sin b/b=\int_0^1(1-\cos(ab))da$。上述边缘弱收敛且不在 $b=0,\infty$ 漏质量，因为每个 $r$ 给的重权总质量是 $\int_0^1\log(1+a^2/r^2)da\le\log(1+1/r^2)$，故可在 $r$ 的内紧集上先用控制收敛，再截去两端。特别该弱极限只须保留 $0<b<\infty$。

于是对 $z>0$，(1) 首行由重权后的弱收敛得到，$t=\infty$ 处指数取零。$z=0$ 处指数恒一。由 (4) 和单调收敛，$t=\infty$ 及 $t=0$ 均无质量。以上步骤可以先取有理参数。对一般 $z>0$，$D_z(a)$ 在每个紧段连续，因为将 (3) 的 $z$ 变成 $(1+\epsilon)z$ 时，各奇异值之比在 $1/(1+\epsilon)$ 与一之间，用对数逐项比较即可。对 $a$ 也有连续性。固定 $z>0$，相同的余弦唯一性给出
$$
      \boxed{\qquad
       \int_t e^{-zt}\nu(dt,db)=\frac2b H_z(b)\,db,\qquad
                 H_z(b)=\int e^{-br}d\Gamma_z(r).
                \qquad}                                             \tag{6}
$$
因为 $r\ge\sqrt z$，此测度在 $b\to\infty$ 有指数尾。对 $a$ 在零点比较二次系数即得 (1) 次行，更高偶次也同理。依次用余弦和 Laplace 唯一性得联合测度唯一。

## 一个方向的尾

由有限矩阵奇异值随 $z$ 不增，且 $\Gamma_z$ 支在 $[\sqrt z,\infty)$，
$$
                     H_z(b)\le e^{-b\sqrt z/2} H_0(b/2).
$$
由 (6)，$H_z(b)$ 对每个固定 $b>0$ 是 $z$ 的完全单调函数。先在正有理 $z$ 及几乎处处 $b$ 上取条件分布即可，再用 $b,z$ 的连续性或有限差分传到每一点。这里连续性可用 (5) 的弱收敛论证，核 $e^{-br}/\log(1+1/r^2)$ 在 $b>0$ 时两端都趋零。

因此按 $\nu$ 给定 $b$ 后，对任意 $\epsilon>0$ 有
$$
          \Pr\{t\le\epsilon b^2\mid b\}
             \le e^{-1/(16\epsilon)}
                          \frac{H_0(b/2)}{H_0(b)}
                       \qquad(\text{几乎处处 }b).
$$
确实在条件 Laplace 变换上取 $\sqrt z=1/(4\epsilon b)$。此式只控制 $t$ 过小的部分。[近处实场、远处偏移](reverse.md)可将 (4) 第一式的差控制成有幂次的小量，但当前还没有从这些式子得到 $t/b^2$ 的一致上尾。

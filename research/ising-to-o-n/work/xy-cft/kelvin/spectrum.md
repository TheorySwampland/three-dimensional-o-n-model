# 真实前缀与平方倒数核的入口密度

**条件推导，待复核。** 沿用[半空间入口](../separated/overshoot.md)及[点源版本](../separated/sweep.md)的假设。三维最近邻零场自由 XY，$\beta_\chi$，无接触且四点 Wick 的一份子列，定标二点为 $G(x,y)=c|x-y|^{-2}$，$c>0$。记
$$
    L=\{t<0\},\quad H=\{t>0\},\quad z=(t,z'),\quad
    \vartheta z=(-t,z').
$$
取 $a\in L$，$a_R=X_R/R^3$。从 $u_R/R\to a$ 起步，读双副本开迹，直到首次到达格点面 $t=0$，按[真实前缀公式](../separated/incoming.md)停在首次配对以前。可以把此前读到的任意资料记为紧可度量空间 $\Lambda$ 中一点 $\lambda$，选法可随格距改变，不能预读右侧终点。比如可同时记录若干层的首次抵达位置、实际步列的筛选及已用份额。

## 联合律

对于 $b\in H$ 与 $A\in C(\Lambda)$，记
$$
    F_A(b)=\lim_R a_R^{-1}\int A(\lambda)\,dM_{u_R,[Rb]} .
$$
取进一步子列使这些量同时局部一致收敛。只须对可数稠密族按[点源结论](../separated/sweep.md#固定起点与内部任意终点)选取极限，正性和紧集上的一致质量界即可补齐。令
$$
       P(A)=F_A(\vartheta a),\qquad
       \nu(z)=\frac1{2\pi^2}\sqrt{-a_1/t}\,|z-a|^{-3}.
$$
$P$ 是取镜像终点时的真实前缀测度，**没有**除以其质量 $G(a,\vartheta a)$。$\nu(z)\,dz$ 是无筛选时的入口测度。

存在核 $q(\lambda,z)$，使
$$
 \boxed{\qquad
   F_A(b)=\int_\Lambda A(\lambda)\,dP(\lambda)
                   \int_H q(\lambda,z)\nu(z)G(b,z)\,dz,
      \qquad q(\lambda,z)>0\quad P\otimes dz\text{ 几乎处处}.
       \qquad}                                                     \tag{1}
$$
有两条归一化，
$$
 \int_\Lambda q(\lambda,z)dP(\lambda)=1,\qquad
 \int_H q(\lambda,z)\nu(z)G(\vartheta a,z)dz=1 .
$$
第一条对每个 $z\in H$，第二条对 $P$ 几乎每个 $\lambda$。特别地，在入口表示中，任一正质量的前缀事件不能剔除任何正体积的入口集。这里 $z$ 仍是后方响应的表示变量，格点首达位置始终在面上。

更准确地，$r(z)=\nu(z)q(\cdot,z)$ 是 $L^2(P)$ 值实解析函数，延拓到
$$
                  \Re t>|\Im z'|
$$
全纯，并且对实 $z$ 和任意多重指标 $\alpha$ 有
$$
   \boxed{\quad \|\partial^\alpha r(t,z')\|_{L^2(P)}
                      \le C_{\alpha,c}\,t^{-2-|\alpha|} .\quad}     \tag{2}
$$
常数不依赖起点或前缀的记法。

## 反射范数

对切向二维 Fourier 变换取 $\widehat g(p)=\int e^{-\mathrm i p\cdot u}g(u)du$。令 $\kappa=|p|$，
$$
   d\sigma(s,p)=2\pi c\, \mathbf1_{s>\kappa}
                        \frac{ds}{\sqrt{s^2-\kappa^2}}
                        \frac{d^2p}{(2\pi)^2}.
$$
对 $h\in C_c(H)$ 写 $h^\sharp(s,p)=\int_0^\infty e^{-s t}\widehat h(t,p)\,dt$。
则有 $\psi_A\in L^2(\sigma)$，线性依赖 $A$，满足
$$
  \int_H F_A\bar h=\int\psi_A\,\overline{h^\sharp}\,d\sigma,\qquad
                \|\psi_A\|_2^2\le P(|A|^2).                        \tag{3}
$$
先在有限对称自由盒中，把镜面内边各分一半，令 $D$ 为左半两份带荷整数流的边界荷向量，其中第一份在 $u_R$ 有起点磁腿，第二份是真空。两份均按整盒真空配分的平方根归一。前缀只需在左半从该腿出发，按已有箭头补内部配对和时间，抵面立刻停止。此时所有资料都只用左半。所得筛选向量记 $D_A$，$D=D_1$。在边界荷基中每个坐标都是正测度积分，故逐坐标
$$
                 |D_A|^2\le D_{|A|^2}D .
$$
这也可用[首中算子](port.md)中每一份路记录的系数。求和后，右端是取镜像终点的筛选质量，因为右侧无筛选向量就是 $D$ 的镜像。与右侧另取 $R^{-3}h$ 的无筛选向量配对，作 Cauchy 并取极限，得
$$
             \Big|\int_H F_A\bar h\Big|^2
                  \le P(|A|^2)\langle h,G h^\vartheta\rangle ,
                  \qquad h^\vartheta=h\circ\vartheta .
$$
两边反射范数平方各除以 $a_R$。在全格前缀不有界长时，可先限制步数再放开，因为[固定荷的重配开迹有限](../../embedding/association/alpha-prefix.md)。

最后 $\langle h,G h^\vartheta\rangle=\|h^\sharp\|_2^2$。确实 $G$ 的全 Fourier 乘子为 $2\pi^2c/\sqrt{\xi^2+\kappa^2}$，$\xi$ 为法向动量，用 $|x|^{-2}=\int_0^\infty e^{-u|x|^2}du$ 即得。只逆变换法向后，核为
$$
              2\pi c\int_\kappa^\infty
                                e^{-s|t|}\frac{ds}{\sqrt{s^2-\kappa^2}}.
$$
也可对右端作法向 Fourier 变换，换元 $v=\sqrt{s^2-\kappa^2}$ 直接积分。在 $h^\sharp$ 的闭线性张成中应用 Riesz 表示，得 (3)。因此 $A\mapsto\psi_A$ 可以缩映射延到 $L^2(P)$。

## 两个半阶导数

先取实 $0\le A\le1$。[入口定理](../separated/sweep.md)给出唯一密度 $0\le\mu_A\le\nu$，使 $F_A=G\mu_A$ 在 $H$ 上成立。按 $\nu$ 的显式式子，$\mu_A$ 可积且每层的切向 $L^1$ 范数在近零处至多 $C_a t^{-1/2}$。将 $\mu_A$ 在 $L$ 上补零。由 (3)，在 $t>0$，
$$
       \widehat F_A(t,p)=2\pi c\int_\kappa^\infty
                    e^{-s t}\psi_A(s,p)\frac{ds}{\sqrt{s^2-\kappa^2}} .
$$
以下固定几乎每个 $p\ne0$，所有等式均可先在局部可积函数意义使用。定义左右两个卷积，
$$
 \begin{aligned}
        (L_\kappa u)(t)
           &=\frac1{\sqrt\pi}\int_0^\infty b^{-1/2}
                                         e^{-\kappa b}u(t-b)\,db,\\
        (R_\kappa u)(t)
           &=\frac1{\sqrt\pi}\int_0^\infty b^{-1/2}
                                         e^{-\kappa b}u(t+b)\,db .
 \end{aligned}
$$
其 Fourier 乘子之积是 $(\kappa^2+\xi^2)^{-1/2}$，所以
$$
       \widehat F_A=2\pi^2c\,R_\kappa L_\kappa\widehat\mu_A
                          \qquad(t>0).
$$
第一步只向右读取 $F_A$，用
$(\kappa-\partial_t)R_\kappa^2=I$，得到
$$
    B(t,p):=(L_\kappa\widehat\mu_A)(t,p)
     =\frac1\pi\int_\kappa^\infty
                e^{-s t}\psi_A(s,p)\frac{ds}{\sqrt{s-\kappa}} .
$$
$B$ 在 $t<0$ 为零。第二步取
$\widehat\mu_A=(\partial_t+\kappa)L_\kappa B$。对单个指数计算，
$$
 \begin{aligned}
  \widehat\mu_A(t,p)
     &=\frac{e^{-\kappa t}}{\pi^{3/2}\sqrt t}
            \int_\kappa^\infty
              \frac{\psi_A(s,p)}{\sqrt{s-\kappa}}
                     H_0\big(t(s-\kappa)\big)\,ds ,\\
  H_0(w)&=1-w\int_0^1\frac{e^{-w b}}{\sqrt{1-b}}\,db .
 \end{aligned}                                                       \tag{4}
$$
具体地，指数部分先乘 $e^{\kappa t}$，只剩 $e^{-(s-\kappa)t}$。在 $[0,t]$ 上与 $u^{-1/2}$ 卷积再微分，端点给 $t^{-1/2}$，积分项给 $t^{-1/2}(H_0-1)$。

## 正则性与严格正性

任意闭扇形 $|\arg w|\le\pi/2-\epsilon$ 上
$|H_0(w)|\le C_\epsilon/(1+|w|)$。对 $|w|\ge1$，在 $0<b<1/2$ 上将 $(1-b)^{-1/2}$ 换成一，其差为 $O(b)$，其它部分指数小。这给出
$$
   \int_\kappa^\infty
         \sqrt{\frac{s+\kappa}{s-\kappa}}
                      |H_0(t(s-\kappa))|^2 ds
       \le C_\epsilon |t|^{-1}(1+\sqrt{\kappa |t|}).
$$
因而 (4) 乘 $e^{\mathrm i p\cdot z'}$ 后对 $(s,p)$ 绝对可积，只须用 (3) 作 Cauchy，再积
$e^{-2\kappa(\Re t-|\Im z'|)}(1+\sqrt{\kappa |t|})$。所得 $|\mu_A(t,z')|$ 在实点至多 $C_c t^{-2}\|A\|_{L^2(P)}$，在其相对半径充分小的复球上也一样。以上计算的积分换序还可先截断 $s$ 及 $p$。第二步取导数之前，$B$ 在 $t\downarrow0$ 的上界为 $C_c t^{-1/2}(1+(\kappa t)^{1/4})$ 乘 $\psi_A$ 在该 $p$ 的纤维范数，由同一个 Cauchy 估计将 $H_0$ 换成指数即可。因此卷积在零端的截断误差趋零，微分先按分布取极限，(4) 的绝对收敛再给点态代表。

由 (3) 的缩映射和 (4)，对每个 $(t,z')$ 在 $L^2(P)$ 上取表示向量 $r(t,z')$，即 $\mu_A(z)=\int A r(z)dP$。这给出所述向量全纯性与 Cauchy 导数界 (2)。由非负连续测试的稠密性及 $\mu_1=\nu$，每个实点 $r(z)\ge0$ 在 $P$ 下成立，且 $\int r(z)dP=\nu(z)$。在可数个覆盖 $H$ 的较小多圆盘上，将 $r$ 的幂级数逐项取可测代表。由较大多圆盘的 Cauchy 界，较小盘中系数的绝对值乘对应半径幂的和在 $L^2(P)$ 有界。故除去一个 $P$ 零集后得到逐个 $\lambda$ 的解析代表，交集上按可数稠密点相等，实点上处处非负。

取 $b=\vartheta a$ 代回，由 $P$ 的定义有
$$
         \int_H r(\lambda,z)G(\vartheta a,z)dz=1
                    \qquad P\text{ 几乎处处}.
$$
于是几乎每份解析代表都不恒为零，它在连通开半空间的零集体积为零。用 Fubini 及 $\nu>0$，得到 (1) 及两条归一化。若前缀标记只在极限后取 Borel 事件，按 (1) 的测度理解即可。这一步没有假定任一特定格点位置上的有向核有统一 Harnack 界。

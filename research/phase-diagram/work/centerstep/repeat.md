# 平面荷表的整倍复制和四次谐波增压

**研究推导，待复核。** 有限图上的倍荷比较适用于每个有限整数 $N\ge2$，付出的常数仅随标签数指数增长。在三维最近邻模型的零磁化点，将它用于二次谐波的两个独立副本，得到四次谐波的体增压上界。后一个结论使用 $N\ge4$ 的[易平面增压](../center/sequence.md#多次扫描与固定乘积的易平面路径)。

## 有限图的标签

记 $z_i=X_i+\mathrm i W_i$。取普通零场铁磁球面图，允许[平面荷源定理 (2)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)的作用并加任意非负实荷源 $p_i,q_i$。在有定向项时，尖括号只表示除以无插入配分的归一积分。令 $Z_1,\ldots,Z_l$ 每个是一枚正荷 $z_i$ 或负荷 $\bar z_i$，位置允许重复，任一枚也可用非负系数的同号线性组合。设 $H$ 是另一个同类标签乘积，$\langle H\rangle>0$，置
$$
               c_k=\frac{\langle H\prod_{a=1}^l Z_a^k\rangle}
                                  {\langle H\rangle} .
$$
则对每个整数 $q\ge2$，
$$
   \boxed{\qquad
            0\le c_q\le [q(q+1)]^{ql}\, c_1^q .
         \qquad}                                                     \tag{1}
$$
异号同点不约去。更一般地，整数 $0<d<q$ 时，
$$
         c_q^{d/q}\le\big[(q+1)\tbinom qd\big]^l c_d .
$$
零场 XY 有[定向计数](../xy/third.md#从乘积到谐波)及更强的[二倍荷比较](../xy/tilt.md#易轴与双层的压强不等式)。本处不要求固定振幅后对同一环境的若干次幂作跨环境比较。

先取每枚标签的 $q$ 份独立变量，再将这 $q$ 个变量合成同一变量。得到
$$
       B(t)=\frac1{\langle H\rangle}
           \left\langle H\prod_{a\text{ 正}}(1+t_a Z_a)^q
                             \prod_{a\text{ 负}}(t_a+Z_a)^q\right\rangle .
$$
这是非负系数实稳定多项式。无源情形可直接用[全体标号的齐次多仿式](../../../ising-to-o-n/work/non-gaussianity/reconnect/exchange.md#全体标号的齐次多仿式)。说明已有源时的符号。平衡荷源逼近将负荷源换号后在全部变量的开上半平面内无零，因为可同时把正负荷变量乘 $-\mathrm i,\mathrm i$ 而不改值。实背景用特化，固定腿 $H$ 用偏导，合并窗时用非负线性代换。对额外变量 $x$ 取
$$
          f\longmapsto \left.(f+t\partial_x f)\right|_{x=0}
$$
保留稳定或给零，因在 $x$ 和其它变量位于开上半平面时，$\partial_x f/f$ 的虚部非正。对每个负标签再代入 $t\mapsto-1/t$ 并乘 $t$，从而抵消其源的换号。各新标签变量都只使用一次。取极限并约去背景的固定符号后即得 $B$。系数非负由原逼近的系数非负性，非零由 $\langle H\rangle>0$。

对多重指标 $\alpha_a=d$（正标签）及 $\alpha_a=q-d$（负标签）有
$$
      c_q^{d/q}\le\inf_{t>0} B(t)t^{-\alpha}
                    \le(q+1)^l [t^\alpha]B(t).
$$
首个不等式用 $k=0,q$ 的两个指定项作带权几何平均。第二个逐个变量取系数即可。确实，固定其余变量为正实数，单变量多项式根均非正，系数对数凹且正项无间断。若要取第 $j$ 项，能选取正自变量让该项在全部项中最大，取相邻系数之比即可。若该项为零，所有非零项位于同侧，将自变量送零或无穷使商趋零。取系数是求导和代零，后续步骤保留实稳定性。最后 $[t^\alpha]B=\binom qd^l c_d$，证得 (1)。

## 三维中两个独立副本

现在取三维最近邻零场偶周期立方体，体积 $V=L^3$。对一般有界实单点读数 $F$，记
$$
       P_{F,L}(t)=V^{-1}\log\mu_L\exp\left(t\sum_i F_i\right),
                  \qquad P_F=\lim_L P_{F,L}.
$$
设 $P_F(t)\le C|t|^r$，$1<r<2$，且有[零和场的高斯上界](../center/dilate.md#结论)
$$
          \log\mu_L e^{w\cdot F}\le C(w,(-\Delta)^{-1}w)
                          \qquad (\textstyle\sum_i w_i=0).
$$
则对独立同律的 $F,F'$，$0<t\le1$ 有
$$
      \boxed{\quad
       \lim_L V^{-1}\log\mathbb E e^{t F\cdot F'}
                       \le C'\big(t^{3/2}+t^{r/(2-r)}\big).
          \quad}                                                    \tag{2}
$$
这一步用立方格的频率计数和反射正性。

令 $P$ 是格 Laplace 特征值 $\lambda\ge A t$ 的正交投影，$Q=I-P$，常数 $A$ 足够大。在高频上记 $S=P(-\Delta)^{-1}P$。给定第一份，对第二份用高斯上界，再用独立标准实高斯 $g$ 线性化，得到
$$
 \mathbb E e^{2t F'\cdot P F}
 \le \mu_L e^{C_1 t^2 (F,S F)}
 \le \mathbb E_g e^{C_2 t^2(g,S^2g)}
 =\det(I-2C_2t^2 S^2)^{-1/2}.
$$
第二步的线性源在 $P$ 的像中。选 $A$ 使 $2C_2t^2\|S\|^2\le1/2$，取对数后上界为 $C t^2\operatorname{tr} S^2\le C' V t^{3/2}$，这里按 $\sqrt{\lambda}$ 的二进壳求和。

在低频上，先用 $2 F'\cdot Q F\le |Q F'|^2+|Q F|^2$。逐方向用[周期层的 Schatten Hölder](../../../ising-to-o-n/work/lee/density.md#两类压强的棋盘估计)，对任意实 $v_i$ 有
$$
      \log\mu_L e^{v\cdot F}\le\sum_i P_{F,L}(v_i)
                    \le C\sum_i |v_i|^r+o_L(V).
$$
这里直接在原周期盒上作层乘法，各层所乘的 $e^{v_i F_i}$ 严格正。末项一致于任意 $v$，因为 $P_{F,L}$ 在紧集上一致收敛，在其余处可取更大常数后用有界读数的线性上界。故
$$
   \mu_L e^{t|Q F|^2}\le e^{o_L(V)}
       \mathbb E_g \exp\left[C'(\sqrt t)^r\sum_i|(Qg)_i|^r\right]
      \le\exp\left[C'' V t^{r/(2-r)}+o_L(V)\right]\,
                           \mathbb E_g e^{|Qg|^2/4}.
$$
末步是逐点 Young 不等式。最后一项是 $2^{\operatorname{rank}(Q)/2}$，而 $\operatorname{rank}(Q)\le C(1+Vt^{3/2})$。将高低两项用 Cauchy 合并，先令 $L\to\infty$，便得 (2)。有界局部扰动的压强极限由切面估计存在。

## 四次谐波

固定 $N\ge4$，$m_*(\beta)=0$。则
$$
        \boxed{\qquad P_{\Re z^4}(t)\le C_{N,\beta}|t|^{3/2}
                                   \qquad(|t|\le1).\qquad}          \tag{3}
$$
给两份副本写 $Z_i=z_i^2,Z'_i=(z'_i)^2$。对 $t\ge0$ 逐项展开指数，将 (1) 用于 $q=2$ 且每个带号的二次标签算成两枚相同的普通腿，取 $H=1$。于是
$$
      \mu_L e^{t\sum_i\Re z_i^4}
         \le \mathbb E\exp\left(C t\sum_i \Re(Z_i\bar Z'_i)\right).
$$
因为同时反号全部荷不改变零场矩，右边每个相应系数是两份相同实矩的积。左边增压为偶函数。右边将实部和虚部分开用 Cauchy，二者读数同律，只需在 (2) 取 $F=X^2-W^2$。

事实上 $F$ 是若干个居中易平面项 $U^2+T^2-2/N$ 的非负线性组合。每一对 $X,U$（$U$ 不同于 $X,W$）用权 $2/(N-2)$，剩余 $N-2$ 轴中每一对用权 $(N-4)/[(N-2)(N-3)]$。各轴平方的总系数在 $X,W$ 上分别为二、零，在其余轴上为一，常数项为负一。压强凸性及[多次扫描 (1)](../center/sequence.md)给 $P_F(t)\le C |t|^{Q_0/(Q_0-4)}$，取 $104/5<Q_0<24$，负 $t$ 用轴交换。高斯上界由[酉伸缩](../center/dilate.md)给出。因 $Q_0/(Q_0-8)>3/2$，(2) 给出 (3)。

任取零场周期盒全自旋律上的扰动概率 $\nu_L$，若 $\limsup V^{-1}D(\nu_L\Vert\mu_L)\le d\le1$，由熵变分在 (3) 取 $t=\sqrt[3]{d^2}$ 即得
$$
       \limsup_L\left|V^{-1}\nu_L\sum_i\Re z_i^4\right|\le C d^{1/3}.
$$
当 $d=0$ 时先取固定正 $t$ 再送至零。若每个 $\nu_L(\Re z_i^4)$ 非负，此界也控制这些数的平均绝对值。这里不要求 $\nu_L$ 为平移不变 Gibbs 态。

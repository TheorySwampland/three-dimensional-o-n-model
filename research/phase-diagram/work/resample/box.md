# 真零场记录上的冻结压强和任意边界下的磁化率下幂

研究推导，待复核。取三维最近邻单位球面，固定 $N\ge2$，$\beta>0$ 且 $m_*(\beta)=0$。记原平移不变 Gibbs 态为 $\pi$，只在平移不变类中用[状态分类](../../input/README.md#哪些温度必须分清)。给定维数 $a=1,2$ 的内子空间，令 $r_i$ 为投影长度。在有限格盒 $B$ 内用记录 $r$ 另取单位 $a$ 分量自旋 $\omega_i$，自由边界，内键强 $t r_i r_j$，$a=1$ 即 Ising。记
$$
 \begin{aligned}
   S_B&=\sum_{i\in B} r_i\omega_i^1,\qquad
   P_B^r(t,h)=\frac1{|B|}\log\langle e^{hS_B}\rangle_{B,t}^r,\\
   M_B^r(t,h)&=\partial_h P_B^r(t,h),\qquad
   \chi_B^r(t)=\frac1{|B|}\langle S_B^2\rangle_{B,t}^r.
 \end{aligned}
$$
场强只进第二次试验，原记录不按外场改权。写
$G(x)=\pi(s_0\cdot s_x)$，$X_l=\sum_{x\in Q_l}G(x)$。取[任意点集输运](../sampling/sparse.md#在指定位置加场)的弱场上界指数 $\alpha>0$ 和 $\theta=\alpha/(1+\alpha)$。例如所有有限 $N$ 均可取 $\alpha=3/61$。

## 结论

设 $\beta\in\mathcal D_N$。任取 $0<\zeta<\theta/6$，存在 $\epsilon>0$ 使下述结论成立。在 $Q_R$ 内以 $\beta$ 和任意确定外自旋抽取原记录。以至少 $1-\exp(-cR^{2+\epsilon})$ 的概率，对所有整数 $1\le l\le R^\zeta$ 和 $t\ge\beta$ 同时有
$$
 \boxed{\quad
    \chi_{Q_R}^r(t)\ge c X_l,\qquad
    M_{Q_R}^r(t,h_l)\ge c h_l X_l,\qquad
                    h_l=(l^3 X_l)^{-1/2}.
       \quad}                                                       \tag{1}
$$
于是对**任意**原零场 Gibbs 态，几乎处处所有充分大的 $R$ 均有
$$
 \begin{aligned}
  &\inf_{t\ge\beta}\chi_{Q_R}^r(t)/R^\zeta\longrightarrow\infty,\\
  &\inf_{t\ge\beta} M_{Q_R}^r(t,h)/\sqrt h\longrightarrow\infty
          \qquad (R\to\infty,\ h\to0,\ h\ge R^{-2\zeta}).
 \end{aligned}                                                       \tag{2}
$$
对 XY，另有某个 $\nu<1/3$，第二行的磁化在所示范围内至少为 $c h^\nu$。这里使用的是冻结图的**体平均**，没有证明某个固定点的冻结磁化率发散。第一行去掉两端振幅仍成立。

## 冻结压强的统一逼近

固定 $t$ 的有界区间，$0\le h\le1$。有确定性读数 $P^{(a)}_\beta(t,h)$ 满足
$$
       \big|\pi P_{Q_R}^r(t,h)-P^{(a)}_\beta(t,h)\big|\le C/R .
                                                                         \tag{3}
$$
事实上大盒用小盒平铺，删去接缝各边只需相应边数乘 $2t$ 的总对数误差，余下读数相加。取 $\pi$ 期望后各小盒相同，余块按体积误差处理，得到极限及 (3)。

允许原格盒的逆温度为 $b$，并加非均匀向量场 $g$。写
$
      e_R= R^{-1}+|b-\beta|+\|g\|_\infty.
$
只要 $C_0 e_R^{\theta/2}\le u\le1$，就有
$$
 \boxed{\quad
   \sup_\tau\Pr_{b,Q_R}^{\tau,g}
          \{|P_{Q_R}^r(t,h)-P^{(a)}_\beta(t,h)|\ge u\}
           \le 2\exp(-c R^3 u^{2/\theta}).
       \quad}                                                       \tag{4}
$$
证明时先在 $\pi$ 下对上尾或下尾事件条件化，设所付的相对熵为 $d$，即负对数概率。若 $d$ 大于等于体积 $V=|Q_R|$，已有所求。否则在内子空间的正交补取一根轴，给其余全部分量作[二次输运 (4)](../sampling/sparse.md#在指定位置加场)，该处取邻域厚度二，点数与 $V$ 可比。投影长度关于所耦合的向量为一 Lipschitz 函数，故两份记录可耦合使
$$
                 \frac1V\mathbb E\sum_{Q_R}|r_i-r_i'|
                         \le C(d/V)^{\theta/2}.
$$
若 $a=N=2$，记录恒为一，不需这步。单点改变造成的两次对数配分误差至多为 $C |r_i-r_i'|$，因为只改动邻边和一点场。由 (3)，事件上有 $u-C/R\le C(d/V)^{\theta/2}$，即得 $\pi$ 下的尾界。任意外自旋、逆温 $b$ 和场 $g$ 下的原盒律相对 $\pi$ 的密度至多 $e^{C V e_R}$，由 DLR 混合和有界边作用直接给出。增大 $C_0$ 即证 (4)。

## 原温度的两个界

以 $P_\beta(h)$ 为真实球面每点增压，有
$$
   \boxed{\qquad
    \frac c{l^3}\log(1+c h^2 l^3 X_l)
       \le P^{(a)}_\beta(\beta,h)\le P_\beta(h).
       \qquad}                                                       \tag{5}
$$
用[平稳记录上的自由核识别](mass.md#无磁化发散点)，$\pi$ 给定内子空间以外的全部分量后，内方向的条件律几乎处处为冻结自由极限。于是 $P_{Q_R}^r(\beta,h)$ 可换成在此全格核上只加盒内场所得的每点增压，代价至多 $C/R$。这是因无论何种外部角或符号，删去全部穿边后为同一有限自由图，只付表面积误差。取期望再用 Jensen 和同一删边估计，得上界。

下界沿用[盒和与条件符号的比较](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较)。在大盒内用边长 $4l$ 的小盒 $B$ 平铺，零场全格冻结核上置 $F_B=\langle S_B^2\rangle^r$。符号 Griffiths 或圆周 Ginibre 给出
$$
       \left\langle\prod_B e^{h S_B}\right\rangle^r
           \ge\prod_B\langle e^{h S_B}\rangle^r
           \ge\prod_B(1+h^2 F_B/2).
$$
若有余块，增加非负场不降低配分。两次抽样的联合律为 $\pi$，故 $\pi F_B\ge c l^3 X_l$，且 $\pi F_B^2\le3(\pi F_B)^2$，后者见[冻结窗二阶矩的证明](mass.md#无磁化发散点)。Paley–Zygmund 给 $F_B\ge\pi F_B/2$ 的概率至少 $1/12$。于是取对数再平均，送大盒趋于全格即得 (5)。这里下界在取对数前没有先对记录平均。

## 取到多项式场强

在 $h=h_l$ 时，(5) 的左端至少为 $c l^{-3}$。以 $\beta$ 同时作两次试验的逆温，在 (4) 取 $u$ 为该量的一半，对 $l\le R^\zeta$ 取并。最小的指数仍是 $R^{3-6\zeta/\theta}$ 的正常数倍，超过 $R^{2+\epsilon}$。因而除去所述小概率，$P_{Q_R}^r(\beta,h_l)\ge c l^{-3}$。逐记录的符号或圆周配分增量随 $t$ 不减。又
$$
          h M_{Q_R}^r(t,h)\ge P_{Q_R}^r(t,h),\qquad
          P_{Q_R}^r(t,h)\le \tfrac12 h^2\chi_{Q_R}^r(t).
$$
第一式由凸性，第二式是有限零场图的非负权高斯矩界，符号用 [Lee–Yang 场零点](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，圆周可用 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v2#page=2)。代入得 (1)。

最后 $X_l/l\to\infty$ 且 $X_{2l}\le C X_l$，见[近线性尺度的轴向读数](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论)。取 $l=\lfloor R^\zeta\rfloor$ 得 (2) 第一行。对第二行，$h_{\lfloor R^\zeta\rfloor}\le R^{-2\zeta}$ 在充分大 $R$ 成立，故可选 $l\to\infty$ 使 $h_l\le h\le C h_l$。用场强单调性及
$$
               \sqrt{h_l} X_l=(X_l/l)^{3/4}
$$
即可。XY 有某个 $A>3/2$ 使 $X_l\ge c l^A$，由[磁化率起点的全尺度下幂](../../../ising-to-o-n/work/xy-cft/growth.md)和 Ginibre。于是 $h_l X_l\ge c h_l^{(3-A)/(3+A)}$，取 $\nu=(3-A)/(3+A)$。上述概率界按所有 $R$ 可和，用 DLR 对外界混合即得任意 Gibbs 态上的断言。

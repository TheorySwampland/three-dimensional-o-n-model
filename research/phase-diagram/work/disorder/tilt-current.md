# 转动时间轴的四腿比较

研究推导，待复核。有限球面铁磁图，作用为各向同性点积加两组非负场 $H_i X_i+h_i Y_i$，$X,Y$ 为正交轴。另有两根空轴 $Z,W$。当 $H=0$ 时不必保留 $X$。故两组实场需 $N\ge4$，只有一组时需 $N\ge3$。

取两个任意非负表 $f,g$。写 $s_f=\sum_i f_i s_i$，单独坐标同理，令
$$
       m_f=\langle Y_f\rangle,\qquad K(f,g)=\langle Z_fZ_g\rangle .
$$
则有绝对常数 $C$ 使
$$
 \boxed{\qquad
    0\le \langle(Y_fY_g-W_f W_g) Z_f Z_g\rangle
                \le C m_f m_g K(f,g).
              \qquad}                                              \tag{1}
$$
在没有 $X$ 场时，[三条路的比较](../anisotropy/null.md)在 $N\ge4$ 已有此式，$N=3$ 可用[两块比较](stiff.md#正场下的两类路径)。这里处理的是还有一个实背景时少用一根空轴。两次场连接不必在展开之前取下。

## 只有左半平面根时的系数

在 $Y,Z,W$ 的空间中取实单位时间方向 $e$，令
$$
      u=e+\mathrm i a,\qquad v=e+\mathrm i b
$$
其中 $a,b$ 为垂直于 $e,Y$ 的实单位方向。下文所取方向满足
$$
      e\cdot Y=\alpha>0,\qquad u\cdot v=1-a\cdot b=\eta>0.
$$
这里方向名也指对应单位向量，内积双线性。给定 $q>0$，令
$$
          B=q u\cdot s_f+q^{-1} v\cdot s_g,\qquad
                    F(t)=\langle e^{tB}\rangle.
$$
则
$$
       [t^4]F\le [t^4]\exp\{t\langle B\rangle
                                  +t^2\langle B^2\rangle/2\}.        \tag{2}
$$

确实，在 $\operatorname{Re}t>0$，沿 $e$ 的场实部逐点不小于横向场虚部的模。在各点补 $\epsilon t e$ 可取成严格不等号。[锥管定理的多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)代入这组场后均为实系数多项式。为见实性，用球面先验的[单点多项式与普通边算子](../../../ising-to-o-n/work/continuity/cone-source.md#单点逼近)，换回物理场后单点是模平方的多项式，实边给出点积微分和同点的 Laplace 微分，故逼近保留全局正交不变性。沿 $a,b$ 张成的空间作共同反射，等同于对实 $t$ 的场表取复共轭，原实场和补入的场不变。

按常数项归一后，实多项式的全部根在闭左半平面。将负实根和非实共轭根合并，因子为 $1+c t$ 或 $1+c t+d t^2$，$c,d\ge0$。各因子逐系数至多为 $\exp(c t+d t^2)$，而 $\sum c$ 是一次系数，$\sum d$ 至多为二次系数。先取多项式极限再送 $\epsilon\downarrow0$ 即得 (2)。这个论证不要求 $F$ 是偶函数。

## 角度和倾斜分别处理两个方向的失衡

按实配对展开，在外腿间有 $u\cdot u=v\cdot v=0$，跨类为 $\eta$，接 $Y$ 场为 $\alpha$，接 $X$ 场为零。故所有项非负。两腿分别到 $Y$ 场的权至多是相应的 $Y$ 均值之积，由[同号二阶的比较](probe.md#混合二阶导数的平方根)用于 $Y,Z$ 平面及 $X$ 的实背景。因而
$$
    \langle B\rangle=\alpha(qm_f+q^{-1}m_g),\qquad
    \langle B^2\rangle\le\alpha^2(qm_f+q^{-1}m_g)^2+2\eta K(f,g).
$$
另一方面，[两次标记](slice.md#两个转动的差)的质量
$P=\langle(Y_fY_g-W_f W_g) Z_f Z_g\rangle$
恰要求两枚指定腿各自到 $Y$ 场，另外两枚彼此相连。确实两枚 $Y$ 互接的项与 $W$ 互接的项相消。只保留 $[t^4]F$ 中两枚 $u$、两枚 $v$，每类各选一枚接 $Y$ 场，余下两枚互接。四种选择消去两个阶乘，得
$$
              \alpha^2\eta P\le [t^4]F .
$$
选 $q$ 使 $q m_f=q^{-1}m_g$，由 (2) 得
$$
          P\le C\frac{(\alpha^2 m_f m_g+\eta K(f,g))^2}
                            {\alpha^2\eta}.
$$
若 $m_fm_g\le 2K(f,g)$，令 $e=Y$，用 $Z,W$ 平面中的两个单位向量 $a,b$ 使 $\eta=m_fm_g/K(f,g)$。否则令 $a=Z,b=-Z$，保持 $\eta=2$，并取
$$
       \alpha=\sqrt{2K(f,g)/(m_fm_g)},\qquad
                  e=\alpha Y+\sqrt{1-\alpha^2}\,W.
$$
两种选择都使两项相等，得到 (1)。零值可先补正边、正场和正表再取极限。时间方向的倾斜使两枚接场腿的因子同时变小，而无需将场表作为第三类外腿。

## 弱场带的后果

[弱场带中的指数尾](gap.md)于是对 $N=4$ 和任意 $0\le h\le1$ 同样成立。确实在该文 (8) 用上面的 (1) 代替三个未来零向量，取 $f,g$ 分别为两条普通边的端点指示和。对 (5) 的首个比较，$N=4$ 时两个背景 $hX$ 与 $hX+v\lambda Y$ 跨两根轴，仍须说明半圆式的适用性。下面给出一条直接的证明。

固定 $X$ 的实背景，在 $Y,Z$ 平面使用引入 $p,q$ 的[两荷源锥定理](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。$p,q$ 的系数满足总荷平衡，实稳定逼近保留这一性质。因而[半圆式末节的平面证明](../../../ising-to-o-n/work/ising-ii/semicircle.md#圆周和三分量的另一种微分证明)对 $Y,Z$ 也可用，所有 $X$ 场原样保留。更明确地，置 $p=(x-\mathrm i y)/2$、$q=(x+\mathrm i y)/2$，$x$ 是任意实表，$y$ 逐点严格正。在独立的下、上半平面中由总荷平衡及 $p\mapsto\mathrm i p,q\mapsto-\mathrm i q$ 得无零性。对数的一次 $p_i$ 导数取上半平面值，由一元根的位置和局部一致收敛。在真实平面点其虚部即 $Z_i$ 的均值。沿多圆盘对角线的 Schwarz 比较给该文 (7)，将 $hX$ 固定，只在 $Y,Z$ 平面作半圆插值即可。辅助 $Z$ 场送零时，极限导数正是空轴二点。两端读数分别是 $K,U$，得到所需的 (5)。其余步骤不变。

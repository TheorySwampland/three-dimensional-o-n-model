# 两根柱的投影混合只有一个特别小的本征值

[投影 Poincaré 不等式](projection.md)只对每一张真实图分别成立。混合以后，常数是否仍为体积量级，恰好取决于用投影辨别图标号时的错误率。下面把唯一可能的慢模和相应 Poisson 方程单独提取出来。其余各模的谱隙一致不小于体积的倒数。

## 一　投影与混合

取两张有限零场球面铁磁图，记概率为 $P,Q$，分量数 $N\ge3$。在共同的有限非空点集 $S$ 上，假定两图各点的关联边强之和至多 $D_0$。它们在 $S$ 内的边也可以不同。取 $1\le d\le N-2$，保留各点在同一 $d$ 维空间内的投影 $z_i$，记记录律为 $P_z,Q_z$。下面使用
$$
 \begin{gathered}
  k=|S|,\qquad \lambda=\tfrac12(P_z+Q_z),\qquad
  p=\frac{dP_z}{2d\lambda},\quad \ell=\log\frac{p}{1-p},\qquad
  f=2p-1,\quad \delta=\lambda[p(1-p)],\\
  A_i=I-z_i z_i^{\mathsf T},\qquad
  (u,v)_A=\sum_{i\in S}\partial_i u\cdot A_i\partial_i v,\qquad
            |du|_A^2=(u,u)_A .
 \end{gathered}
$$
于是 $p$ 是按等概率抽图后给定记录的后验概率。写 $\alpha=\int\sqrt{dP_z\,dQ_z}$，有
$$
  \tfrac14\alpha^2\le\delta\le\tfrac14\alpha,\qquad
   \tfrac12\lambda[\min(p,1-p)]\le\delta\le\lambda[\min(p,1-p)],
       \qquad \lambda f=0,\quad\lambda f^2=1-4\delta .              \tag{1}
$$
前两项分别由 $\alpha=2\lambda\sqrt{p(1-p)}$ 和逐点比较得到。

在 $\lambda$ 上使用正号扩散算子 $\mathcal L$，二次型为 $\lambda|du|_A^2$。记去掉常数以后从小到大计重数的本征值为 $\nu_1,\nu_2,\ldots$。$\mathcal L_P,\mathcal L_Q$ 是两个分量上用同一 $A$ 定义的算子。它们在球乘积内部有通常的加权散度形式，例如对 Lebesgue 密度 $\rho$，
$$
             \mathcal L u=-\rho^{-1}\sum_i
                             \operatorname{div}_i(\rho A_i\partial_i u).
$$

以下常数只依赖于 $N,D_0$。若 $\delta\le1/8$，则
$$
 \boxed{\qquad
       c\,\delta/k\le\nu_1\le C k\delta,\qquad
                   \nu_2\ge c/k .
       \qquad}                                                       \tag{2}
$$
令 $\psi$ 为均值零的 $\mathcal L\psi=f$ 的解，则
$$
 \boxed{\begin{aligned}
 \frac{c}{k\delta}
      &\le\lambda |d\psi|_A^2\le C k/\delta ,\\
 \lambda\!\left[p(1-p)\big((\ell,\psi)_A\big)^2\right]
      &=\tfrac12 P_z(\mathcal L_P\psi)^2+
            \tfrac12 Q_z(\mathcal L_Q\psi)^2-\lambda f^2
          \ \ge\ \frac{(1-4\delta)^2}{4\delta}.
 \end{aligned}}                                                      \tag{3}
$$
此处 $P_z(\mathcal L_P\psi)^2$ 表示平方后再取期望。第二行的左侧为给定 $z$ 后两张图上算子值的条件方差再取平均。这一项可以很大，即使各图对同一投影分别有体积阶的 Poincaré 上界。

## 二　光滑性与谱

把 $S$ 上独立均匀球面的投影律记为 $\sigma$。两图密度相对 $\sigma$ 均光滑到闭单位球乘积且有严格正下界。事实上先把未读的点积分掉，在 $S$ 各点写
$s_i=(z_i,r_i n_i)$，$r_i^2=1-|z_i|^2$，对单位向量 $n_i$ 作独立均匀平均。将指数展开，逐点只剩 $r_i$ 偶次幂，紧集内各阶导数都可逐项计算。正下界可以依赖于具体图。

相对 $\sigma$ 的任一图密度记为 $a$。对 $r_i>0$，微分 $\log a$ 即对 $i$ 点总邻场 $b_i$ 在
$$
              w\ \longmapsto\ (w,-n_i(z_i\cdot w)/r_i)
$$
方向的内积取条件期望。该方向模平方是 $w^{\mathsf T}A_i^{-1} w$，因此
$$
     \partial_i\log a\cdot A_i\partial_i\log a\le D_0^2,\qquad
                       |d\ell|_A^2\le4D_0^2 k .                     \tag{4}
$$
边缘处由连续性得到相同结论。

为处理边缘退化，把 $\lambda$ 相对 $\sigma$ 的密度提升回 $S$ 上的乘积球面，乘在独立均匀先验上。在该紧流形上取通常的加权球面 Laplace 算子，限制到逐点隐藏坐标正交群的不变函数。它与这些群作用交换，故这个限制是自伴的。限制后的二次型恰好是 $\lambda |du|_A^2$，因为投影函数的球面梯度就是可见欧氏梯度的切向投影。同样的方法给出 $\mathcal L_P,\mathcal L_Q$。固定图时，紧流形上的正密度扩散一致椭圆，故谱离散而核只有常数。光滑均值零的右端有唯一光滑的均值零解，且群不变性保持。下文关于算子值和分部积分的等式也可直接在提升后的球面上计算。

## 三　两种方差的差额

写
$$
        V=\operatorname{Var}_\lambda u,\qquad
        V_{\rm in}=\tfrac12\operatorname{Var}_{P_z} u+
                          \tfrac12\operatorname{Var}_{Q_z}u .
$$
分解方差及 Cauchy 给
$$
      V-V_{\rm in}=\tfrac14(P_z u-Q_z u)^2
                       =[\lambda(fu)]^2\le (1-4\delta)V .
$$
对两张图各用[单图不等式 (3)](projection.md#一模型和结论)，得到
$$
             4\delta V\le V_{\rm in}\le C k\,\lambda |du|_A^2 .
$$
这证明首个下界。如果再要求 $u\perp f$，则 $V=V_{\rm in}$，极小极大原理给 $\nu_2$ 的下界。反向以 $f$ 作测试，由 $df=2p(1-p)d\ell$ 及 (4) 得
$\lambda |df|_A^2\le 4D_0^2 k\delta$，由此证完 (2)。

特别地，当 $k^2\delta$ 充分小时首个非零本征值是单的。取对应均方范数为一的本征函数 $\varphi$，选符号使 $\lambda(f\varphi)\ge0$。将 $f$ 展开并对第二个本征值及以上使用下界，即得
$$
                 \lambda\big[(f-\varphi)^2\big]\le C k^2\delta .
$$
因此仅在足够精确的图标号辨别出现时，才有一个远慢于体积量级的模。该模近似于后验差本身。

## 四　条件平方差和过渡区域

$\lambda |d\psi|_A^2=\lambda(f\psi)$，上界由 (2) 与 Cauchy 得到。另一方面在内部逐点
$$
      \mathcal L\psi=p\mathcal L_P\psi+(1-p)\mathcal L_Q\psi,\qquad
             \mathcal L_P\psi-\mathcal L_Q\psi=-(\ell,\psi)_A .
$$
分部积分给出
$$
      1-4\delta=\lambda(f^2)=
             2\lambda\big[p(1-p)(\ell,\psi)_A\big].
$$
按 $p(1-p)d\lambda$ 使用 Cauchy 得 (3) 第二行下界，等号部分是条件方差公式。用 (4) 再得 (3) 第一行下界。

还有一组逐个区间的必要条件。若 $u\in\mathbb R$ 满足
$$
             4e^{|u|+1}\delta\le1/8,
          \qquad C_u=\{|\ell-u|\le1\},
$$
则
$$
 \boxed{\begin{gathered}
          c\delta/k^2\le\lambda(C_u)\le 4 e^{|u|+1}\delta,\\
   \lambda[\mathbf1_{C_u}|d\ell|_A^2]\ge c\delta/k,\qquad
   \lambda[\mathbf1_{C_u}|d\psi|_A^2]
                      \ge c e^{-|u|}/(k\delta).
 \end{gathered}}                                                     \tag{5}
$$
确实 $p(1-p)\ge e^{-|\ell|}/4$，所以 $|\ell|\le |u|+1$ 的概率至多是第一行右侧。在 $f$ 的配对中取测试 $g(\ell-u)$，其中 $g$ 是光滑不减函数，$-1$ 左边取 $-1$，$1$ 右边取 $1$。在上述小概率集以外 $g(\ell-u)=\operatorname{sgn}f$，故
$$
      \lambda[fg(\ell-u)]
             \ge\lambda |f|-2/8\ge1-4\delta-1/4\ge1/4 .
$$
由分部积分，左侧等于 $\lambda[g'(\ell-u)(\ell,\psi)_A]$。用 Cauchy、(3) 的上界，得 (5) 的第一个梯度下界。再用 (4) 便得概率下界。反向先用 (4) 和 $C_u$ 的概率上界，得另一个梯度下界。因此不能只看两张图中各自占绝大多数的样本估计混合算子。

## 五　同心长短柱的数量级

在[同心的长短自由柱](overlap.md#三长短柱的同一张中心面)中，若原柱固定中心有异常，$N\ge5$，取 $i,L-i$ 均与 $L$ 同阶，$S$ 为半厚度 $\lceil C_*L/\log L\rceil$ 的中心内带，$C_*$ 充分大。由[四维隐藏方向的亲和度](radius.md#一内带与结论)，对任意预选的 $d=N-4$ 维投影都有
$$
                \alpha\le e^{-cL\log L}.
$$
特别 $N=5$ 可只用标量。另一方面，有 $\delta\ge e^{-C L\log^2 L}$。为此取短柱的半长 $l=L-i$。记首值归一的转移为 $T$，端向量为 $b$，$Z_m=\langle b,T^m b\rangle$，短柱从中心数第 $j$ 层的真边缘为 $p_j$。由[路径代价 (2)](action.md#结论)及[柱端上界](../ising-ii/center.md#结论)，
$$
            \sum_{j=1}^{\lfloor l/2\rfloor} V_T(p_j)
                                    \le C L\log^2 L .
$$
故可在 $l/4\le j\le l/2$ 选 $V_T(p_j)\le C\log^2 L$，此时半厚度 $j$ 的带包含 $S$。读出这条更大带上的全自旋，短柱相对长柱的熵恰为
$$
       2p_j\log\frac{a}{T^{2i}a}+\log(Z_{2L+2i}/Z_{2L-2i}),
                       \qquad a=T^{l-j}b .
$$
第二项非正。首项至多 $4i V_T(p_j)$。确实以 $p_j$ 自耦合的最优一步核反复走 $2i$ 步，在条件期望中对 $T^{2i}a$ 用 Jensen，下界中的端函数在 $p_j$ 下抵消，每步相对转移的代价就是 $V_T(p_j)$。亦见[自耦合检验](../center-time/concave.md#联合凸性)。因此 $D(P_z\Vert Q_z)\le C L\log^2 L$，而 $\alpha\ge\exp(-D(P_z\Vert Q_z)/2)$。由 (1) 即得所述下界。结合 (2)、(5) 有
$$
 \begin{gathered}
        e^{-CL\log^2 L}\le\nu_1\le e^{-cL\log L},\qquad
                       \nu_2\ge c(\log L)/L^3,\\
   \lambda\big[\mathbf1_{\{|\ell|\le1\}} |d\psi|_A^2\big]
                                               \ge e^{cL\log L}.
 \end{gathered}
$$
此处的真实图均以记录带的中心为柱中心。混合的首个谱隙比[一端延长时的整带上界](ramp.md#五整个带上的确定测试)还小，但记录和两份图都已改变。式 (5) 的巨大导数来自混合律的 Poisson 解，没有把这个解的方差或梯度转成单根原柱的异常。

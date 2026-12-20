# 给定整张平面后的半空间极端性

## 一　结论

考虑三维最近邻零场单位球面铁磁，$2\le N<\infty$，固定 $0<\beta<\infty$。设最大平移不变态磁化长度 $m_*=0$，记唯一平移不变 Gibbs 态为 $\pi$。沿一个坐标方向取层 $X_j$，写 $P=\{z=0\}$，$H=\{z\ge1\}$，$\mathcal X_0=\sigma(X_0)$，对任意有限 $D\subset H$ 记
$$
        \mathcal F_D=\mathcal X_0\vee\sigma(s_i:i\in H\setminus D),
           \qquad \mathcal F_\infty=\bigcap_{D\Subset H}\mathcal F_D .
$$
事件域按 $\pi$ 完备化。则有
$$
                 \boxed{\qquad\mathcal F_\infty=\mathcal X_0
                                   \pmod\pi .\qquad}                 \tag{1}
$$
等价地，对 $\pi$ 的几乎每张平面 $X_0=x$，给定该平面后的正半空间律是相应半空间 Gibbs 规格的极端态。负半空间也一样。

作为推论，对任一全格 Gibbs 态 $\eta$，若其在两个**闭半空间**上的边缘分别绝对连续于 $\pi$ 在相应闭半空间上的边缘，则 $\eta=\pi$。这里不要求两半空间边缘有一致有界的密度，也不预先假设 $\eta$ 的整面 Markov 性。

证明使用[参考态的整面 Markov 性](../ising-ii/plane.md#整层-markov-性)、[两轴不变态的唯一性](../os/vector/bridge.md#结论)及以下远面互信息上界。仅由 $\pi$ 的全格尾平凡不能直接交换事件域的交和并。

## 二　固定高度薄片对条件尾的信息

令 $\Lambda_R=[-R,R]^2\cap\mathbb Z^2$，$A_R=|\Lambda_R|$，固定 $m\ge1$，记 $Y_R=s_{\Lambda_R\times[1,m]}$。有
$$
              \lim_{R\to\infty} A_R^{-1}
                   I_\pi(Y_R:\mathcal F_\infty\mid X_0)=0 .          \tag{2}
$$
互信息取自然对数。对事件域，可用有限可测分割的上确界定义。

取充分大的整数 $k\ge 2m$，$R\ge k$，令 $D=\Lambda_R\times[1,k-1]$，$U=s_{\Lambda_R\times\{k\}}$，$V$ 记 $D$ 侧壁外与其相邻的自旋。给定 $X_0,U,V$ 后，$D$ 内部的条件律不再依赖其它外部信息。由数据处理和链式法则，
$$
 \begin{aligned}
 I_\pi(Y_R:\mathcal F_\infty\mid X_0)
   &\le I_\pi(Y_R:U,V\mid X_0)\\
   &\le I_\pi(Y_R,X_0:U)+C_\beta k(2R+1).
 \end{aligned}                                                       \tag{3}
$$
确实侧壁点数为 $O(k(2R+1))$。任意单点条件密度相对于球面先验有固定的正上下界，无论条件包含哪些其它点，故将 $V$ 逐点给出只需式中代价。

对第一项有
$$
                  I_\pi(Y_R,X_0:U)\le
                C_{\beta,N} A_R\log^2(2k)/k .                         \tag{4}
$$
说明此处允许整张无限 $X_0$。使用[全分量内外联合律的乘积上界](../ising-ii/prism/joint.md#第一步投影)，将其中心立方体换成片 $\Lambda_R\times\{k\}$，各层缓冲换成该片的最大范数邻域。取厚度单位 $w=\lfloor k/256\rfloor$。于是 $Y_R$ 和整面 $X_0$ 均在 $64w$ 邻域外；取 $k$ 足够大可令 $w\ge2$。下面列出形状变化在该证明中涉及的估计。

* 厚度 $a w$、$1\le a\le64$ 的矩形邻域边长为 $2R+1+2aw,2R+1+2aw,1+2aw$。每张壳的点数至多 $C A_R$，相隔至少 $w$ 的两壳间按到片的距离线性插值，角速度的 Dirichlet 代价至多 $C_\beta A_R/w$。
* 在[第一组投影](../ising-ii/prism/joint.md#第一步投影)与[固定纬圈](../ising-ii/prism/projection.md#固定纬圈的交比)的两次比较中，这使混合导数界变为 $C_\beta A_R\min(1/t,1/s,1/(wts))$。面场强度取 $w^2$ 时，每面的固定误差为 $O(A_R/w)$。积分和比较自由子图的代价均为 $O(A_R\log^2(2w)/w)$。这些步骤只用两侧窗口分离，不要求外侧所观测的位置数有上界。
* 在[最后的圆周](../ising-ii/prism/joint.md#最后一个圆周)上用同样的距离插值得 $O(A_R/w)$。其余条件参考和逐次积分不变。$N=2$ 时只需此步。

这正是[平行薄片比较](../os/vector/bridge.md#分离层的密度)所用的长方壳估计。先在有限大周期图上取任何有限的外侧记录，得到联合律受一份乘积参考乘 $\exp(C A_R\log^2(2k)/k)$ 支配。故互信息至多为该指数的对数。取周期极限，有限记录上用相对熵下半连续性，再增加到整个 $X_0$，即得 (4)。由 (3)–(4)，先固定 $k$ 送 $R\to\infty$，再送 $k\to\infty$，得到 (2)。

## 三　按条件尾拼接

记 $\theta$ 为关于 $P$ 的反射，$Q$ 为给定 $\mathcal F_\infty$ 的条件期望。在 $\pi$ 中先抽取 $\mathcal F_\infty$ 的记录，再按此记录条件独立抽取两份 $P\cup H$，把第二份反射到另一侧。两份记录中的 $X_0$ 相同。所得律 $\nu$ 满足
$$
           \nu(F\cdot\theta G)=\pi\big((QF)(QG)\big)
$$
对闭正半空间上的有界 $F,G$ 成立。可用标准 Borel 空间上的条件概率核定义此构造，或先用上式给出相容的有限维律。$\nu$ 在两个水平方向平移不变，因为 $\pi$ 及 $\mathcal F_\infty$ 均如此。两侧的边缘都与 $\pi$ 相同。

将 $\nu,\pi$ 限制到 $B_R=\Lambda_R\times[-m,m]$。先保留整个 $X_0$，给定它后，$\pi$ 的两侧条件独立，$\nu$ 的两个单侧条件边缘仍与 $\pi$ 一致。故
$$
 \begin{aligned}
    D(\nu_{B_R}\Vert\pi_{B_R})
       &\le I_\nu(Y_R:\theta Y_R\mid X_0)\\
       &\le I_\pi(Y_R:\mathcal F_\infty\mid X_0)
          =o(A_R).
 \end{aligned}                                                       \tag{5}
$$
第二行用拼接时的条件独立作数据处理。没有要求整份条件尾的两次记录有有限互信息。

由 (5)，$\nu$ 满足全格 Gibbs 条件律。具体地，取任一固定有限区域 $D_0$ 和包含它及全部近邻的固定有限窗 $B_0$，先选 $m$ 使 $B_0$ 位于 $[-m,m]$ 内。在 $B_R$ 中放入至少 $c_{B_0} A_R$ 个互不相交、互不相邻的 $B_0$ 的水平平移。在 $\pi$ 下给定所有 $D_0$ 拷贝以外、$B_R$ 内的记录后，各拷贝条件律为相应的原 Gibbs 核之积。对 (5) 用熵链式法则，先保留这项条件熵，再用相对乘积律的熵下界和条件减少的凸性，得
$$
 D(\nu_{B_R}\Vert\pi_{B_R})
 \ge c_{B_0}A_R\,\mathbb E_\nu
 D\big(\nu(ds_{D_0}\mid s_{B_0\setminus D_0})
                  \Vert\gamma_{D_0}(ds_{D_0}\mid s_{\partial D_0})\big).
$$
这里用了 $\nu$ 的水平平移不变性。送 $R\to\infty$，再增大有限窗 $B_0$，就有全部 Gibbs 等式。由两轴不变态唯一，$\nu=\pi$。

所以任一实有界 $F$ 满足
$$
     \pi\big((QF)^2\big)=\pi(F\cdot\theta F)
          =\pi\big(\pi(F\mid X_0)^2\big).
$$
第二个等号用原参考态整面 Markov 性。因 $\mathcal X_0\subset\mathcal F_\infty$，两个投影相同，得 (1)。为传到逐平面结论，取正半空间可数决定族中的柱函数 $F$，让 $D$ 沿固定序列穷竭 $H$。将有限集合条件期望按 $X_0$ 分解，在几乎每个 $x$ 下都是该半空间律给定 $H\setminus D$ 的条件期望。由反向鞅收敛及 (1)，在几乎每个 $x$ 下，全部决定族对半空间尾的条件均值均为常数。故条件律的尾平凡，等价于它在相应规格下极端。

## 四　两个半空间分别绝对连续

令 $\eta$ 为开头所述的全格 Gibbs 态。给定 $X_0=x$，$\eta$ 的正、负半空间条件边缘分别绝对连续于 $\pi$ 的相应条件边缘，对 $\eta$ 的几乎每个 $x$ 成立。两者都是同一相应半空间规格的 Gibbs 态。由已证的条件极端性，两边分别相等。这里使用一般事实，绝对连续于极端 Gibbs 态的同规格 Gibbs 态必与它相等，因为两者的密度在每个有限集外部可测。

再给出整个负半空间，$\eta$ 在正侧的条件律仍是同一半空间规格的 Gibbs 态。将这些条件律对负侧平均，得到刚才识别的极端条件边缘，故其中几乎每份都等于该边缘。于是 $\eta$ 给定 $X_0$ 后两侧也条件独立，完整的条件律等于 $\pi$ 的条件律。由于 $\eta_{X_0}\ll\pi_{X_0}$，得到 $\eta\ll\pi$，由[全格尾平凡](../continuity/face.md#定理)即得 $\eta=\pi$。

只给一侧的绝对连续时，上述论证仍说明该侧给定平面和整个另一侧后的条件律与 $\pi$ 相同，但尚未由此识别平面本身或另一侧的边缘。

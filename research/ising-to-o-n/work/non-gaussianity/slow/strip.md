# 在不同真镜面上读低频磁探针

**研究推导，待复核。** 采用[带内算子](../arrival/slab.md#零和磁窗的算子界)的三维最近邻球面模型、固定有限 $N\ge2$、偶周期磁化率端点 $\beta_*$ 的平移不变态。不要求 W。这里增加一个**向外**的普通二点条件，在方差单位控制非零和磁窗的带内算子，再对各自的真镜面取一侧预测。各层的镜面可以不同，计数同时超过门槛的概率可压到任意负幂。

## 向外的条件

令 $X_i=\sqrt2 s_i^1$，$g_s=\langle X_0 X_{s e_1}\rangle$，$X_s^{\rm sum}$ 为普通二点在 $Q_s$ 中的和。给尺度 $s$ 以如下条件，$\delta>0,C<\infty$ 固定，
$$
       g_D\le C(s/D)^{1+\delta} X_s^{\rm sum}/s^3
                                         \qquad(D\ge s).             \tag{1}
$$
例如只需 $X_D^{\rm sum}/X_s^{\rm sum}\le C(D/s)^{2-\delta}$，由[轴值和与盒和](../../large-charge/tensorhardy.md#轴值和与盒内和)。若普通盒和的对数上指数小于二，则对某个固定 $\delta$ 可在正下密度的二进尺度得到 (1)。事实上写 $x_j=\log_2 X_{2^j}^{\rm sum}$，$p=2-\delta$ 取在上指数和二之间。$H_j=\max_{l\ge j}(x_l-pl)$ 最终至少线性下降，即 $H_j\le-cj$ 于充分大 $j$。每步下降至多 $p$，只在 $H_j=x_j-pj$ 时下降，故这样的指标有正下密度。其余半径用单调性和固定倍率的盒和比较。若只有**实际时间**的上指数小于二，尚未由此得到 (1)。

取任意非负窗 $f$，支在厚度 $2s$ 的一条带中且包含于某个 $s$ 盒，按 $\langle X_f^2\rangle=1$ 归一。于是 $(\sum f)^2\lesssim s^3/X_s^{\rm sum}$，见[稀疏性](half.md#稀疏性)。带的两侧各加 $d$ 层空隙，记通过这条带、在内插入 $F$ 的传递为 $\mathcal T_d(F)$。两端都用平移后同一整层的 $L^2$，矩阵元由两端函数及 $F$ 的共同平均给出。写 $T$ 为平移一层的零插入 Markov 传递，是正自伴收缩。

## 方差单位的插入

有一致的
$$
 \begin{aligned}
      \|\mathcal T_d(e^{tX_f})\|&\le
             \exp\big((1+C'(s/d)^{1+\delta})t^2/2\big)
                              &&(d\ge4s,\ t\in\mathbb R),\\
      \|\mathcal T_d(X_f)\|&\le C''\sqrt{s/d}
                              &&(d\ge8s).
 \end{aligned}                                                       \tag{2}
$$
还可对 $\sin(tX_f)$ 用
$$
      \|\mathcal T_d(\sin(tX_f))\|
                   \le C'' |t|\big(\sqrt{s/d}+t^2\big)
                                  \qquad (|t|\le1,\ d\ge8s).
                                                                    \tag{3}
$$

首行照[重复传递](../arrival/slab.md#零和磁窗的算子界)的办法，把 $\mathcal T_d^*\mathcal T_d$ 的 $k$ 次幂放到 $2k$ 条连续的带中，相邻的窗取镜射。两端用同一有界函数，先按其上确界付费。磁窗之间的平移二点在距 $j$ 条带时至多 $C(s/(dj))^{1+\delta}$，因为其格点间法向距离至少 $dj$，用 (1)、窗总权及轴值上界即可。单窗方差一，故整份磁源的方差至多 $2k (1+C'(s/d)^{1+\delta})$。用[单轴源高斯界](../amplitude/tilt.md#一根外腿的高阶相对估计)，再在正算子的各有界向量谱测度中送 $k\to\infty$，得首行。允许 $f$ 没有镜射对称性。

为证次行，记 $K=\mathcal T_{4s}(X_f)$，宽度 $w=10s$，空插入即 $T^w$。在复 Hilbert 空间取单位向量 $a$，令 $l=d-4s$，$b=T^l a$。对任意复数 $t$，
$$
      |\langle b,\mathcal T_{4s}(e^{tX_f})b\rangle|
                   \le e^{C_1 |t|^2}\|b\|_2^2 .
$$
确实在期望中取两端的 $|b|$ 和实场 $\Re t$，再用首行即可。$|t|\le1$ 时，展开到一次的余项按 $C |t|^2$ 上控，因为 $X_f^2 e^{|X_f|}\le C(e^{2X_f}+e^{-2X_f})$，后两项的算子范数同样有界。选择 $t$ 的相位使 $t\langle b,Kb\rangle$ 为非负实数，遂得
$$
          |t|\,|\langle b,Kb\rangle|
                       \le C |t|^2+\langle b,(1-T^w)b\rangle
                       \le C |t|^2+C w/l .                         \tag{4}
$$
末步用 $\sup_{0\le u\le1}u^{2l}(1-u^w)\le C w/l$。取 $|t|=\sqrt{s/d}$，再对 $a$ 作复极化，由 $\mathcal T_d(X_f)=T^l K T^l$ 得
$$
      \|\mathcal T_d(X_f)\|\le
             2\sup_{\|a\|_2=1}|\langle T^l a,K T^l a\rangle|
                               \le C\sqrt{s/d}.                    \tag{5}
$$
最后在实轴上用 $|\sin(t X_f)-tX_f|\le C |t|^3(e^{X_f}+e^{-X_f})$，由首行及 (5) 得 (3)。

## 一枚可在镜面判别的事件

以下只需 (5) 的一般窗版本。用 $\xi_0$ 表磁窗前方的起始整面，近端离窗至少 $d$，远端用对称的空隙。令
$$
       D=\sin(tX_f),\quad
       U=\mathbb E[D\mid \xi_0],\quad
       E=\{U>a |t|\},\qquad 0<|t|\le1,\quad a>0 .
$$
记 $M_E$ 为该层上乘 $\mathbf1_E$ 的算子。若 $l\ge 2d+2s$，则
$$
  \boxed{\qquad
       \|T^l M_E T^l\|\le
           \frac{ \|\mathcal T_d(D)\|
                            +C\sqrt{(2d+2s)/l}}{a |t|}.
          \qquad}                                                   \tag{6}
$$
确实固定实单位向量 $q$，$r=T^l q$，置 $w=2d+2s$。由事件的定义，
$$
    a|t|\langle r,M_E r\rangle
                \le\mathbb E[\mathbf1_E r(\xi_0)^2 D].
$$
将右边的一个 $r(\xi_0)$ 换成 $(T^{l-w}q)(\xi_w)$。二者差的平方均值为 $\|T^{l-w}q\|_2^2-\|T^l q\|_2^2\le Cw/l$，先取条件均值再用谱定理即可。$|D|\le1$，所以替换代价至多 $C\sqrt{w/l}$。替换后是 $\mathbf1_E r,\ T^{l-w}q$ 两端的带内矩阵元，给出 (6)。换号可同时处理 $|U|>a|t|$，代价乘二。

## 相隔更远的一批真镜面

令 $R=2^n$，在满足 (1) 的各二进 $s\le R$ 至多取一枚上述磁窗，允许其前方起始镜面和位置每层各自指定，全部法向平行。窗和起始镜面的最近法向距离为 $d_s=A s$，$A$ 为充分大固定整数。镜面之间的距离至少 $B\max(s,s')$。例如在同一根坐标轴上依次取 $2Bs$ 为面的位置，窗向同一方向平移 $A s+s$。对任意 $a,\theta,m>0$，先取非零 $|t|$ 足够小，再取 $A$ 充分大，最后取 $B$ 足够大，便有
$$
       \Pr\left\{\#\left\{s:
              |\mathbb E[\sin(t X_{f_s})\mid\xi_s]|>a|t|
                     \right\}\ge\theta n\right\}
                                \le C R^{-m}.                       \tag{7}
$$
事实上 (5)、(6) 在 $l_s=\lfloor Bs/4\rfloor$ 使每个夹住事件的算子范数任意小。按镜面位置排序，任一子表上的这些事件的交概率可以写成夹住后的算子及中间剩余零插入传递的乘积的真空矩阵元，因为每个事件仅在该层真自旋上判别。故至多是各自的小量之积。再对所有子表求并即可。

这里使用的是整层真自旋所给的条件均值。(7) 不允许每项改成各自的部分报告后验，再把这些不同的后验事件当作各自单层上的函数。(6) 另需镜面间隔比它到磁窗的距离大，不能将所有窗及不同镜面都移到同一个切口上。

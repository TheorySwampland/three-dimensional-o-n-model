# 纯点匹配给出的有界楔操作和态距离

**条件定理，研究推导待复核。** 沿用[弱压缩](compress.md#结论)的 GG 与 XY 输入。只加互离纯单位点匹配，其它是两侧的模型和场网约定。对面楔为 $W'$，取
$$
             N=\mathcal M(W')',\qquad N_R=\mathcal F_R(W).
$$
由[GG 实质量上的场网对偶](../lattice/shifter.md#结论)及[楔上的等式 (4) 后一段](../lattice/chargefield.md#完成带荷的局部代数)，$N_R'=\mathcal F_R(W')$。在 XY 使用[有序词和几何模共轭](../../../ising-to-o-n/work/xy-cft/action/pair.md#有序词的实闭包)时，$N=\mathcal M(W)$。若只提升 $\mathcal M(W)$ 中的操作，下面也给出不用 XY 楔对偶的证明。

## 结论

每个 $N$ 中的收缩 $X$ 都有 $N_R$ 中的收缩 $X_R$，使
$$
       X_R v_R\to Xv,\qquad X_R^*v_R\to X^*v
               \quad\text{对每份强收敛 }v_R\to v .                 \tag{1}
$$
允许固定有限矩阵，也可按行列的整数权之差保持荷号。反向每个一致有界列的任一弱压缩都在 $N$ 中。这个结论以**同一楔**为定位，不要求[双锥传递](lift.md#结论)中的二点尾，也没把楔的交集与极限互换。

例如对两列强收敛的单位向量 $v_R\to v,w_R\to w$，有
$$
 \lim_R\sup_{\substack{Y\in N_R\\0\le Y\le1}}
         \{(v_R,Yv_R)-(w_R,Yw_R)\}
      =\sup_{\substack{Y\in N\\0\le Y\le1}}
         \{(v,Yv)-(w,Yw)\}.                                        \tag{2}
$$
这就把两份限制态的范数距离传入极限。任意固定有限组强收敛向量的矩阵元的实线性组合也可同样取上确界。上界取近极值的弱压缩子列，下界先对目标正收缩的平方根用 (1)，再取模平方。这个比较包括不同荷态在整个楔上的检验。

## 一个交换代数中的逼近

令 $\mathcal B$ 为作用在 $\mathcal K$ 上的冯诺依曼代数。对任意两向量 $v,w$，记
$$
          \epsilon=\sup_{0\le Y\le1,\ Y\in\mathcal B}
                                \big((w,Yw)-(v,Yv)\big).
$$
则存在 $\mathcal B'$ 中的收缩 $T$ 使
$$
                              \|Tv-w\|\le\sqrt\epsilon.              \tag{3}
$$
确实取自伴泛函 $\omega_w-\omega_v$ 的 Jordan 正部 $\varphi$，其质量为 $\epsilon$，且 $\omega_w\le\omega_v+\varphi$。令 $(\pi,\eta)$ 为 $\varphi$ 的 GNS 表示和循环向量，$\|\eta\|^2=\epsilon$。在相应两空间的直和中，
$$
                   Yv\oplus\pi(Y)\eta\longmapsto Yw
$$
为良定义收缩，用 $Y^*Y$ 测试上述序即可。它交织 $\mathrm{id}\oplus\pi$ 与原表示，定义域闭包是约化空间，故在正交补上延为零仍交织。第一分量就是所需 $T$，在 $Y=1$ 的误差只由第二分量给出。

## 保留整个有限列的作用

取目标有限列 $v_1,\dots,v_m$，令 $w_i=Xv_i$。在真实空间任取对应的强收敛列 $v_{i,R}$、$w_{i,R}$，并以 $v_R,w_R$ 表这些向量的列直和。用
$$
                \mathcal B_R=M_m(\mathcal F_R(W'))
$$
作 (3) 中的代数。则所得 $\epsilon_R\to0$。否则取近极值的正收缩矩阵再取逐项弱压缩子列，极限 $Y$ 仍为正收缩。按[任意楔元的压缩](compress.md#结论)换用对面楔，每一项均属于 $\mathcal M(W)'$。使用 XY 的楔对偶，这就是 $N'$。于是 $Y$ 和 $I_m\otimes X$ 及其伴随交换，从而
$$
                 (w,Yw)\le(v,Yv),\qquad
                        w=(Xv_i)_{1\le i\le m}.
$$
这与近极值的选择矛盾。若不使用 XY 楔对偶，只取 $X\in\mathcal M(W)$ 时也已足够。

由 (3) 得到 $\mathcal B_R'$ 中的收缩，它必为 $I_m\otimes X_R$，$X_R\in N_R$。故同一份 $X_R$ 实现整个有限列的作用。可数稠密测试向量和对角选取给每个强收敛输入上的强收敛。先把实际和目标空间各加上固定矩阵维数时，交换代数中的约束只多了恒等矩阵，弱压缩及上面论证照常成立。

最后将 $X$ 嵌入
$$
        \begin{pmatrix}
           X & (1-XX^*)^{1/2}\\
           (1-X^*X)^{1/2} & -X^*
        \end{pmatrix}.
$$
这是酉矩阵。收缩强趋于酉元时，伴随亦强收敛，由弱收敛及范数上界立即成立。取左上角得到 (1)。若另需指定整数荷，再按[有限矩阵的荷投影](../match/packet.md#从实分量到矩阵)作圆群平均即可。

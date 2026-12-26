# 局部保幺通道连同能量一起传递

**研究推导，待复核。** 取[纯点核与局部收缩矩阵](packet.md)的全部条件，保持 $K_R=R H^{\rm phys}_R$，$R$ 不必取遍所有尺度。$O$ 为有界开集，$\mathcal M(O)$ 由内部双锥生成，$\mathcal F_R(O)$ 同理。假设 XY 侧有一份可数或有限的操作表 $V=(V_a)$，满足
$$
 \begin{gathered}
    V_a\in\mathcal M(O),\qquad
    \gamma_\theta(V_a)=e^{i b_a\theta}V_a,\qquad b_a\in\mathbb Z,
       \qquad \sum_a V_a^*V_a=1,\\
     \mathcal C=\sum_a\|H^{1/2} V_a\Omega\|^2<\infty,\qquad
                 \sum_a|b_a|\|V_a\Omega\|^2<\infty .
 \end{gathered}
$$
看作从 $\mathcal H$ 到 $\ell^2(\{a\})\otimes\mathcal H$ 的等距列算子。酉演化在这个目标空间不动标签，时间和能量同样记为 $e^{itH},H$。$\gamma$ 是内部旋转，约定与[单位换荷](../realpacket/charge.md)一致。

## 结论

在任意包含 $\overline O$ 的有界开集 $O'$ 内，GG 中可取有限列局部操作 $V_{R,a}\in\mathcal F_R(O')$，另加一个荷零标签 $*$。不使用的标签填零。它们仍满足同一内部旋转律及严格的 $\sum_a V_{R,a}^*V_{R,a}=1$，各有有界时间导数。且
$$
 \boxed{\begin{aligned}
   \sum_a\|K_R^{1/2} V_{R,a}\Omega_R\|^2&\longrightarrow\mathcal C,\\
   \sum_a(1+|b_a|)\,\big|\|V_{R,a}\Omega_R\|^2-\|V_a\Omega\|^2\big|
                      &\longrightarrow0 ,
 \end{aligned}}                                                     \tag{1}
$$
这里 $V_*=0$。任一固定标签也有[两向强收敛](packet.md#输入和强收敛的含义)。导数的上界无须对逼近精度一致。证明先在 XY 完成正则化，避免强收敛的列在整份操作的能量上损失质量。

## 完成一个收缩列

给一份时间光滑的同型收缩列 $B$，置
$$
       Y=1-B^* B,\qquad
       \mathsf V(B)=\begin{pmatrix}B(1+Y)^{1/2}\\Y\end{pmatrix}.
$$
这是等距列，因为 $(1-Y)(1+Y)+Y^2=1$。$Y$ 中性，最后一个操作的荷为零，所有原标签保荷。平方根只在 $[1,2]$ 上计算。
置 $\partial=i[H,\ \cdot\ ]$。若 $\|\partial B\|\le C/\delta$，则 $\|\partial Y\|$ 及 $\|\partial (1+Y)^{1/2}\|$ 也为 $O(1/\delta)$。可用包住 $[0,1]$ 的固定围道求导。因
$$
       B(1+Y)^{1/2}-B=B(1+\sqrt{1+Y})^{-1}Y ,
$$
差项及末行作用于 $\Omega$ 后，范数之和至多 $2\|Y\Omega\|$，施 $H$ 的范数和至多
$$
          C'\left(\delta^{-1}\|Y\Omega\|+\|H Y\Omega\|\right).
                                                                    \tag{2}
$$

## 磨光时间和截断标签

固定实非负 $k\in C_c^\infty((-1,1))$，积分一。写 $k_\delta(s)=\delta^{-1}k(s/\delta)$，$V(s)=e^{isH}V e^{-isH}$。取
$$
               B_\infty=\int k_\delta(s)V(s)\,ds .
$$
它是收缩，时间导数范数至多 $\|k'\|_1/\delta$。由于 $V\Omega$ 有有限能量，
$$
         \sup_{|s|\le\delta}\|(V(s)-V)\Omega\|=o(\sqrt\delta).
$$
事实上 $|e^{isx}-1|^2/\delta\le 2x$，并逐点趋零。又 $B_\infty\Omega$ 在 $H^{1/2}$ 的图范数趋于 $V\Omega$。

令 $Y_\infty=1-B_\infty^* B_\infty$。正性给
$$
 \begin{aligned}
       \|Y_\infty\Omega\|^2
           &\le \langle\Omega,Y_\infty\Omega\rangle
            = \int k_\delta(s)\|(V(s)-B_\infty)\Omega\|^2ds
                =o(\delta),\\
       \partial Y_\infty
           &=-\int k'_\delta(s)
                  (V(s)-B_\infty)^*(V(s)-B_\infty)\,ds .
 \end{aligned}
$$
第二式由 $V(s)^*V(s)=1$ 及对平移卷积求导而来，故
$\|H Y_\infty\Omega\|=o(\delta^{-1/2})$。

现取 $\delta=1/m$，只保留 $|b_a|\le m$ 中有限多个标签，并令所得投影 $P_m$ 递增趋一。可使
$$
            \|(1-P_m)V\Omega\|^2=o(1/m) .
$$
大荷尾由绝对一阶荷可和，同一有限荷段的删失可另小于 $m^{-2}$。取 $B=P_m B_\infty,\ Z=(1-P_m)B_\infty$。则
$$
      \|Z\Omega\|=o(\sqrt\delta),\qquad
       \|HZ\Omega\|=o(\delta^{-1/2}),
$$
因为目标能量平移保持被删标签，第二式用 $k_\delta'$ 卷积。故 $Y=Y_\infty+Z^*Z$ 仍有
$$
          \|Y\Omega\|=o(\sqrt\delta),\qquad
          \|H Y\Omega\|=o(\delta^{-1/2}).
$$

由 (2) 和 $\|H^{1/2} w\|^2\le\|w\|\|H w\|$，新列 $\mathsf V(B)$ 对真空的改动在能量型域趋零，故总能量收敛。差项和末行的 $(1+|b_a|)$ 加权平方和也趋零，因为 $(1+m)o(\delta)=o(1)$。未补完的 $B\Omega$ 在这个加权范数中趋于 $V\Omega$，只须用强连续性及原加权平方和有限。Cauchy 得到 (1) 的第二式在同一空间内成立。最后 $B_\infty\to V$ 强星，$Y\to0$ 强，由有界性及固定谱段上的连续函数演算，任一固定标签也有两向强收敛。

## 移到另一份空间

固定一个 $m$，先将**尚未磨光**的收缩列 $P_m V$ 用[有界操作 (1)](packet.md#输入和强收敛的含义)在 GG 中作同荷收缩列逼近。现在用 $K_R$ 的时间演化在同一宽度 $\delta$ 上磨光。只选充分大的 $m$，使全部时间平移仍在 $O'$ 中。由实时间酉群的强传递，两向强收敛对磨光列及其任意固定阶数的时间导数都成立。确实时间导数只改积分核，在每个固定 $m$ 下一致有界，用支配收敛即可。

对两边同时作 $\mathsf V$。固定围道上的一致有界预解和预解微分公式给出所有固定标签及其时间导数的两向强收敛。也可在 $[0,1]$ 上用收敛半径严格大于 $1/2$ 的中心 $1/2$ Taylor 级数。作用于真空，$\partial V_{R,a}\Omega_R=iK_R V_{R,a}\Omega_R$，故能量不仅下半连续，而且对该固定有限列收敛。由已证的 XY 侧逼近，令 $m$ 充分慢地随 $R$ 增大即得 (1)。选择次序是先指定一份局部通道再取红外极限，没有对任意随格距变化的原操作表断言误差一致。

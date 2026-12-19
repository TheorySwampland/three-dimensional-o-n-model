# 柱体开迹上的净流与访问概率

## 结论

沿用 [一荷柱体](../../lee/line.md) 的 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，在 $\mathbb Z\times B_R$ 取横向自由边界、每条边强度 $\beta>0$。传递谱与能隙记号取自 [柱体传递算子](../../lee/spectrum.md)，$E_R=\log(\lambda_0/\lambda_1)$。第一份流跨每一截面的净流为 $1$，第二份为 $0$，两份独立。合并后每条无向边上的 $K_e$ 个副本随机编号，$A$ 为其原方向，$D$ 为把第二份反向后的方向，均取值 $\pm1$。参考方向在纵向一律向未来。对 $A$ 作均匀入出配对，记唯一双向无限轨道为 $\gamma$。

给定全体重数 $K$，对每个存在的副本 $c=(e,l)$ 置

$$
p_c=\mathbb P(c\in\gamma\mid K),\qquad
j_c=\mathbb E[A_c\mid K].
$$

设 $\mathcal C_0$ 为该图中纵向从时间 $0$ 到 $1$ 的边副本，$\mathcal L_0$ 为这些副本再加时间 $0$ 的横向边副本。定义

$$
W_R=\mathbb E\sum_{c\in\mathcal C_0}p_c,\qquad
H_R=\mathbb E\sum_{c\in\mathcal L_0}j_c^2.
$$

则对每个有限 $R$，有

$$
-\partial_{\log\beta}E_R=H_R,\qquad
\sum_{c\in\mathcal C_0} j_c=1,\qquad
j_c=\mathbb E[A_c\mathbf1_{\{c\in\gamma\}}\mid K],\qquad |j_c|\le p_c .          \tag{1}
$$

后面三个等式或不等式在重数律下几乎处处成立。若 $\beta_\chi<a<b<\beta_m$，则

$$
\int_a^b H_R W_R\,d\log\beta\longrightarrow0.                               \tag{2}
$$

特别地，对任意固定 $\epsilon>0$，

$$
\int_a^b\mathbb E
  \sum_{c\in\mathcal C_0}|j_c|\mathbf1_{\{p_c\ge\epsilon\}}\,d\log\beta
 \longrightarrow0.                                                            \tag{3}
$$

这给出新的锐性判据。只要能在任意候选中间温区内、某一无界尺度列上，证明 (2) 或 (3) 左侧保持严格正下界，就能排除该区间。尤其若能在给定重数后选一组期望大小不超过 $C W_R$ 的副本，一致承载靠下有界的净流，便足够。这里没有把这种选择当成已知。

## 条件定向

先在有限长柱体按 [一荷的有限柱构造](../../lee/line.md) 把电荷 $+1,-1$ 放在第一份的两端，第二份无源。给定 $K$，$A,D$ 是两个独立均匀的合格定向，因有编号构形的权只依赖重数，且合格条件是两套方向各自满足同一个单位净流条件。

在无限柱体中仍然如此。具体地，时间割上总副本数为 $1$ 的事件有正概率，在过去和未来各有无穷多次。这由 [一荷柱体的平稳链与单线论证](../../lee/line.md) 给出，取其中要求更强的再生层事件即可。在这种割上 $A,D$ 都被迫向前。任意两个这类割之间的内部重数给定后，两套方向各自均匀，彼此独立，且与外部方向条件独立。对两个固定割，这件事先在有限柱成立，按内部和邻近外部任一指定有限模式取极限，继而用单调类即可。用只读 $K$ 的规则向两侧找割，故条件独立与均匀性给出每个有限窗的条件律。

每段恰有一条从左割到右割的配对开迹，其余为有限圈。两无限方向上的开迹拼成 $\gamma$。给定 $K$ 后，对于一支在有限圈上的箭头，反转其 $A$ 圈并保留无向配对，不改权。因而其有符号条件均值的有限圈贡献消失，得到 (1) 的后两式。每层 $A$ 净流为一，第二式也成立。

## 能隙的导数

两份每边总数之差是 $\sum_{c\in e} A_c D_c$，故条件于重数后的均值是 $\sum_{c\in e}j_c^2$。要确认 (1) 的导数归一化，使用角变量传递核 $K_{\rm tr}$。对 $p=0,1$，$\lambda_p$ 是电荷 $p$ 扇区的单重最大特征值，单位特征向量 $\psi_p$。核对正参数可微且在固定截面上有界，故

$$
\partial_{\log\beta}\log\lambda_p
=\lambda_p^{-1}\langle \psi_p,(\beta\partial_\beta K_{\rm tr})\psi_p\rangle .
$$

右端正是平稳流在一步中的箭头总数均值，纵边全计，左右两端层内边各半计。可逐边引入形式变量 $e^t$ 乘该步所包含的权重强度，Fourier 展开非负，关于 $t$ 的导数逐箭头计数，半权边理解成该边两组独立展开的一组。固定截面的指数级数绝对可微，平稳性使左右两个半层之和等于一整层。也可先对有限长柱体中间的单步求导，再以传递矩阵长幂在对应扇区投影到 $\psi_p$。两式相减得 (1) 的第一式。它是 [有限图单位流恒等式](flow.md) 的每层版本。

## 温区积分

当 $\beta\ge\beta_\chi$ 时，[首次越界条件](../scale.md) 给出 $\Phi_\beta(Q_R)\ge1$。因此存在边界点 $y$，$G_{\beta,Q_R}(0,y)\ge c_\beta R^{-2}$。将它所在的面旋转为时间 $R$，增边到无限长自由柱体，二点函数只增不减。另一方面传递核在一荷扇区的范数给出上界 $e^{-R E_R}$，因为两个自旋乘算子模长一。故

$$
E_R(\beta)\le\frac{2\log R+C_\beta}{R}.
$$

结合 (1)，有 $\int_a^b H_R d\log\beta=E_R(a)-E_R(b)\le (2\log R+C_a)/R$。

再记三维自由态 $X_R=\sum_{x\in Q_R}G_\beta(x)$。由 [一荷线的逐点访问及计重界](../../lee/line.md)，记 $a_1(x)=\langle\psi_1,z_x\psi_0\rangle$，有

$$
W_R\le C_{a,b}\sum_{x\in B_R} a_1(x)^2
\le C_{a,b}\sum_{x\in[-8R,8R]^2}G_b(0,x).
$$

计重常数在紧正温区一致，由 [移荷估计](charge.md) 可见；第二步用一荷投影的 Gram 比较、最大行和及自由态单调性。由 [全部内壳的温度微分界](../../os/temperature.md)，$G_b(x)=o(1/(|x|\log|x|))$。在横截面逐层求和，右端为 $o(R/\log R)$。因此

$$
\sup_{\beta\in[a,b]}W_R\int_a^b H_R\,d\log\beta\to0.
$$

这就证明了 (2)。由于 $\mathbb E\sum_{c\in\mathcal C_0}\mathbf1_{\{p_c\ge\epsilon\}}\le W_R/\epsilon$，连续两次 Cauchy–Schwarz 得 (3)。

## 约束的含义

柱体上每个样本有真实的一荷轨道穿越每个截面。重数条件下的平均净流 $j$ 与某一次具体轨道的有符号通行不是同一个量。在 (2) 中可以改用任意非负、只依赖重数的函数 $h_c$，若 $\mathbb E\sum_{c\in\mathcal C_0} h_c^2\le C W_R$，则

$$
\int_a^b\bigg|\mathbb E\sum_{c\in\mathcal C_0}j_c h_c\bigg|^2d\log\beta\to0.
$$

例如 $h_c=p_c$。这说明若中间相存在，给定重数后再独立抽取一次无限轨道，用它标记的截面副本所读出的平均净流必须趋零。直接以真实单线总长度或某次未条件化的通行来代替 (1) 的能量，会漏掉这一步。

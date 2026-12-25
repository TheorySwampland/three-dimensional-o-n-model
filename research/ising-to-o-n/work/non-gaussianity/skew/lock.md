# 同时保持一枚横轴和一份平方组合

**研究推导，待复核。** [单横轴混合四阶](triple.md#两枚磁读数)有一个可以直接实现的双约束版本。它不要求把先验的横轴均值置零，也不要求末端保留无场轴之间的对称。若初段留下逐点横场、负半定二次项和已知的横轴投影，可以继续把每个位置的全部横轴压到至多二维，同时控制一根磁轴的条件方差变化。

## 代价

固定非负窗 $f$，实轴 $X,Y$ 表示该磁窗下的两个坐标。设初始律 $\pi_0$ 满足[混合四阶所用的实锥逼近](triple.md#两枚磁读数)，终局后验 $\pi$ 也满足。初始资料已经给出，下文所有期望均可相对它计算。记
$$
           U=X^2,\qquad u=\pi U,\qquad
       D_\pi=u^2-\tfrac13\pi X^4,\qquad K>3 .
$$
只要求给定报告后**两个**均值固定，
$$
         \pi Y=\pi_0 Y,\qquad
                 \pi(KU+Y^2)=\pi_0(KU+Y^2).
                                                                    \tag{1}
$$
则有
$$
        \boxed{\quad
            \mathbb E[(u-\pi_0 U)^2]
                     \le\frac4{K-3}D_{\pi_0},\qquad
            \mathbb E D_\pi\le\frac{K+1}{K-3}D_{\pi_0}.
             \quad}                                                 \tag{2}
$$
所以 $\pi Y^2$ 的方差至多是首个上界的 $K^2$ 倍。若关心[单轴振幅的终时条件](triple.md#一种细化的充分条件)，取 $N\ge5$ 与 $K=N-1$ 时，第二枚恰为未做其它报告时的总磁平方在仅观测 $Y$ 轴后的预测所对应的读数。一般使用中 $K$ 也可任取大于三的固定数。

为证 (2)，令 $m=\pi_0 Y$。两次使用[混合式 (1)](triple.md#两枚磁读数)，并以 $U,(Y-m)^2$ 作全协方差，得
$$
 \begin{aligned}
    -D_{\pi_0}
       &\le\operatorname{Cov}_{\pi_0}(U,(Y-m)^2)\\
       &=-K\operatorname{Var}u+
                 \mathbb E\operatorname{Cov}_\pi(U,(Y-m)^2)\\
       &\le -K\operatorname{Var}u+3\mathbb E D_\pi .
 \end{aligned}
$$
而 $\mathbb E D_\pi=D_{\pi_0}+\operatorname{Var}u$，移项即得。若过程终局满足 (1)，所有中间停时也保持这两个量，且 $u$ 的沿程最大平方偏差的均值至多是 (2) 第一项的四倍。

另一侧的常数也有用途。若取 $K<-1$，相同的恒等式给出
$$
          (-1-K)\operatorname{Var}u
              \le D_{\pi_0}+\kappa_{\pi_0}(X,X,Y,Y).
$$
这是在终局用 $\kappa_\pi\ge-D_\pi$ 得到的。初始律在这两轴上转动不变时右侧为零，于是 $u=\pi_0 U$ 几乎处处，对任意有限图精确成立。对于同一初始律，实际上任何 $K\ne-1$ 都有这项精确结论，因为 (1) 保持 $\pi Y=0$，而[锥方向比较](rigid.md#一根时间轴)使 $\pi Y^2=\pi X^2$。

## 容许的两项误差

仍取 $K>3$，不再要求 (1)。按初始资料作条件期望，置
$$
   m=\pi_0Y,\qquad V=\operatorname{Var}u,\qquad
   A=\mathbb E[u(\pi Y-m)^2],\qquad
   B=\operatorname{Var}\pi[KU+(Y-m)^2].
$$
则
$$
       (K-3)V\le4D_{\pi_0}+\sqrt{VB}
                             +2\sqrt{2(D_{\pi_0}+V)A}.
$$
确实在前面的全协方差中，条件均值的项改为
$-KV+\operatorname{Cov}(u,\pi[KU+(Y-m)^2])$。条件内的混合四阶另多出
$2(\pi Y-m)c$，其中 $c=\operatorname{Cov}_\pi(U,Y)$。由[三阶项的控制](triple.md#两枚磁读数)及 Cauchy 即得。若初始资料也随机，式中各个 $V,B,D_{\pi_0},A$ 可同时换成它们再取期望后的数，两个根号再用一次 Cauchy 即可。这个版本只计算首段以后横轴一次预测的增量。

## 可以实现的一段报告

取任意有限铁磁球面图，第一轴没有场，横轴向量 $Z_i\in\mathbb R^{N-1}$ 允许已有[实场、负半定二次项](../../continuity/cone-source.md#实铁磁图)，$Y$ 表其中一个固定方向在 $f$ 上的总磁窗。各点上允许已经给出部分横轴正交投影。将 $Z_i$ 中尚未给出的部分用各点自己的正交坐标表示为 $z_i\in\mathbb R^{l_i}$。在给定资料的有限图上，作逐点线性报告，可满足 (1) 且每个 $z_i$ 在终局至多有两个自由方向。

确实，令
$$
          \chi=(Y,KU+Y^2)^{\mathsf T},\qquad
          B_i=\operatorname{Cov}_{\pi_t}(z_i,\chi),\qquad
          L_i=I-B_i(\eta I_2+B_i^{\mathsf T}B_i)^{-1} B_i^{\mathsf T}.
$$
用 $\eta>0$ 正则化，$0\preceq L_i\preceq I$，$\operatorname{tr}L_i\ge l_i-2$。如[逐点软投影](../cascade/tangentline.md#软投影和极限)，以矩阵精度 $L_i\,dt$ 报告 $z_i$，各点用独立的布朗噪声。两维预测鞅的括号矩阵速率是
$$
                     \sum_i B_i^{\mathsf T}L_i B_i
                         \preceq \eta |\mathcal V| I_2 .
$$
$\mathcal V$ 为点集。先在每个有限时段令 $\eta\downarrow0$，沿用所引页的紧性与后验公式，得到 (1)。对每个有限时刻，新增密度为逐点实线性与负半定二次项的指数，所以保持所需的实锥逼近。若某些投影原来已给出，先用负半定二次项逼近固定投影条件。有限图上磁窗有界，传到终局可用条件矩鞅收敛，特别 (2) 只须终局一至四阶矩保留比较。

令 $A_i(t)$ 为累计精度矩阵，$H_i(t)=\operatorname{Cov}_{\pi_t}(z_i,z_i)$。观察每个 $z_i$ 自己的预测鞅，得
$$
          \mathbb E\int_0^\infty
                 \operatorname{tr}(H_i(t)\,dA_i(t)\,H_i(t))<\infty.
$$
按 $t$ 除，$H_i(t)$ 几乎处处收敛到终局的 $H_i$。因此 $A_i(t)/t$ 的任意聚点 $L$ 满足 $H_i L H_i=0$，而 $0\preceq L\preceq I$ 且 $\operatorname{tr}L\ge l_i-2$，所以 $\operatorname{rank} H_i\le2$。这足以断言后验支持于一张仿射平面，不必另行假设剩余参数的密度形式。

## 剩余方向的限制

把每个终局 $H_i$ 的像还原到原来全部横轴所在的空间，记其正交投影为 $P_i$。设 $Y$ 所用的原始单位方向为 $e$，$Y=\sum f_i e\cdot Z_i$。令 $p_i=\pi[X(f)X_i]$，其中此式的 $X(f)$ 就是上面的 $X$。由[横场协方差的逐点界](../../continuity/last-axis.md#两个比较)，
$$
     |\operatorname{Cov}_\pi(Y,Z_i)|\le p_i,\qquad
           P_i\operatorname{Cov}_\pi(Y,Z_i)=\operatorname{Cov}_\pi(Y,Z_i).
$$
第二式是因为给定报告后，已知的线性方向与 $Y$ 的条件协方差为零。故
$$
       \sum_i f_i p_i(1-|P_i e|)
                            \le u-\operatorname{Var}_\pi Y .          \tag{3}
$$
若初始律为零场原图，则按 (1) 左边的期望为零，因而在 $f_i p_i>0$ 的位置，指定横轴本身必在未知空间中。这说明初值不破坏横轴符号对称时，不能仅由自由方向数的减少判断这根轴受到了有效观测。可先读另一段真实横场报告，再在它的后验上应用本页。

若 $D_{\pi_0}\to0$，$\pi_0 X^2$ 有任意固定阶的一致矩，则由 (2) 及[混合磁窗](mixed.md#给定报告后的结论)，对逐点向量范数受 $f$ 控制的任意预定横窗或末端自适应横窗，终局的联合条件**中心矩**可按自身协方差作高斯计算，误差在固定阶矩中趋零。这里 $D_{\pi_0}$ 为随机时用平均趋零。对真正的空轴，$X$ 的高阶矩由该轴的实根估计控制。

本页直接实现的是 (1)，不能要求同时读到[原来的单轴振幅报告](triple.md#一种细化的充分条件)。尚缺一种构造，使得 (1) 的误差足够小而又能保证一份不消失的磁预测方差。

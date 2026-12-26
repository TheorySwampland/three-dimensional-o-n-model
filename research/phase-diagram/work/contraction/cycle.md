# 实稳定四阶圈界的最佳常数与壳内导数

研究推导，待复核。先定出[实稳定四圈比较 (5)](../disorder/stable.md#实稳定多项式的两个局部界)里的最佳常数，再应用到[只读一个分量的壳](projection.md)上。以下的壳式没有消掉全部振幅项。

## 最佳常数

设 $p$ 是实稳定多项式，在某个实点非零，$D_1,\ldots,D_4$ 沿坐标逐项非负的方向。按标签取导，方向可以重复。写
$$
       b_{ij}=-D_iD_j\log p,\qquad
       A=\sqrt{b_{12}b_{34}},\quad B=\sqrt{b_{13}b_{24}},\quad
       C=\sqrt{b_{14}b_{23}} .
$$
各 $b_{ij}\ge0$。则
$$
     \boxed{\quad
      |D_1D_2D_3D_4\log p|\le 2(AB+AC+BC).
     \quad}                                                        \tag{1}
$$
例如 $p(x)=1+x$，四个方向都为一，在零点取负号等号。这一结论也适用于锥稳定配分函数的闭锥方向，假设有同锥多项式逼近。

用[多重仿射化](../disorder/stable.md#实稳定多项式的两个局部界)形成
$$
            Q(t)=p^{-1}\Big[\prod_{i=1}^4(1+t_i D_i)\Big]p .
$$
它是实稳定多项式。为使一次项消失，若原来第 $i$ 个一次系数是 $d_i$，将 $t_i$ 替换为 $t_i/(1-d_i t_i)$，再乘上 $1-d_i t_i$。实稳定性保持，涉及至少两个不同变量且每变量仅一次的对数系数不变。得到的式子记为
$$
    1-\sum_{i<j} b_{ij}t_i t_j
       +\sum_{i<j<k} e_{ijk}t_i t_j t_k+c t_1t_2t_3t_4 .
$$
故 (1) 左边是 $|c-A^2-B^2-C^2|$。三阶界给 $|e_{ijk}|\le 2\sqrt{b_{ij}b_{ik}b_{jk}}$。

先设 $b_{ij}>0$。可把各 $t_i$ 分别乘正数，四个乘数的积为一，使新系数满足
$$
           b_{12}=b_{34}=A,\qquad b_{13}=b_{24}=B,\qquad
           b_{14}=b_{23}=C .
$$
事实上若乘数为 $s_i$，指定 $s_1s_2=A/b_{12}$、$s_1s_3=B/b_{13}$ 和 $s_1s_4=C/b_{14}$ 即可。可令 $B$ 为三者最小。

令四个变量全为 $t$，得到的实根式写作 $\prod_{i=1}^4(1+\lambda_i t)$，允许 $\lambda_i=0$。有 $\sum\lambda_i=0$ 与 $\sum\lambda_i^2=4(A+B+C)$。所以 $c\le (A+B+C)^2$，这是所需上界。

给变量 $1,3$ 用 Rayleigh 不等式
$Q_1 Q_3-Q Q_{13}\ge0$，这里 $Q$ 已中心化且已作上述缩放。在 $t_1=t_3=0,t_2=-t_4=t$ 和其相反数上平均，得
$$
     B+(c+B^2-(A-C)^2)t^2+(Bc+e_{124}e_{234})t^4\ge0 .
$$
把末项系数放大为 $B(c+4AC)$。从全体实 $t$ 上非负可知 $c+4AC\ge0$，且
$$
      (A-C)^2-c-B^2\le2B\sqrt{c+4AC}.
$$
即 $A+C\le B+\sqrt{c+4AC}$。用 $A+C\ge B$ 得
$c\ge A^2+B^2+C^2-2(AB+AC+BC)$。最后在作多重仿射化以前，给四方向参数上的原式乘 $1+\epsilon\sum_i t_i$，此处 $t=0$ 对应原实点。这样每个二阶量增加 $\epsilon^2$，传极限即包括零系数。

## 只读第一轴的壳

以下使用[双面预测](projection.md#读数)的全部记号。在给定记录的律中写 $T_{pq}=\mathbb E[Z_pZ_q\mid\mathcal F]$，下标允许非负窗 $f$ 和单点。对 $j\in S$ 记 $q_j=1-a_j$，$U^j_p=\sum_{l\sim j}T_{pl}$。在 $v$、$a$ 的真实取值上有
$$
 \boxed{\begin{aligned}
       |A_j|&\le C U^j_f,\\
       |\partial_{v_i} A_j| &\le C\left[
         (T_{fi} U^j_f U^j_i)^{1/2}+ U^j_f U^j_i\right]
                              \quad(i\in L).
 \end{aligned}}                                                     \tag{2}
$$
特别是 $q_j$ 很小时，(2) 不含其倒数。

先以 $Z$ 作[实锥中的主轴](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。条件图可由原图在 $S$ 上放 $-n(X_j-x_j)^2$、在 $L$ 上放已读高斯信道的实线性和非正二次作用后令 $n\to\infty$ 得到，其中 $x_j$ 是已读值。对此固定图、固定实记录，带有限个复探针的积分归一后在紧集上收敛。每次 $X_p$ 插入可写成两个锥方向 $-\mathrm i Z_p\pm X_p$ 的差除以二。$Z_p$ 插入只用一个方向和一个复数因子。任意一对这些方向生成的二阶量至多为 $2T_{pr}$，因为 $Z$ 反号对称，锥比较给
$|\operatorname{Cov}(X_p,X_r\mid\mathcal F)|\le T_{pr}$。这说明 (1) 和三阶界都可按每条圈边取 $C\sqrt{T_{pr}}$。其它未读分量和 $Z$ 可互换。

还须用 $T_{pj}\le C q_j U^j_p$，其中 $p=f,i$，以及 $T_{jl}\le C q_j$ 对 $l\sim j$。给定除 $Z$ 符号外的坐标，余下是零场铁磁 Ising。对异点 $x,j$，符号二点至多为
$$
       \sum_{l\sim j}\beta |Z_j Z_l|\,
                             \langle\sigma_l\sigma_x\rangle .
$$
可按高温展开的第一条出边删去，再放开该边。乘 $|Z_jZ_x|$ 并平均即得此步，因 $Z_j^2\le q_j$。

在 $v$ 固定时，$a_j$ 只改变该处未读方向的半径。设 $P$ 投影到这 $N-1$ 根轴。则以 $\kappa$ 表示给定记录的联合累积量，
$$
   A_j=-\frac{\beta}{2q_j}\sum_{l\sim j}\sum_{W\perp X}
                              \kappa(X_f,W_j,W_l),\qquad
   \partial_{v_i} A_j=-\frac{\beta}{2q_j}\sum_{l\sim j}\sum_{W\perp X}
                              \kappa(X_f,X_i,W_j,W_l),
$$
其中 $W$ 遍历 $P$ 的正交坐标。第一式利用 $W$ 的反号对称，第二式由 $v_i$ 只耦合 $X_i$。三角和四圈界中每项在 $j$ 处都有两条边，正好抵消 $q_j$，余下按圈中是否有 $fi$ 这一边分别给 (2)。端面振幅等于一时按极限读。

## 振幅项的第二次旋转

对 $j\in S$、任一点 $l$，置
$$
          B_{jl}=\mathbb E[Z_f Z_j Y_j Y_l\mid\mathcal F].
$$
给定记录后仍有两个空轴，故
$$
        0\le B_{jl}\le T_{fj}T_{jl}.                              \tag{3}
$$
非负性由给定各绝对值后的两份独立零场铁磁符号律得到。为看上界，沿 $Z_j$ 加实场。此时 $T_{fl}$ 的未读 $Y$ 轴版本仍逐项支配 $Z_f,Z_l$ 的协方差，用 $Y$ 作实锥主轴即可。在零场取二阶导，按 $YZ$ 同时旋转将四枚 $Z$ 的矩拆成三种两两配色，恰得 $B_{jl}\le T_{fj}T_{jl}$。

在[振幅项](projection.md#读数)中固定 $j$，把 $Z_f Z_j Y_j A_j$ 在 $XY$ 平面内共同旋转，取 $Y'=X, X'=-Y$。噪声保持不动，故
$$
   \boxed{\begin{aligned}
     \mathcal R
       &=2\sum_{j\in S,\,i\in L}
             \mathbb E\!\left[
                \Big(t_i B_{ji}+\beta\sum_{l\in S:l\sim i}B_{jl}\Big)
                                              \partial_{v_i} A_j
                       \right]\\
       &\quad+4\sum_{j,l\in S}
               \mathbb E[B_{jl}X_l\,\partial_{a_l} A_j].
   \end{aligned}}                                                   \tag{4}
$$
有限图上二阶导数同样由壳内单点球面积分的偶性给出，固定 $R$ 传极限同[第一次旋转](projection.md#壳和体积极限)。与 (2) 合用时，第一行已有两端点间 $T_{jl}$ 的因子。第二行的混合振幅导数仍未得到所需的全壳上界。

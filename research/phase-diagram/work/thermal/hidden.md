# 斜轴外的整张记录与横向高斯场渐近独立

三维最近邻单位球面，固定有序点 $\beta$，$2\le N<\infty$。沿用[有序相联合极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)的 $m,A,\lambda$，原场 $H T$，$H=H_R\ge0$，$R^2 H_R\to b\in[0,\infty)$。零场选取沿 $T$ 的纯态。本文用 $s$ 表示角度的正弦。取
$$
        X=sT+cZ,\qquad Y=cT-sZ,\qquad c=\sqrt{1-s^2},
                        \qquad 0<s=s_R\le1 ,
$$
其中 $Z$ 是一根横轴。另取 $k-1$ 根横轴组成 $W$，其余横轴组成 $V$，$1\le k\le N-1$。称 $X,W$ 为隐藏分量，$\mathcal U=\sigma(Y_i,V_i:i\in\mathbb Z^3)$ 为可见记录。设 $\nu=\nu_H$，$M=M(H)$。本页为研究推导，待复核。

## 越过角度尺度

假设
$$
                         s\sqrt R\longrightarrow\infty .
$$
对任意固定的有限组实测试，允许光滑紧支或有界盒指标，取
$$
  \Psi_R(g)=R^{-5/2}\sum_i W_i\cdot g(i/R),\qquad
  D_R(f)=s R^{-2}\sum_i f(i/R)\big[X_i-\nu(X_i\mid\mathcal U)\big].
$$
则**给定整张可见记录后**，联合律依概率弱收敛到非随机的
$$
  \boxed{\qquad
  \left(\Phi_W(g),\quad
            -\frac1{2m}\sum_{j=1}^{k-1}:\!\Phi_{W,j}^2\!:(f)\right),
          \qquad}                                                     \tag{1}
$$
其中 $\Phi$ 为独立同分量高斯场，单分量协方差
$$
         C=A(-\Delta+\lambda b)^{-1},\qquad
       C(x,y)=\frac{A e^{-\sqrt{\lambda b}|x-y|}}{4\pi|x-y|}.
$$
所有固定阶条件矩在每个有限 $L^p$ 中收敛。特别地，同一取向下把隐藏维数从一增加到二，条件纵向涨落在这个尺度从零变为一个完整的 Wick 平方。对任意 $k$，
$$
 \boxed{\quad
   \frac{s^2}{R^4}\,\operatorname{Var}_\nu\left(
                \sum_i f(i/R)X_i\ \middle|\ \mathcal U\right)
      \longrightarrow
        \frac{k-1}{2m^2}\iint f(x)C(x,y)^2 f(y)\,dx\,dy .
       \quad}                                                        \tag{2}
$$
在 $k=1$ 时，[三阶预测](predict.md)给出了更小尺度的估计。

## 逐份条件配分的无零点

先取 $k\ge2$。固定一份 $g$，取光滑非负紧支 $f_0$，在 $g$ 的支撑邻域上为一。令
$$
       Z_R(f)=R^{-2}\sum_i f(i/R)(T_i-M),\qquad
        \epsilon_R\downarrow0,\quad \epsilon_R s\sqrt R\to\infty .
$$
暂在正场大周期盒，以 $\mu$ 表示概率、$M$ 取有限图均值，$\mathcal U$ 可见整个周期图。研究随机整函数
$$
        F_R(t)=\mu\big(e^{\epsilon_R Z_R(f_0)+t\Psi_R(g)}
                                                \mid\mathcal U\big).
$$
给定 $\mathcal U$，$T=sX+cY$，条件方向位于 $k$ 维球面，边权乘两端半径，场乘本点半径。隐藏的 $X$ 轴场为 $s(H+\epsilon_R R^{-2} f_0)$。因此对每一份环境，由[球面锥管 (1)](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，
$$
              F_R(t)\ne0\qquad
          (|\operatorname{Im}t|\,\|g\|_\infty<\epsilon_R s\sqrt R).
                                                                    \tag{3}
$$
零半径点可删去。函数在 $t$ 上为偶，因为同时反射所有 $W$ 是条件图的对称。

所用的大周期盒按以下次序选取。对每个 $R$ 先使有关的无条件局部读数逼近 $\nu_{H_R}$ 的相应读数。$H_R=0$ 时先以小正场近似该纯态，再选周期盒。所用读数包括上述 $Z_R,\Psi_R$ 的各固定阶矩及所需指数矩。对每个 $R$ 这都是有界连续的有限窗读数，故可按增长的有限表对角选取。同时允许任意指定的一组有限个连续局部读数依 $R$ 改变。下述推导在所有充分精细的这种选取下均成立。

由[纵向正指数矩 (1)](../../../ising-to-o-n/work/continuity/massless-square.md#结论)及[横向高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md)，对固定正整数 $l$，
$$
   \limsup_R \mathbb E\sup_{|t|\le l}|F_R(t)|
       \le\limsup_R\mu e^{\epsilon_R Z_R(f_0)+l|\Psi_R(g)|}
       \le C e^{C l^2}.
                                                                    \tag{4}
$$
这里及下文可用 [两阶共同旋转 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)保证纵向变量的全部固定阶矩有界。横向支配在正场可从[周期高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)先送体积无穷得到。故 Cauchy 足以给出 (4)，也有
$$
    \lim_R\mathbb E\sup_{|t|\le l}
       |F_R(t)-\mu(e^{t\Psi_R(g)}\mid\mathcal U)|=0 .
$$
确实 $e^{\epsilon_R Z_R(f_0)}\to1$ 于每个有限阶矩。

按局部一致拓扑，(4) 与正规族给出分布紧性。任一极限 $F$ 几乎处处有 $F(0)=1$。由 (3) 与 Hurwitz，$F$ 几乎处处没有零点。由 (4) 对正整数 $l$ 用 Markov 与 Borel–Cantelli，几乎处处 $\sup_{|t|\le l}\log|F(t)|\le C' l^2$ 对充分大 $l$ 成立。取 $\log F(0)=0$ 的整函数对数。用实部上界的圆盘系数估计后送半径无穷，三次及以上系数消失。由偶性，
$$
                         F(t)=\exp(Bt^2/2),
               \qquad B\ge0 .
$$
非负性由二阶导的极限给出。可是 $\mathbb E F(\mathrm i u)=\exp[-u^2(g,Cg)/2]$，因为未条件化的横向场已知趋高斯，条件特征函数有界。故 $B=(g,Cg)$ 几乎处处。于是条件特征函数在所有这些有限图列上都依概率趋于确定值。

## 全格的条件化

固定 $u$，写 $B_R=\exp(\mathrm i u\Psi_R(g))-\exp[-u^2(g,Cg)/2]$。若 $\|\nu(B_R\mid\mathcal U)\|_2$ 沿某列离零，可在每个 $R$ 选只读有限个 $Y,V$ 的连续复函数 $G_R$，$|G_R|\le1$，使 $|\nu(B_R G_R)|$ 离零。这里用条件均值相位的有限窗逼近及连续函数稠密性。将 $B_R G_R$ 加到前节的周期逼近表，便与有限图结果矛盾。故全格的条件特征函数也在 $L^2$ 中收敛。对有限组合用同一论证和联合紧性，即得 $\Phi_W$ 的条件律收敛。紧性可由无条件固定阶矩和条件 Markov 取得。更高阶矩给出任意固定多项式的条件期望在所有有限 $L^p$ 中收敛。给定 $\mathcal U$ 的任意子信息时，横向结论仍成立。

## 扣掉可见部分的平方

由 $sX=T-cY$，恰有
$$
                    D_R(f)=Z_R(f)-\nu(Z_R(f)\mid\mathcal U).
$$
[纵横联合极限 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)给出 $Z_R(f)$ 在极限中为各横向场 Wick 平方之和乘 $-1/(2m)$，并能用有限个横向测试的二次多项式作均方逼近。具体地，在连续极限中分别对每根横轴逼近该二阶高斯积分，固定多项式后用联合矩收敛传递误差，再提高精度。盒指标可从光滑测试逼近，所需面层误差只用[两阶共同旋转 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)。

若 $A$ 为厚度 $\eta R$、横截面不超过 $R^2$ 的面层，取 $q\asymp1/\eta$ 个沿该法向互不相交的平移。对同一误差表的各平移分别乘独立公平号，和表仍有界且支在边长 $O(R)$ 的盒内。由上述共同旋转估计，任意号的总和二阶范数平方至多 $C R^4$。平均公平号，平移不变性给单份至多 $C R^4/q$。有限个面层分割即得所需的误差趋零。高阶矩用统一更高阶的界插值即可。

$V$ 的测试原本可见，$Z$ 的每个光滑测试则可用
$$
     -\frac1{s R^{5/2}}\sum_i g(i/R)(Y_i-cM)
          =R^{-5/2}\sum_i g(i/R)Z_i-\frac c{s\sqrt R} Z_R(g)
$$
逼近，误差在各阶范数趋零。因此前述二次多项式中除 $W$ 项外的部分均可由记录重建。$W$ 的部分按上节条件矩收敛，扣条件均值只扣去其非随机极限均值。用条件 Jensen 传递均方逼近，便得 (1) 与 (2)。全段论证也适用于先前的有限图列，对 $k=1$ 直接略去 $W$ 项。

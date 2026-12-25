# 固定一个中间点时的两条传递估计

**研究推导，待复核。** 有限单位球面图，强平面为 $X,W$，其场沿 $X$，$h_i\ge0$。作用写成
$$
 \sum_{i<j}\big[J_{ij}(X_iX_j+W_iW_j)+u_i^{\mathsf T}L_{ij}u_j\big]
    +\sum_i(h_i X_i+a_i\cdot u_i-u_i^{\mathsf T}A_i u_i),
 \qquad u_i\in\mathbb R^{N-2}.
$$
$J_{ij}\ge\|L_{ij}\|_{\mathrm{op}}$，$a_i$ 任意实列，$A_i\succeq0$。$N\ge2$。记 $m_i=\langle X_i\rangle$，$K_{ij}=\langle W_iW_j\rangle$。下文 $c$ 可读中间点 $i$ 的度数及 $h_i+\sum_j J_{ij}$ 的上界，不读任何位置包括 $i$ 处的 $a,A$。有
$$
 \boxed{\qquad
                  m_j\ge c\,m_i\,\frac{K_{ij}}{K_{ii}} .
       \qquad}                                                        \tag{1}
$$
若除 $W$ 外另有同强的空轴 $Z$，还可不要求其余场同向，即把 $W,Z$ 用为无场强平面、其余分量按 $u$ 的条件处理。此时
$$
 \boxed{\qquad
                     K_{jk}\ge c\,\frac{K_{ji}K_{ik}}{K_{ii}} .
       \qquad}                                                        \tag{2}
$$
两式适用于[稀疏高斯记录](oblique.md)的后验，包括记录值很大时。若 $K_{ii}=0$ 则商约定为零。下面对固定中间点的平面外坐标给出无常数损失的版本。

## 固定强平面外的中间点坐标

只固定 $u_i$，令 $r=(1-|u_i|^2)^{1/2}>0$。本节尖括号均在这份条件律下计算。令
$$
                      D_{ij}=\langle X_i X_j+W_i W_j\rangle .
$$
则
$$
 \boxed{\qquad
          r^2 m_j\ge m_i D_{ij}\ge 2 m_i K_{ij}.
        \qquad}                                                       \tag{3}
$$
第二个比较来自给定全部平面外坐标后，角模型中和角余弦的非负性。$i=j$ 时第一式取等。对 $i\ne j$，写 $X_i+\mathrm i W_i=r z$，$z=e^{\mathrm i\theta}$，$x=\cos\theta$，暂去掉 $h_i X_i$。按[正极点分解](../inequality/ratio.md#条件均值的正极点分解)，固定 $z$ 后其余图的配分和 $X_j+\mathrm i W_j$ 的条件均值可由以下形式一起逼近。配分是正常数乘若干 $1+b^2+2bx$ 的积，$b>0$。条件均值是
$$
              1,\qquad z,\qquad\frac{z+b}{1+b^2+2bx}
$$
的非负组合，每个用到的 $b$ 在配分里有对应因子。确实给定 $u_i$ 将各邻点的 $a$ 改成另一个实表，再给定 $z$ 时，在其余图的正负荷源中加上 $J_{i\ell}r z^{-1}/2,J_{i\ell}r z/2$。故[两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)正可用于所引分解，实对称的平面作用保留 $z\leftrightarrow z^{-1}$。沿单位圆真配分严格正，因此可取处处分母为正的近似并统一取极限。

在所有近似中恢复 $e^{h_i r x}$，用圆周 Haar 先验作最后积分。常数项和 $z$ 项直接给 (3) 第一式。对第三项，在总权中删去对应一枚因子后归一化，记该角律下 $x$ 的均值与方差为 $d,v$。则
$$
                        0\le d\le1,\qquad 2v\le1-d^2 .
$$
第一项由权递增。第二项是 $\operatorname{Var}(\cos\theta)\le\mathbb E\sin^2\theta$，由[角边缘估计 (3)](../inequality/ratio.md#单球面)及 $u'(t)\le u(t)/t$ 得，此处末次积分维数为二。写 $B=1+b^2+2bd$，则全部角权恢复后
$$
      \frac{m_i}{r}=d+\frac{2b v}B,\qquad
         m_j=\frac{d+b}B,\qquad
      \frac{D_{ij}}r=\frac{1+bd}B ,
$$
后两式只计这一份有理函数对应的线性贡献。于是
$$
     m_j-\frac{m_i D_{ij}}{r^2}
         =\frac bB\left(1-d^2-\frac{2v(1+bd)}B\right)\ge0.
$$
相加取极限即得 (3)。

若 $W,Z$ 是无场强平面，固定它在点 $i$ 的外部坐标后，直接有
$$
                       K_{jk}\ge\frac{K_{ji}K_{ik}}{K_{ii}}.          \tag{4}
$$
固定点的平面角，由旋转可选 $W_i=r,Z_i=0$，记其余点沿 $W$ 的均值为 $n_j$。则 $K_{ij}=r n_j/2$，$K_{ii}=r^2/2$。由[实场空轴](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，在这张图上 $\operatorname{Cov}(W_j,W_k)\ge-\langle Z_jZ_k\rangle$。因此原来的 $2K_{jk}$ 是这张图上 $W_j W_k+Z_j Z_k$ 的均值，至少为 $n_j n_k$，即 (4)。有点与 $i$ 重合时等式或同一证明仍适用。

## 取回中间点外部

给定 $u_i$ 后的 $m_i,K_{ij}$ 分别记作 $m_i(u_i),K_{ij}(u_i)$。存在不读这份 $u_i$ 的非负数 $a,b_j$ 使
$$
               m_i(u_i)\asymp a r^2,\qquad
               K_{ij}(u_i)\asymp b_j r^2,\qquad
               K_{ii}(u_i)\asymp r^2 .                              \tag{5}
$$
零值按双边界理解。第一式只在有纵场的模型中需要。对两种模型的第二式，$W$ 始终无场。先删去点 $i$，在余图上令
$$
               H=\sum_l J_{il} W_l,\qquad b_j=\langle W_j H\rangle_{-i}
                                           \quad(j\ne i).
$$
在删点图给定全部 $W$ 符号以外资料，符号是零场铁磁 Ising。恢复点 $i$ 及其角度时，除 $W_i H$ 外的相接边和该点纵场只乘一致有界正因子，该因子不读 $W$ 的符号。先对 $i$ 的 $W$ 符号求和，未归一二点读数需平均
$$
                 W_j |W_i|\sinh(|W_i| H).
$$
在所给的符号图上，每个奇次项对 $W_j$ 的交矩非负。在 $|W_i|\le1$ 时其条件平均在 $W_i^2\langle W_j H\rangle$ 的一与固定常数倍之间。具体地对 $H^q$，$q$ 为正奇数，将 $j$ 连到每个标签的可能性取并，得到
$$
   0\le\langle W_j H^q\rangle
          \le q\Big(\sum_l J_{il}\Big)^{q-1}\langle W_j H\rangle .
$$
这是[加一点的符号比较](../center/triangular.md#单点加权不等式)所用的随机簇着色，标签可重合。故其余有界因子可在这步提出。再对 $i$ 的均匀角积分，$W_i^2$ 给 $r^2/2$。归一分母与删点配分之比在一致正常数之间，得第二式。第三式直接用单点条件密度比。纵向均值也可在同一 $W$ 空轴下用 $m_i(u_i)=\sum_j h_j K_{ij}(u_i)$，因为固定的信息不破坏 $X,W$ 的共同转动，故得到第一式。

把 (5) 放入 (3) 或 (4)，再按 $u_i$ 真实边缘平均。右端相关各读数带的 $r^2$ 正好只剩一份，故可取回分母 $K_{ii}\asymp\mathbb E r^2$，得 (1)、(2)。这里不需要对 $u_i$ 的条件律作格条件假设。若精确固定额外坐标，可先对相应位置使用负平方惩罚，或者在条件图上直接使用缩短半径的圆周。对于有限度的应用，上述常数不随精确记录趋近单点支撑边界而发散。

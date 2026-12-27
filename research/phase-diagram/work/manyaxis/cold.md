# 全图有效电阻小的极限中任意有号矩阵的最佳比值

**研究推导，待复核。** 接[单列判据](column.md)、[树上锐常数](twig.md#尖锐性)。与[长圈的首阶校正](bend.md)分开，本页只取主项，但允许图、耦合与测试矩阵一起改变。令 $G$ 为有限连通铁磁图，顶点数 $n\ge2$，$d\ge2$ 固定，边强就是电导。记
$$
    \rho=\max_{i,j} R_{\rm eff}(i,j),\qquad
    r(G)=\sup_{A=A^{\mathsf T},\,W>0}
               \frac{\operatorname{Var} C}{d(d+2)W}.
$$
仍记 $S=U^{\mathsf T} A U$，$C=\operatorname{tr} S$，$W=E S_{12}^2$，单位自旋。

## 结论

在任一列满足 $\rho(n\log(en))^3\to0$ 的图上，
$$
              \boxed{\qquad r(G)\longrightarrow
                                \frac{2(d-1)}{d^2-2} .\qquad}        \tag{1}
$$
固定图大小时只要求任意两点间的有效电阻都趋零，不要求各个耦合可比，允许部分边保持弱或消失。$d\ge3$ 时这给一侧严格余量。[长圈校正](bend.md)表明 (1) 的极限不能直接当成每张图的上界。

## 能量的粗控制

取一点 $o$ 作根，按共同旋转固定 $s_o=e_1$，记
$$
                  \mathscr H=\tfrac12\sum_{ij\in E}
                                      J_{ij}|s_i-s_j|^2 .
$$
每条边只计一次，平行边先合并。取一棵边权乘积最大的生成树 $\mathcal T$，只取正边。对每条弦，其权不大于对应树路上的每条边，由换边即可。因此
$$
            \mathscr H_{\mathcal T}\le\mathscr H
                                    \le n^3\mathscr H_{\mathcal T}.
$$
树上以 $e^{-t\mathscr H_{\mathcal T}}$ 积分，逐叶消去得到各边单步积分之积，每个因子与 $(1+tJ_e)^{-(d-1)/2}$ 一致可比，直接取两单位向量夹角积分即可。故原图上归一化后的
$$
                    E e^{\mathscr H/2}\le
                                  \exp(C_d n\log(en)).
                                                                    \tag{2}
$$
直接用半强度树给分子上界，$n^3$ 倍强度树给分母下界。又由有效电阻定义，逐分量求和，
$$
                  \max_i|s_i-e_1|^2\le 2\rho\,\mathscr H .
                                                                    \tag{3}
$$

## 同时归一化所有矩阵

令 $L$ 为删根后的正定 Laplace 阵，$p=d-1$。对 $A$ 作如下可逆参数化，
$$
 \begin{aligned}
      a&=\mathbf1^{\mathsf T} A\mathbf1,\qquad
      v=L^{-1/2}(A\mathbf1)_{\ne o},\\
      B&=L^{-1/2} A_{\ne o,\ne o} L^{-1/2}.
 \end{aligned}
$$
任给三者可先恢复非根子阵、再恢复与根相连的项和根的对角。写 $D$ 为非根点的行向量 $s_i-e_1$ 所成的阵，$Z=L^{1/2}D$，于是
$$
 S=a e_1e_1^{\mathsf T}+ e_1 v^{\mathsf T} Z+
                  Z^{\mathsf T}v e_1^{\mathsf T}+Z^{\mathsf T} B Z,
                \qquad \|Z\|_{\rm HS}^2=2\mathscr H .
$$
齐次性允许取
$$
             (a-\operatorname{tr} B)^2+|v|^2+\|B\|_{\rm HS}^2=1 . \tag{4}
$$
要比较的是 $S-\operatorname{tr}(B)I_d$ 的迹方差及无迹平方，原 $C$ 与 $W$ 的比值不受此平移影响。

在全体自旋满足 (3) 的右侧小于 $1/4$ 时，令 $Y$ 为 $D$ 的后 $p$ 列，$F=L^{1/2}Y$。这时首列的点值是 $\sqrt{1-|Y_i|^2}-1$。对相邻点作差，再按能量求和，得到
$$
             |Z_{\cdot1}|
                  \le C\,\max_i |Y_i|\,\|F\|_{\rm HS}
                  \le C\sqrt{\rho}\,\|F\|_{\rm HS}^2 .
$$
将 $Z$ 首列替换成零，记所得矩阵
$$
             S_*=\begin{pmatrix}a&v^{\mathsf T} F\\
                                  F^{\mathsf T}v&F^{\mathsf T} B F
                  \end{pmatrix}.
$$
在该区域上，$\|S-S_*\|_{\rm HS}\le C\sqrt{\rho}(1+\mathscr H)^{3/2}$。这一估计不需要 $\|A\|$ 有界，也不需要 $L$ 的最大特征值与最小特征值可比。

## Gaussian 主项的一致性

记 $N_*=n\log(en)$，选 $K$ 满足 $K/N_*\to\infty$ 且 $\rho K^3\to0$。由 (2)，$\mathscr H>K$ 上对任意固定阶能量多项式的积分趋零，对 (4) 下检验的中心化矩阵平方亦然，因为 $|a|\le1+\sqrt n$。在 $\mathscr H\le K$ 上可用上述坐标。相对于 $F$ 各元独立标准高斯的密度，除去常数，实际的密度比为
$$
                   \exp(-|Z_{\cdot1}|^2/2)
                      \prod_{i\ne o}(1-|Y_i|^2)^{-1/2}
                            =1+o(1)
$$
一致成立，因其对数绝对值至多 $C(\rho K^2+n\rho K)$。反过来，高斯坐标下 $\|F\|_{\rm HS}^2\le K$ 时，用 $Y=L^{-1/2}F$ 恢复自旋，(3) 用于 $Y$ 就给 $\max_i|Y_i|^2\le\rho K$。于是恢复后的 $\mathscr H\le K$。高斯这部分的概率也趋于一。

在高斯律下，$S_*-\operatorname{tr}(B)I$ 各项的二阶矩一致有界，四阶矩也一致有界，由高斯一次式和中心化二次式的矩公式及 (4) 可知。故可用上述密度比及 $S-S_*=o(1)$ 将所需两个二阶量都换到高斯律，误差相对 (4) 一致为 $o(1)$。固定 $n$ 时 $K$ 同样可趋于无穷。写 $S_*^0$ 为无迹部分，直接配对有
$$
 \begin{aligned}
     \operatorname{Var}_0\operatorname{tr} S_*&=2p\|B\|_{\rm HS}^2,\\
     E_0\|S_*^0\|_{\rm HS}^2
       &=\frac pd\left[(a-\operatorname{tr} B)^2
             +2d|v|^2+(d^2-2)\|B\|_{\rm HS}^2\right].
 \end{aligned}
$$
第二行在 (4) 下有一致正下界。由 $d(d+2)W=d E\|S^0\|^2/p$，上确界在主项中可取 $a=\operatorname{tr} B,\ v=0$ 达到，得 (1)。

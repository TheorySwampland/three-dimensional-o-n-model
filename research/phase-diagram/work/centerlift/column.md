# 加一列之前与之后的端点预测

**研究推导，待复核。** 用[一列的转角](../disorder/plucker.md)的复高斯矩阵。多取一个可以读矩阵的实测试，把加列以后同一边两个预测的差保留下来。先对新列积分，角流均值恰为加列以前的预测差乘两点迹的积。两种预测差之差给一个确切的余项。普通自由盒有固定中心异常时，要么余项有幂次放大，要么可把实际角响应限制在两点归一化矩阵几乎同为一个秩一投影的边上。

## 有限图上的点表

先取有限四分量图，普通键强 $J_{ij}\ge0$，同向场 $h_i>0$ 在 $T$ 轴，$Y$ 为空轴，$K_{ij}=\mu(Y_iY_j)$。用[行表和投影](../disorder/plucker.md#行表和投影)的概率、列阵 $X$ 与
$$
    G=(X^*X)^{-1},\qquad P=I-XGX^*=UU^*,\qquad
    M_i=U^*E_i U,\qquad N_i=M_i/h_i,\quad l_i=\operatorname{tr}N_i .
$$
$E_i$ 是 $i$ 点的行投影，$U$ 的列是剩余空间的标准正交基，$\sum_i M_i=I$。取确定实表 $0\le f\le1$，写
$$
      D_f=\sum_i f_i E_i,\quad F=U^*D_f U,\quad
      p_i=\operatorname{tr}(N_i F)/l_i,\quad
      d_{ij}=1-\frac{\operatorname{tr}(N_iN_j)}{l_i l_j}.
$$
分母为零时 $p_i$ 或 $d_{ij}$ 取零。$p_i,d_{ij}\in[0,1]$。用该页的两荷生成式 (2) 微分，
$$
 \begin{aligned}
       \mathbb E l_i&=\tfrac12\mu T_i,\qquad
       \mathbb E\operatorname{tr}(N_iN_j)=K_{ij}/2,\\
       \mathbb E(l_i l_j)&=\tfrac14\mu(T_iT_j+Y_iY_j),\qquad
       \mathbb E(l_i l_j d_{ij})=\tfrac14\mu(T_iT_j-Y_iY_j).
 \end{aligned}                                                       \tag{1}
$$
特别是 $l_i$ 加权的 $p_i$ 均值为 $[K(hf)]_i/[Kh]_i$。记
$$
      q=\mathbb E\operatorname{tr}(U^* D_{f^2}U-F^2)
            =\tfrac14\sum_{i,j}h_i h_j K_{ij}(f_i-f_j)^2 .
$$
它是所引页 $Q(\nabla f)$ 的一半。

## 任意实测试的等式

给每条普通边选一个方向 $e=ij$，$\Delta_e f=f_i-f_j$。在矩阵律的一份样本上，要临时再添一根独立的该边列 $x$，两端的复高斯元模方均值各为 $1/h_i,1/h_j$。临时高斯均值写作 $\mathbb E_x$。令
$$
   u=U^*E_i x,\quad v=U^*E_j x,\quad w=u+v,\quad
   \mathcal J_e=\Re\left[\|w\|^2 u^* F w-u^*w\,w^*F w\right].
$$
加列以前 $u,v$ 是独立圆对称复高斯，协方差为 $N_i,N_j$。取任何有界可测实测试 $g_i$，允许依赖整份样本，只要求不依赖同边各列的编号与 $U$ 的基选择。$g_i'$ 表示添这根列后的读数。在 $w=0$ 时任取有界值，此时 $\mathcal J_e=0$。若只读矩阵 $N_k,F$，则添列后把它们都压至 $w^\perp$ 即可。下式逐边只用一根新列，
$$
  \boxed{\quad
    \mathbb E\sum_i h_i l_i(f_i-p_i)g_i
      =2\sum_e J_e\,\mathbb E\mathbb E_x[\mathcal J_e\Delta_e g'],
       \qquad
       \mathbb E_x\mathcal J_e=l_i l_j\Delta_e p .
     \quad}                                                         \tag{2}
$$

事实上，加列前后使用同一种样本律时，先在一般满列秩样本上有
$$
   \sum_i h_i l_i (f_i-p_i) g_i
            =\operatorname{tr}(P D_f(I-P)D_g P).
$$
将 $I-P=X G X^*$ 代入，取实部。若第 $a$ 列为 $x_a$，位于边 $ij$，则 $P D_g x_a=(g_i-g_j)P E_i x_a$。故每列给
$$
       \Delta_e g\,\Re[(E_i x_a)^* P D_f XG e_a].
$$
现在删去所选列，把其它列读成原样本。在这个原样本上重新添入 $x$，上式中的 $XG e_a$ 是 $U w/\|w\|^2$，其中 $U$ 属于添列以前；上式的 $P$ 是 $U(I-ww^*/\|w\|^2)U^*$。新列使行列式平方乘 $\|w\|^4$，选列消去重数阶乘并使剩余维数少一，给 $2J_e$ 的倍率。这样正好得到 (2) 首式。可先在固定重数上操作，右侧绝对收敛由 $|\mathcal J_e|\le 2\|u\|\|w\|^3$ 及 (1) 的对角二次矩保证。秩未增加时行列式权为零，上式分母也已消去。

再用复高斯二次矩，记 $A=N_i,\ B=N_j$，
$$
 \begin{aligned}
   \mathbb E_x[\|w\|^2 u^*F w]
      &=\operatorname{tr}(A+B)\operatorname{tr}(A F)
                                  +\operatorname{tr}(F(A+B)A),\\
   \mathbb E_x[u^*w\,w^*F w]
      &=\operatorname{tr}A\operatorname{tr}((A+B)F)
                                  +\operatorname{tr}(F A(A+B)).
 \end{aligned}
$$
两行最后一项实部相同，得 (2) 末式。

## 两个读数

确定表 $g=f$ 给出
$$
      \boxed{\qquad q=2\sum_e J_e\,\mathbb E[l_i l_j\Delta_e p\Delta_e f].\qquad} \tag{3}
$$
再取 $g=p$，记
$$
   R=\sum_e J_e\mathbb E[l_i l_j(\Delta_e p)^2],\qquad
   H=\sum_e J_e\mathbb E\mathbb E_x[
                   \mathcal J_e\,\Delta_e(p-p')].
$$
则
$$
 \boxed{\quad
    0\le 2(R-H)=\mathbb E\left[\operatorname{tr}F^2
                       -\sum_i h_i l_i p_i^2\right]\le q .
       \quad}                                                       \tag{4}
$$
负号一项至多为第一项，因 $(\operatorname{tr}N_i F)^2\le l_i\operatorname{tr}(N_i F^2)$，再用 $\sum_i h_i N_i=I$。上界是由于它同 $q$ 的差恰为 $\mathbb E\sum_i h_i l_i(f_i-p_i)^2$。这里 $R,H$ 用全图的边，$f$ 可以只在一小带中变化。

例如 $N_i,N_j$ 都非零秩一、像不同，则几乎必然 $p_i'=p_j'$。确实 $w$ 在两条直线张成的平面内有非退化协方差，压掉 $w$ 后两矩阵都在同一条直线上非零。此时在这一条边这一个旧样本上，$H$ 与 $R$ 的贡献完全相同。故 (4) 中的 $H$ 不能径直去掉。

## 三维自由柱

设 $N\ge5,\ m_*(\beta)=0$，用[真实半径的低角谱](../oneaxis/angular.md#场和半径)的共同轴 $T$ 柱。原场是 $w+L+R_{\rm 端}$，原端面相距 $n$，双端场不负。给定含 $T,Y$ 的四维块以外的坐标，让这里的 $h_i,J_{ij}$ 都取实际条件值，即原场乘四维半径、原键强乘两端半径。先在每个条件图取矩阵，再按真实外坐标平均，仍记作 $\mathbb E$，$q,R,H$ 也包含这个平均。$f$ 左端一右端零，单步差至多 $C/n$，只在中间三分之一内有变化。由 (1) 至 (4) 及角速度的能量上界，若普通自由盒有固定中心的轴向异常，则在所选子列
$$
     c n/\log(2n)\le q\le C n,\qquad
     \sum_e J_e^{\phantom1} l_i l_j d_{ij}(\Delta_e f)^2
                     \ \text{的期望}\ \le C_\rho n^{1-\rho}
                   \qquad (0<\rho<124/321).                          \tag{5}
$$
这里下界只留两组端配对。后一式对每张条件图先用 (1)，键强已经乘回半径，故恰由原图中的 $\beta\mu(T_iT_j-Y_iY_j)$ 付费。该量是边上 $T$ 色开路所用副本数均值，按[实际开迹根数](exit.md#过内带的根)在中带求和即得。以下把随机的 $J_e$ 写在期望内。

由 (3)、(5) 与 Cauchy，
$$
    \boxed{\qquad
      \mathbb E\sum_{e:\Delta_e f\ne0} J_e l_i l_j
                    \frac{(\Delta_e p)^2}{d_{ij}}
               \ \ge\ c_\rho\frac{n^{1+\rho}}{\log^2(2n)} .
                 \qquad}                                            \tag{6}
$$
$d_{ij}=0$ 的项置零。在两迹非零时，归一化的半正定矩阵迹为一，若乘积迹为一，则它们都为同一秩一投影，此时 $\Delta_e p=0$。而且 (6) 左边只用预测均值，不需要[加列方向的完整方差](../disorder/plucker.md#列的对偶方向)。事实上在 $F$ 特征基中分别抽取 $N_i/l_i,N_j/l_j$ 对角元给出的概率，两概率的平方根内积平方至少为 $\operatorname{tr}(N_i N_j)/(l_i l_j)$，由正定矩阵元的几何均值上界即得。因此全变差平方至多为 $d_{ij}$，而 $0\le F\le I$ 给 $(\Delta_e p)^2\le d_{ij}$。

固定 $\alpha,\delta>0,\ \alpha+\delta<124/321$。每个所选柱尺寸上，若 $H<n^{1+\delta}$，则 (4) 给 $R\le C n^{1+\delta}$。此时 (3) 中 $d_{ij}\ge n^{-\alpha}$ 的部分，用 (5) 及任意 $\alpha+\delta<\rho<124/321$，绝对值至多为
$$
           C_\rho\left(n^{1-\rho+\alpha}R\right)^{1/2}=o(q).
$$
因而可只在 $0<d_{ij}<n^{-\alpha}$ 的边上保留 (3) 的主项及 (6) 的下界。这样的两矩阵除以迹后，各自与同一秩一投影的 Hilbert–Schmidt 距离为 $O(n^{-\alpha/2})$。确实第一份的最大特征值至少为 $1-d_{ij}$，第二份在它相应的单位特征向量上至少取值 $1-2d_{ij}$。

这给出一个逐尺寸的选择。若消不去 $H\ge n^{1+\delta}$ 的情况，预测在加一列前后的变化本身就要付出比 $q$ 更高的幂；否则角响应可以只从上述近乎一维的边上读取。尚缺这两种情形的排除。

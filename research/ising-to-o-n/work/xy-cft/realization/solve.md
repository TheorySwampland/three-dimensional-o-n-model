# 由微观输入调节整段线性方程

**研究推导，待复核。** 用[偶或奇的两套式 (1)](right.md#两套线性式)。为避免下标混淆，以下用 $A_j$ 表该套已归一的层间线性算子，$Q_j,S_j$ 为该套坐标和代表，$R_j$ 为右逆。以 $J_*$ 表[起始输入](input.md#真实观测)在原点的导数。$Q_0(0)J_*=1$，故可取 $J=J_*(Q_0(t)J_*)^{-1}$，$Q_0(t)J=1$，$J-J_*=O(|t|)$。所有域上的范数均按[有非单胞费用的选择](step.md#零点导数)。$\sigma>0$ 如 (1)，固定 $\lambda$ 充分大。

## 结论

对任意给定 $a_{-1}$ 及 $a_j$（$0\le j<m$），以下有线性选择的解
$$
 \begin{aligned}
       V_0&=J b+a_{-1},\\
       V_{j+1}&=A_j V_j+a_j,\qquad
                                     Q_m V_m=0,\\
       Q_j V_j&\in\operatorname{im} R_j\qquad (0\le j<m).
 \end{aligned}                                                       \tag{1}
$$
并有
$$
     \boxed{\quad
      |b|+\sup_{0\le j\le m}\lambda^{\sigma j}\|V_j\|
       \le C\left(\|a_{-1}\|+
                     \sup_{0\le j<m}\lambda^{\sigma(j+1)}\|a_j\|\right).
          \quad}                                                    \tag{2}
$$
$C$ 与 $m$ 无关，算子全纯依赖 $t$，保持实形式。这里 $|b|$ 用最细胞的上确界。允许 $a_{-1}$ 和各 $a_j$ 读整层，未作空间局部性要求。

## 同时向两个方向消元

写 $q_j=Q_j V_j$，$E_j=V_j-S_j q_j$。设 $B_j=A_j S_j R_j$，有 $Q_{j+1}B_j=1$。则可用
$$
 \begin{aligned}
       q_m &=0,\\
       q_j &= R_j\big(q_{j+1}
                              -Q_{j+1}(A_j E_j+a_j)\big),\\
       E_{j+1}&=(B_j-S_{j+1})q_{j+1}
                           +(1-B_j Q_{j+1})(A_j E_j+a_j),\\
       b&=q_0-Q_0 a_{-1},\\
       E_0&=(J-S_0)q_0+(1-JQ_0)a_{-1}.
 \end{aligned}                                                       \tag{3}
$$
右侧给出的新 $E_j$ 总在 $\ker Q_j$，联立正是 (1)。$B_j$ 有共同上盖是[分摊回子胞](right.md#在同一父胞的位置变化)的关键作用。若先用 $A_j$ 的粗算子上盖再代 $R_j$，这里将损失三次幂。

对 $q,E$ 分别用 (2) 的层权，取 $a$ 不变的差。同步用旧值计算右端。于是
$$
 \begin{aligned}
       \|\Delta q_{\rm 新}\|
           &\le C(\lambda^{-\sigma}\|\Delta q\|
                                  +\lambda^{-3\sigma}\|\Delta E\|),\\
       \|\Delta E_{\rm 新}\|
           &\le C(\|\Delta q\|+\lambda^{-2\sigma}\|\Delta E\|).
 \end{aligned}
$$
$C$ 与 $\lambda$ 无关。先选固定大 $M$，再选 $\lambda$，在 $M\|\Delta q\|+\|\Delta E\|$ 上严格收缩。非齐次项上盖由 (2) 右端直接给出，得一致解和估计。即使各层投影的核随参数变化，各轮也可从零起算，所有迭代算式都在原空间内全纯，且有共同几何尾。因此无需另选各核的全纯基。

若 (1) 的右端多出一组依赖 $(b,V)$ 的项，在 (2) 的权中有足够小的 Lipschitz 常数，可把整组代回同一解算子。共同小球的解仍由收缩得到，常数与层数无关。这一用法同时允许最细层的线性输入从 $J$ 改为 $J_*$。

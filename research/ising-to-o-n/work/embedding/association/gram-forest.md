# 森林上的矩阵表示与联合对数凹

设[抽出额外方向的多项式](gram-path.md#普通路和无向匹配)为 $\Phi(v,q)$。如果由 $C_{ij}>0,\ i\ne j$ 定义的普通边图是森林，则 $\Phi$ 在 $q>|v|^2$ 上联合对数凹。这里允许任意多个点、各处任意复场以及全部复对称匹配权 $|Q_{ij}|\le C_{ij}$，各端点权 $c_i$ 只要求非负。

由[自适应实现](gram-path.md#自适应实现)即可推出相同边图上的完全正协方差有限多项式的结论。这里的边图取协方差本身的非对角正元。若先作克隆，取克隆后的图。

## 树距离上的向量

只需证明一个连通分量，先把 $c_i$ 归一为一，还可假设每条普通边都有 $|Q_{ij}|>0$。零值都将在最后取极限。置 $z_i=a_i+v$，$\eta=q-|v|^2$。给每条树边赋实数
$$
            \rho_{ij}=C_{ij}/|Q_{ij}|\ge1 .
$$
在 $\mathbb R\oplus\mathbb R^m$ 中使用实对称型
$$
              [r,t]=r_0 t_0-r_{\rm sp}\cdot t_{\rm sp}.
$$
其中 $m$ 取树的边数，$r_{\rm sp}$ 表示后 $m$ 个坐标。可以取向量 $r_i$ 满足 $[r_i,r_i]=1,\ (r_i)_0>0$，且
$$
                [r_i,r_j]=\prod_{ab\in[i,j]_{\rm tree}}\rho_{ab}.       \tag{1}
$$
事实上任选根，根取 $(1,0)$。由父点 $i$ 到子点 $j$ 时取
$r_j=\rho_{ij}r_i+\sqrt{\rho_{ij}^2-1}\,(0,e_{ij})$，
其中 $e_{ij}$ 是该边独用的规范基向量。递归就得 (1)。

## 树上递推

对根在 $i$ 的后代子树取多项式 $\Phi_i$，置
$$
 R_i=\frac{\Phi_i}{\prod_{j\text{ 为 }i\text{ 的子点}}\Phi_j},
 \qquad
 U_i=\frac{\partial_{\bar z_i}\Phi_i}{\Phi_i},\qquad
 V_i=\frac1{\Phi_i}\sum_{\gamma:i\to a}
                        C_\gamma\,\Phi_{i\setminus V(\gamma)}.
$$
$\partial_{\bar z_i}$ 暂把各点的 $z,\bar z$ 作为独立变量，保持 $\eta$ 固定。末式的路留在该子树，终点 $a$ 任意，允许单点路，删点后的多项式按所有剩余分量相乘。由于 $\eta>0$，全用指定单点路的项为正，故所有分母都严格正。

以下 $j,k$ 遍历 $i$ 的子点。写
$$
              Z_i=z_i+\sum_j Q_{ij}\bar U_j,\qquad
              B_i=1+\sum_j C_{ij} V_j .
$$
直接分类给出
$$
 \begin{aligned}
     R_i U_i &= Z_i,\qquad R_i V_i=B_i,\\
     R_i&=|Z_i|^2-\sum_j |Q_{ij}|^2 |U_j|^2+\sum_j |Q_{ij}|^2/R_j\\
        &\quad+\eta\left(1+2\sum_j C_{ij}V_j
                             +\sum_{j\ne k} C_{ij}C_{ik}V_jV_k\right).
 \end{aligned}                                                         \tag{2}
$$
第一式中，在共轭匹配中对 $\bar z_i$ 求导迫使 $i$ 为未匹配单点。另一份匹配在该处取单点或向子点连一条边，恰得 $Z_i$。第二式只需按从 $i$ 出发的路的第一步分解。最后两行中，若 $i$ 不在指定路上，先把两份匹配的选择相乘，给 $|Z_i|^2$。若两份匹配都选同一个子点 $j$，就要从 $j$ 的整棵子树删去 $j$，故将对应的 $|U_j|^2$ 换成 $1/R_j$。若 $i$ 在指定路上，则该路可能为单点、向一支延伸或连接两支，计两种方向得到最后一行。

定义后代向量和
$$
                        t_i=r_i+\sum_j |Q_{ij}|\,t_j/R_j .
$$
则
$$
              [r_i,t_i]=B_i,\qquad R_i=|Z_i|^2+\eta[t_i,t_i].          \tag{3}
$$
从叶点向根证明。由 (1)，$[r_i,t_j]=\rho_{ij}[r_j,t_j]$。不同子点的后代之间也有
$$
         [t_j,t_k]=\rho_{ij}\rho_{ik}[r_j,t_j][r_k,t_k].
$$
因为沿它们的唯一路经过 $i$，路径的各段因子可以分别提出。用归纳和 (2) 第一行即得 $[r_i,t_i]=B_i$。展开 $[t_i,t_i]$，除去各子点自身的平方项，所得恰是 (2) 的 $\eta$ 后面的括号。其余各项由归纳给
$$
     \eta |Q_{ij}|^2 [t_j,t_j]/R_j^2
                =|Q_{ij}|^2\big(1/R_j-|U_j|^2\big).
$$
合起来即为 (3)。

## Clifford 矩阵

取 $d\times d$ 实对称矩阵 $\Gamma_\ell$，$1\le\ell\le m$，满足
$\Gamma_\ell\Gamma_r+\Gamma_r\Gamma_\ell=2\delta_{\ell r} I_d$。例如 $d=2^m$，取
$$
   \Gamma_\ell =
       \begin{pmatrix}1&0\\0&-1\end{pmatrix}^{\!\otimes(\ell-1)}
       \otimes\begin{pmatrix}0&1\\1&0\end{pmatrix}
       \otimes I_2^{\otimes(m-\ell)} .
$$
写
$$
           W_\pm(t)=t_0 I_d\pm\sum_\ell t_\ell\Gamma_\ell .
$$
两者乘积为 $[t,t]I_d$。若 $t_0>|t_{\rm sp}|$，二者正定，因为后面求和项的平方为 $|t_{\rm sp}|^2 I_d$。每个 $r_i$ 和 $t_i$ 都满足这个条件，后者由正线性组合得到。特别 $W_-(r_i)=W_+(r_i)^{-1}$。

取 $W=\operatorname{diag}_i W_+(r_i)$。令 $B$ 为复反对称矩阵，$B_{ij}^2=Q_{ij}$，并设
$$
     A=(\operatorname{diag}(a_i)+B)\otimes I_d,\qquad A_v=A+vI.
$$
考虑块矩阵
$$
                 \mathcal M=
                 \begin{pmatrix}
                    \eta W^{-1} & A_v^*\\
                    -A_v        & W
                 \end{pmatrix}.
$$
按树从叶到根消去各点的两组坐标。消去全部后代后，点 $i$ 的有效对角块恰为
$$
             M_i=\begin{pmatrix}
                    \eta W_-(t_i)&\bar Z_i I_d\\
                    -Z_i I_d&W_+(t_i)
                  \end{pmatrix},
      \quad
             M_i^{-1}=\frac1{R_i}
                  \begin{pmatrix}
                    W_+(t_i)&-\bar Z_i I_d\\
                    Z_i I_d&\eta W_-(t_i)
                  \end{pmatrix}.                                      \tag{4}
$$
叶点的第一式直接成立，逆矩阵式由 (3) 验证。具体看一条由 $i$ 通向正要消去的 $j$ 的边，写 $b=B_{ij}$，则其非对角块为
$E_{ij}=\begin{pmatrix}0&-\bar b\\-b&0\end{pmatrix}\otimes I_d$，
且 $E_{ji}=-E_{ij}$。故 Schur 补向 $i$ 加入的量为
$$
         E_{ij}M_j^{-1}E_{ij}
             =\frac1{R_j}\begin{pmatrix}
              \eta |Q_{ij}|W_-(t_j)&\bar Q_{ij} Z_j I_d\\
              -Q_{ij}\bar Z_j I_d & |Q_{ij}| W_+(t_j)
                              \end{pmatrix}.
$$
此时 $j$ 只接 $i$，所以没有其它待消块被改变。对子点求和即得 (4) 的归纳步。

## 联合凹性

由 (4) 中的可交换子块与 (3)，$\det M_i=R_i^d$。于是
$$
 \begin{aligned}
      \Phi(v,q)^d
          &=\prod_i R_i^d=\det\mathcal M\\
          &=\det W\,\det\big(\eta W^{-1}+A_v^* W^{-1}A_v\big)\\
          &=\det W\,\det\big(q W^{-1}+A^*W^{-1} A
                           +v A^*W^{-1}+\bar v W^{-1}A\big).
 \end{aligned}                                                         \tag{5}
$$
第二行直接对原矩阵的 $W$ 取 Schur 补。该行显示行列式内矩阵在 $q>|v|^2$ 正定，第三行显示它在 $(v,q)$ 的实坐标中仿射。因此由正定锥上对数行列式的凹性得到结论。

若普通正边上的 $Q_{ij}$ 为零，取非零的逼近并保持模界，(2) 的原始多项式及其乘性对数凹不等式均可传极限，无需矩阵表示本身收敛。对 $c_i=0$ 也使用[归一化前的逼近](gram-path.md#普通路和无向匹配)。消元中用到了后代间只有经父点的唯一路。一般有圈图上，(1) 的路径乘积会依赖选路，而 Schur 补还会改变其它非对角块，本证明尚未处理这一情形。

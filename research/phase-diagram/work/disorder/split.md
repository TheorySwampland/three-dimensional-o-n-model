# 把正场在行和列间任意分配

研究推导，待复核。有限铁磁球面图，$N\ge3$。这里准许[带预解式的方阵](chiral.md)改成长方阵，并把原来只改一份行列式改为同时改两份。这样在任何正场上取得一张随机**正定阵**，任意两点的横向核是其相应块的模方均值。不必求环境的附加方差，也不要求底图二部。相关的四分量二部图公式见[两份行列式 (2)](../center/determinant.md#角响应)。

## 两边独立给参数

先取 $(N,\delta,\mathbb F)=(3,4,\mathbb H),(4,2,\mathbb C),(6,1,\mathbb R)$，$\alpha=N/2$。每种标签 $e$ 给非负列 $v_e$ 和强度 $c_e\ge0$，底作用写为
$$
             \tfrac12\sum_e c_e\left|\sum_i v_{e,i}s_i\right|^2 .
$$
普通边取两端指示，给定正场沿 $X$。令 $\zeta_i=X_i+\mathrm iY_i$，以 $Z(p,q)$ 表示在底作用外加 $p\cdot\zeta+q\cdot\bar\zeta$ 的配分，不去掉底作用中的常数。写
$$
               (Tb)_i=\tfrac12\sum_e c_e v_{e,i}b_e,\qquad
               [b,d]=\tfrac12\sum_e c_e b_e d_e .
$$

各点放 $n_i$ 行，各标签放 $k_e$ 列，记行数 $n$、列数 $k$。**两者没有大小限制。** 给 $X$ 放独立中心 $\mathbb F$ 高斯，第 $i$ 点行与第 $e$ 类列上的模方均值为 $v_{e,i}$。以 $\int^\circ$ 表示对所有 $n_i,k_e$ 求和，并用高斯律乘
$$
        \prod_i\frac1{n_i!(\alpha)_{n_i}}
                    \prod_e \frac{(c_e/2)^{k_e}}{k_e!}.
$$
令 $A,B$ 为按行和按列重复的正实对角阵，分别由点表 $a$、标签表 $b$ 给出。定义
$$
          F(a,b)=\det B\,\det(A+X B^{-1}X^*).
$$
若矩阵有空维数仍用同一约定。按多项式延拓，可取任一复参数。则
$$
 \boxed{\qquad
    \int^\circ F(a,b)F(c,d)
                   =e^{[b,d]} Z(a+T d,\ c+T b).
       \qquad}                                                      \tag{1}
$$
这里 $c$ 单独出现时是第二份的点表，$c_e$ 始终是固定强度。特别注意，第一份的列参数加进了第二份的点源。

## 按两份中保留的列分类

将 $F(a,b)$ 写成按列取舍的式子，
$$
      F(a,b)=\sum_{J\subseteq [k]}
            \prod_{j\notin J} B_{jj}\;
           [\prod_{j\in J} t_j]\det(A+\sum_{j\in J}t_j x_jx_j^*).
$$
这是因为每个秩一增量至多一次，$x_j$ 是对应列。

两份都保留的列组成 $X_0$。只在第一份保留、标签为 $e$ 的一列在第二份给 $d_e$。对这列高斯取期望后，相应混合行列式把秩一阵换成协方差，即按行重复 $v_e$ 的对角阵。对该类列的数目、标签及编号求和，系数提取恰好给出在第一份中把 $a$ 换成 $a+T d$，因为每个相同标签的 $l$ 次插入有 $1/l!$，恰是行列式沿这张对角阵的 Taylor 公式。同理第二份为 $c+T b$。两份都不保留的列给出 $\exp[b,d]$。编号的组合系数把每个 $k_e!$ 分成上述四类各自的阶乘。

对于两份都保留的列，剩余行数至少等于列数才有贡献。用[任意非负列 (4)](../anisotropy/side.md#非负-gram-阵)，配合
$z_i=\zeta_i/\sqrt2$
即可读出 (1)。具体地，若行比列多 $r$，那里的 $2^{-r}$ 正好被两份源上的 $\sqrt2$ 消去。每个实非负参数下所有混合行列式非负。再对复数参数用模长处的非负式逐项支配，故所有有限参数下都绝对收敛，可在紧集上取任意固定阶导数。

## 正场的一族矩阵

给定 $h_i>0$，任取 $a_i,b_e>0$ 使
$$
                  a+T b=h/2 .
$$
以 $F(a,b)^2$ 乘 $\int^\circ$ 的测度，再按 (1) 归一，记期望为 $\mathbb E$。置
$$
       R=(A+X B^{-1}X^*)^{-1},\quad
       S=(B+X^*A^{-1}X)^{-1},\quad
       C=R X B^{-1}=A^{-1}X S .
$$
写 $E_i$ 为第 $i$ 点的行投影，$D_e$ 为第 $e$ 类的列投影，记
$$
                 U_i=\operatorname{tr} E_i R,\qquad
                 V_e=\operatorname{tr} D_e S .
$$
$K_{ij}=\langle Y_iY_j\rangle_h$，$H_{ij}=\operatorname{Cov}_h(X_i,X_j)$，$m_i=\langle X_i\rangle_h$。则
$$
 \boxed{\begin{aligned}
    \mathbb E U_i&=m_i,\\
    \mathbb E V_e&=c_e b_e/2+(T^{\mathsf T}m)_e,\\
    \operatorname{Cov}(U,U)&=K+H,\\
    \operatorname{Cov}(U,V)&=(H-K)T,\\
    \operatorname{Cov}(V,V)&=T^{\mathsf T}(K+H)T
                                              +\operatorname{diag}(c_e/2).
 \end{aligned}}                                                     \tag{2}
$$
还有每一块的模方公式
$$
 \boxed{\begin{aligned}
       \mathbb E\|E_i R E_j\|_{\rm HS}^2&=2K_{ij},\\
       \mathbb E\|D_e S D_f\|_{\rm HS}^2
               &=2(T^{\mathsf T}K T)_{ef}+\mathbf1_{\{e=f\}}c_e/2,\\
       \mathbb E\|E_i C D_e\|_{\rm HS}^2&=2(K T)_{ie}.
 \end{aligned}}                                                     \tag{3}
$$
前两式有任意阶对角重复时的通常含义，允许标签列不相邻。

事实上由行列式微分
$$
      \partial_{a_i}\log F=U_i,\qquad \partial_{b_e}\log F=V_e.
$$
后式用 $F=\det A\det(B+X^*A^{-1}X)$，此式由奇异值分解成立。对 (1) 的两个不同因子各微分一次就得 (2) 的三个协方差。两个导数改在同一因子上，行行、列列的对数 Hessian 是相应逆元块模方的负数，行列则是正的 $\|E_i C D_e\|^2$。与不同因子的二阶导数相减便得 (3)。例如行列微分在同一因子时作用于不同源，给 $(H+K)T$；在不同因子时作用于同一源，给 $(H-K)T$。

取 $N$ 为任意至少三的分量数，先固定三轴外的投影，保留半径 $r_i$。把 $h_i$ 换成 $r_i h_i$，$c_{ij}$ 换成 $r_i r_j J_{ij}$，按条件律使用 (1) 至 (3)。尤其
$$
     \mathbb E[r_i U_i]=m_i,\qquad
     \mathbb E[r_i r_j\|E_i R E_j\|_{\rm HS}^2]=2K_{ij}
$$
在按外投影平均后仍成立。此时 (2) 的第一条协方差亦可按 $r_i U_i$ 恢复，使用全协方差公式即可。

## 平衡选取与一个整数

设普通底图 $d$ 正则、普通键强 $\beta$，只用普通边标签，不另加单点。对齐次场取
$$
        a_i=h/4,\qquad b_e=h/(2\beta d).
$$
仍用未缩放的高斯矩阵 $X$。记 $s=h^2/(8\beta d)$。矩阵 $R=b_e(XX^*+s I)^{-1}$ 可直接读出磁化，且用 (2) 有
$$
        \operatorname{Var}(\operatorname{tr}R)\le 2\sum_i m_i/h .
$$
最后用 (1) 的两份相同参数，把 $a$ 换为 $e^u a$、$b$ 换为 $e^{-u}b$。因 $F$ 逐样本乘 $e^{u(n-k)}$，得
$$
     \boxed{\qquad
      \mathbb E e^{2u(n-k)}
          =\exp\!\big([b,b](e^{-2u}-1)\big)
                                  \frac{Z(h\cosh u)}{Z(h)} .
           \qquad}                                                \tag{4}
$$
单变量 $Z$ 按真实齐次场表示。特别在给定 $h$ 下，行列数差的方差为
$[b,b]+\tfrac14 h\sum_i m_i$。这些公式可在实参数紧集上作解析延拓。把 $u$ 取纯虚时，$h\cosh u$ 会读到原来的实场段。

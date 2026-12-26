# 正背景中的局部半周商与单轴二荷响应

**有限图定理，研究推导待复核。** 铁磁 XY，单位圆自旋，纵场为 $h\ge0$。写
$$
              X_i=\cos\theta_i,\qquad Y_i=\sin\theta_i,\qquad
              Z_i=\cos2\theta_i=1-2Y_i^2.
$$
取含 $x$ 的局部点集 $A$，约定 $|A|\le b$，内部有一棵各键强度至少 $\eta>0$ 的生成树。在 $A$ 每个顶点，度数及场强加相接总键强均至多 $b$。取任意实 Borel 函数 $F$，只读 $A$，$|F|\le1$，对全部 $A$ 共同反号不变。则对每点 $j$，
$$
      \boxed{\qquad
          |\operatorname{Cov}_h(F,X_j)|
                 \le C_{b,\eta}\operatorname{Cov}_h(Z_x,X_j).
       \qquad}                                                       \tag{1}
$$
特别可以取 $A$ 为一条边且 $F$ 为该边点积。亦可在不保持半周反号时用第一谐波作上盖，见下文。估计不要求 $j$ 在远处。

## 两层局部移位

两份独立带场真角写成 $\alpha+\delta,\alpha-\delta$，如[两层奇偶表 (2)](double.md#移动局部奇偶表)。层角作用为
$$
       2\sum_{ij} J_{ij}\cos(\alpha_i-\alpha_j)
                              \cos(\delta_i-\delta_j)
                         +2\sum_i h_i\cos\alpha_i\cos\delta_i .
$$
令 $U=(F(\alpha-\delta)-F(\alpha+\delta))/2$，$B_j=\sin\alpha_j\sin\delta_j$。可先将 $F$ 投到反射 $\theta\mapsto-\theta$ 的偶部，因为被去掉的部分和 $X_j$ 协方差为零。有
$$
       \operatorname{Cov}_h(F,X_j)=2 E[U B_j],\qquad
       \operatorname{Cov}_h(Z_x,X_j)=8 E[R_x B_j],
       \quad R_x=\cos\alpha_x\sin\alpha_x\cos\delta_x\sin\delta_x .
$$
$U$ 在任一层反射下变号，在任一层共同半周反号下不变，而单点两层同时半周反号也不变。

给定两层各处正余弦的绝对值，将 $U$ 按 $A$ 的四组符号作 Walsh 展开。每项有模至多一的系数，各点的符号次数模二表 $q_i\in\mathbb F_2^4$ 满足
$$
            \sum_{i\in A}q_i=(1,1,1,1),\qquad
                 \sum_a q_{i,a}=0\pmod2.
$$
给定幅度，作用中所有符号单项式的系数非负，包括新增场项。展开成 $\cosh$ 与 $\tanh$ 后，任一符号矩均非负。将 $A$ 内各层振幅改到 $[1/2,\sqrt3/2]$，则旧符号矩至多为新矩乘 $C_b$，包括插入 $B_j$ 的符号。确实各受影响的 $\tanh$ 因子至多缩小十六倍，且只有 $O_b(1)$ 个这样的因子。分母由总作用变化有界控制。$B_j$ 本身的振幅至多再损失四倍。

现在沿生成树，将 $U$ 贡献的全部次数表移至 $x$。每条树边有四种因子可切换，两层各选一个颜色。对应的四个向量张成模二偶和子空间。由叶到根切换，插入的 $B_j$ 保持不变，在分子展开项之间给出双射，每次费用至多依赖 $\eta$。于是目标表为 $R_x B_j$ 的符号表，可再按 $R_x$ 的振幅下界乘回振幅。对任意外部振幅，在 $A$ 上同时满足所用幅度条件的概率至少为 $c_b$，因局部角权振荡一致有界。积分并利用目标符号矩的非负性撤去限制，得到 $|E U B_j|\le C_{b,\eta} E R_x B_j$。

若改取半周奇的 $F$，此时两层正弦号仍各奇，但余弦号各偶。同一证明把 $\sum q_i$ 换成两层正弦的次数表，从而
$$
            |\operatorname{Cov}_h(F,X_j)|
                         \le C_{b,\eta}\operatorname{Cov}_h(X_x,X_j).
$$
一般函数可将两种上盖相加。

## 一片区域的远场总效应

记 $\dot s_A$ 为整张角表模去共同反号后的记录。取近场 $u$、补加的远场 $v$ 均非负，用 $P$ 标一批中心 $x$，每个中心任选符合上文条件的 $A_x$，可相交。要求 $u+t v$ 对 $0\le t\le1$ 都符合局部场强限制。由 (1) 逐点积分，
$$
     \sum_{x\in P}
       \|\mathcal L_{u+v}(\dot s_{A_x})-
                             \mathcal L_u(\dot s_{A_x})\|_1
                 \le C_{b,\eta}\left(E_{u+v}-E_u\right)
                                        \sum_{x\in P} Z_x.         \tag{2}
$$
这里变差是未除以二的约定。右侧各项均非负。$A_x$ 外部的场可以取硬钉极限。

写 $U=\operatorname{supp}u,\ V=\operatorname{supp}v$。若 $P$ 与 $U,V$ 分别不交，且两端硬钉曲率 $T(P,U),T(P,V)\le M$，则
$$
   \boxed{\quad
     \sum_{x\in P}
       \|\mathcal L_{u+v}(\dot s_{A_x})-
                             \mathcal L_u(\dot s_{A_x})\|_1
       \le C_{b,\eta,M} T(P,V)
               \left(\sum_{x,y\in P}
                  E_0\cos(2\theta_x-2\theta_y)\right)^{1/2}.
           \quad}                                                    \tag{3}
$$
事实上 $\sum Z_x$ 只读所有 $Y_x$。由[已有正场的单轴密度比较 (3)](../risk/background.md#任意带号横向真坐标)，加 $v$ 后该记录的密度相对加前介于 $e^{\pm 2\log(2) T(P,V)}$ 之间。这里用横向核随背景单调及两端增场，已把指定端之间的曲率换成无背景的硬钉曲率。于是 (2) 右侧至多 $C_{b,\eta,M}T(P,V)\, E_u|\sum Z_x|$。同一密度比较撤去 $u$ 后只须用 Cauchy，零场二阶矩是根号下总和的一半。

若 $P$ 触及近场，不要求 $T(P,U)$ 有界，改用真角全表的单侧上界。给定 $P$ 全角后，在 $s v$ 的强度参数上积分，按[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，其相对密度在 $P$ 全钉 $X+$ 时最大。最大值的对数为以 $u$ 为正背景的混合压强，按[任意正背景 (14)](../../ising-ii/weak.md#任意背景下的两点界)至多 $2\log(2) T(P,V)$，这里允许重叠的场。由密度积分为一，两律变差至多 $C_M T(P,V)$。结合 (2) 及 $|\sum Z_x|\le |P|$，得到
$$
     \sum_{x\in P}
       \|\mathcal L_{u+v}(\dot s_{A_x})-
                             \mathcal L_u(\dot s_{A_x})\|_1
             \le C_{b,\eta,M} |P|\,T(P,V),\qquad T(P,V)\le M .      \tag{4}
$$
这里只需 $P\cap V=\varnothing$。特别适用于接触固定强度端面的局部边。

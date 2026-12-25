# 一份符号熵和两磁腿的协方差必须发散

**研究推导，待复核。** [扣量前后符号的熵](signentropy.md)也可以用反方向。所得下界只要在真实零场图上计算一份函数，不必记录桥。取该页的三维最近邻、任意固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 及纯牛顿可积纪录。先送偶周期热力学和格距，最后增大固定抽签参数 $t$。

## 原图上的检验

取两根不同实轴 $X,Z$，磁读数都用[同一规范](signentropy.md#三维普通桥给出的下界)。$f$ 是非负光滑紧支窗，$G(f,f)=1$，$B$ 为包含该支撑的有界开盒。在原图给定 $r_i=|X_i|$，记 $P_{r,S}$ 为该零场符号图在 $S$ 上的符号边缘，$U_S$ 为独立公平号。令
$$
  \mathscr I_t(r)=
            \mathbb E_S D(P_{r,S}\Vert U_S),\qquad
        \Pr(i\in S)=\min(1,t/(R^3 g_R))\quad(i/R\in B),
$$
独立抽签，盒外不取。这个函数随每个 $r_i$ 不减。存在 $c>0,\ t_0<\infty$，使对每个固定 $t\ge t_0$，
$$
  \boxed{\quad
       \liminf_R\mathbb E\left[
           (X_R(f)^2-Z_R(f)^2)\,\mathscr I_t(r)\right]
                                       \ge c\sqrt t .
       \quad}                                                       \tag{1}
$$
特别 $\liminf_R\operatorname{Var}\mathscr I_t(r)\ge c' t$，因为两枚磁平方之差均值为零，且有一致二阶矩界。这里 $\mathscr I_t$ 不读各点具体的符号值。

在任一有限图上，设 $\mu,\nu$ 是[两个耦合表](signentropy.md#两个耦合表)的符号边缘，$\nu$ 使用较小耦合。由该页的超模序 (2) 及 $\log\nu$ 超模，
$$
          D(\mu\Vert\nu)\le D(\mu\Vert U_S)-D(\nu\Vert U_S).
                                                                    \tag{2}
$$
确实右边减去左边恰为 $(\mu-\nu)\log\nu$。这也给出了 $\mathscr I_t$ 的单调性。

## 反向读一条桥

用[两份符号资料](signentropy.md#比较两份符号资料)的 $\mathbb P,\mathbb P'$。两边都保留 $\gamma,Y,S$，符号在 $\mathbb P$ 下用未削弱半径 $r$，在 $\mathbb P'$ 下用实际余图半径 $r'$。则
$$
             \liminf_R D(\mathbb P\Vert\mathbb P')\ge c\sqrt t .
                                                                    \tag{3}
$$
为此沿用同页 (6)–(8) 的 $v,A_R,B_t$，$B_t$ 的有限个中心近似记作 $B_{R,t}$，用稀疏符号及两边共同可见的 $r$ 计算。设
$$
                       L_R(v)=\frac1{\alpha m_R}\sum_i v(i/R)T_i .
$$
两份资料中它有完全相同的边缘，其极限有 $\Pr\{L(v)>3a\}>c_0>0$。这一次利用路径本身，测试
$$
             L_R(v)>3a,\qquad |A_R-B_{R,t}|<a .                   \tag{4}
$$
由[真空中的平方误差 (8)](signentropy.md#定心平方的指数误差)，$\mathbb P$ 下第二个条件失败的概率上极限至多 $C e^{-c\sqrt t}$。确实该条件不读路径，可以使用相对真空的一致二阶密度界。故 (4) 在 $\mathbb P$ 下概率下极限至少为 $c_0/2$。另一方面，在 $\mathbb P'$ 下同时有 (4) 时
$|A_R-L_R(v)-B_{R,t}|>2a$，其概率上极限也至多 $C e^{-c\sqrt t}$，由同一误差估计在余图中使用即可。取二值相对熵就得到 (3)。

给定 $\gamma,Y,S$ 应用 (2)，再按共同边缘积分，得到
$$
        D(\mathbb P\Vert\mathbb P')
               \le\mathbb E_{\rm 桥}[\mathscr I_t(r)-\mathscr I_t(r')] .
$$
分别在 $X$ 轴和 $Z$ 轴打开指定的同一条桥。给 $X$ 的读法在开桥前保持完整 $r$，给 $Z$ 的读法在开桥前保持 $r'$。因此有限图上恰有
$$
    \mathbb E_{\rm 桥}[\mathscr I_t(r)-\mathscr I_t(r')]
         =\frac{\mathbb E\left[(X_R(f)^2-Z_R(f)^2)
                                           \mathscr I_t(|X|)\right]}
                      {\mathbb E X_R(f)^2}.
$$
也可直接在给出全部 $Y$ 后对 $X$ 开桥，在给出全部 $X$ 后对其它坐标中的 $Z$ 开桥。分母趋一，证明 (1)。

## 只在符号图上作一次微分

把 $\mathscr I_t$ 看作平方表 $q_i=X_i^2$ 的函数 $F_t(q)$。在有限图的内点，它对每个 $q_i$ 的导数非负。对 $r$ 图中一条边耦合 $J_e$，$e=\{i,j\}$，写 $\beta$ 为实际逆温度，有
$$
 \begin{aligned}
    q_i\partial_{q_i} F_t
       &=\tfrac12\sum_{e\ni i}J_e\,E_e(r),\qquad
                    J_e=\beta r_i r_j,\\
    E_e(r)&=\mathbb E_S\operatorname{Cov}_r
          \big(\sigma_i\sigma_j,\log P_{r,S}(\sigma_S)\big)\ge0 .
 \end{aligned}                                                       \tag{5}
$$
确实熵的导数沿概率总和保持一的路径不含常数项，余项就是边作用的协方差。非负性来自 (2)。零半径的导数可用连续极限，因为对任一单点半径延至负数时，反转这一点的符号至多置换边缘概率，熵是该半径的偶实解析函数。

在同一有限球面图上作共同转动，方向取 $X'=Z,\ Z'=-X$，对 $X_R(f)Z_R(f) F_t(q)$ 分部积分，得到
$$
       \mathbb E[(X_R(f)^2-Z_R(f)^2)F_t(q)]
            =2\sum_i\mathbb E[
              \partial_{q_i}F_t(q)\,X_i Z_i X_R(f) Z_R(f)] .
                                                                    \tag{6}
$$
给定各轴绝对值时，各色符号独立，右侧每一项都非负。由 (1)，(5)–(6) 中**每份原始幅度**只用一张未削弱的符号图，就可写出必须达到 $\sqrt t$ 的混合响应。没有给出这一响应的反向增长上界。

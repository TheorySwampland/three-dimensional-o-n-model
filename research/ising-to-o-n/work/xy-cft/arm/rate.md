# 同号荷比随场增长及端点的角分配

**研究推导，待复核。** 取有限铁磁 XY 图，非负场沿第一轴，$z_x=e^{\mathrm i\theta_x}$。对非负整数表 $P,Q$ 记 $z^P=\prod_x z_x^{P_x}$、$|P|=\sum_xP_x$，并写
$$
      C_h(P)=\langle z^P\rangle_h,\qquad
           R_h(P,Q)=\frac{C_h(P+Q)}{C_h(P)}.
$$
以下取分子分母均正。除了场强，还允许各场边有实偏移 $\phi_x$，作用为 $\sum_x h_x\cos(\theta_x-\phi_x)$，在零偏移处求导。此时对数在零点附近取连续支。

## 逐场边的比较

定义
$$
  D_x=\frac1{\mathrm i}\partial_{\phi_x}\log R_h(P,Q),\qquad
  S_x=\partial_{\log h_x}\log R_h(P,Q),\qquad
  n_x=h_x\partial_{h_x}\log[ Z_h(P+Q)Z_h(P)] ,
$$
其中 $Z_h(P)=Z_h C_h(P)$ 是未归一积分。则
$$
 \boxed{\qquad
       0\le S_x\le D_x,\qquad D_x^2\le n_x S_x,\qquad
                                      \sum_x D_x=|Q|.
 \qquad}                                                          \tag{1}
$$
特别地，$R_h$ 随每个场强不减，对 $t\ge1$，
$$
                    R_h\le R_{th}\le t^{|Q|}R_h .
$$
若 $\mathcal P_x(P)=\partial_{\phi_x}\log C_h(P)/\mathrm i$，则
$\mathcal P_x(P+Q)\ge\mathcal P_x(P)$。增加同号荷时，每个场端的角响应都不减，增量的总和正好是增加的净荷。

在 $Z_h(P+Q),Z_h(P)$ 中分别抽一份带号流，普通边和场边的指数都按副本展开。参考方向取正电荷送往固定场端为正，故场边相位因子为 $e^{\mathrm i\phi_x}$ 或其共轭。给全部副本共同编号，如[星形变分](../amplitude/variation.md#两个方向表)，和方向 $A$ 保持每份箭头，差方向 $B$ 只在第二份反向。给定无向总重数，两套方向条件独立且各自均匀，格点净出量分别为 $2P+Q$ 和 $Q$。固定此表，令 $a_c,d_c$ 是一枚场边副本 $c$ 的两个方向均值。

有 $0\le d_c\le a_c\le1$。确实，对于净出量为非负表的单层，在各格点按净出量补入外腿，再把入出半边均匀配对，场端不配对。每枚新增腿都到场端，场端之间的段可以公平反转，所以每个场边均值非负。为证 $a_c\ge d_c$，给定两方向相反的副本集。在这些副本上保持 $A$ 的方向，条件下是一套均匀定向，净出量恰为 $P$，因此每个场端的条件均值非负。其余副本在 $a_c-d_c$ 中无贡献。

于是
$$
         D_x=\mathbb E\sum_{c\text{ 在 }x}d_c,\qquad
         S_x=\mathbb E\sum_{c\text{ 在 }x}a_c d_c .
$$
第二式因为 $A_c B_c$ 恰为第一份副本取一、第二份副本取负一的归属符号。$n_x$ 是该处场副本数的均值。对 $D_x$ 用 Cauchy，$\sum_xD_x$ 由净流守恒给出，得到 (1)。零场边由连续性处理。这里使用了 $P,Q$ 逐点同号，不主张比值随任意内部边单调。

当 $P=0,Q=e_i$ 时，写 $m_i=\langle X_i\rangle_h$、$K_{ij}=\langle Y_iY_j\rangle_h$、$L_{ij}=\operatorname{Cov}(X_i,X_j)$。有 $D_x=h_xK_{ix}/m_i$、$S_x=h_x L_{ix}/m_i$、$n_x=2h_xm_x+S_x$，所以恢复[单源两个终点 (3)](../../lee/partner.md#两次独立配对)的 $K_{ix}^2\le L_{ix}(L_{ix}+2m_im_x)$。当 $P=Q=e_i$ 时，
$$
  D_x=\frac{2h_x\langle X_iY_iY_x\rangle_h}{\langle z_i^2\rangle_h}
                    -\frac{h_x K_{ix}}{m_i}\ge0
$$
还恢复[换腿](transfer.md#有限图的换腿)中以 $h$ 作重腿的一式。(1) 同时给出这个差量的强度导数控制。

## 近邻域完整时保留一枚真实磁化

取三维自由 $\beta_\chi$，假设[非零全格距极限](../normalization.md)。沿用[任意外场图的裂腿界](../amplitude/split.md#结论)的 $R,w,s$ 以及 $g_r=a_r^2,b_r,d_r=b_r/g_r$。将原图在 $Q_R$ 内取完整，纵场支在其外，允许图在外部删边。对 $x,y\in Q_{\lfloor R/8\rfloor}$，$l=1\vee|x-y|_\infty\le s$，有
$$
 \boxed{\quad
       \langle z_x z_y\rangle_h
           \le C w\min\{m_x,m_y\}\,d_s/d_l .
       \quad}                                                       \tag{2}
$$
这里 $w=W_{\lfloor R/2\rfloor}\le\epsilon_0 a_s$，$s\le R/20$，可再缩小固定的 $\epsilon_0$。两点可重合。与所引裂腿界相比，当真实响应比外部全正的上界极小时仍保留一枚真实响应。

只证右侧取 $m_x$ 的式子，零磁化时由 $\langle z_x z_y\rangle_h\le m_xm_y$ 直接得出。取一枚与 $x,y$ 都相隔 $\asymp s$ 的边长 $\asymp s$ 体窗，均匀概率记为 $f$，场增到 $h'=h+(w/g_s)f$。可先取 $s$ 充分大，保持 $f$ 到 $x$ 的距离至多 $2s$，$f$ 在 $Q_{R/4}$ 内。也可将 $s$ 的上界改为 $R/L$，$L$ 是充分大的固定常数，因为用固定倍数缩小的 $s$ 只损固定倍数，$l$ 较大时用 $m_xm_y$ 即可。于是在当前有限图上 $m'_x\ge c w$。具体地，完整邻域给窗上到 $x$ 的撤场横向核至少 $c g_s$，见[留盒探针](transfer.md#真实外端)。原磁化不超过 $w$，新增磁化由次可加性及全格二点行和至多 $C w$。故用 $K_{h'}\ge K_0-m'm'^{\mathsf T}/2$ 及 $m'=K_{h'}h'$ 即得。

另一方面，先增边增场至全格六个外半空间，再保留这枚附加体窗，按[添加小窗的裂腿证明](../amplitude/split.md#让磁化局部可比)有 $\langle z_x z_y\rangle_{h'}\le C w^2 d_s/d_l$。该证明中小窗只需对 $l\le s/100$ 加入，故可原样取其 $x+s e_1$ 附近的体窗。其余 $l$ 在原图直接用 $m_x m_y$。最后在未补外部普通边的图上，对 $P=e_x,Q=e_y$ 用 (1) 比较 $h,h'$，即得 (2)。分母使用的是这张图的 $m'_x$，未将同号荷比直接增边。

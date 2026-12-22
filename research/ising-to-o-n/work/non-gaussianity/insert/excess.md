# 条件二维角图中的正半定差

**研究推导，待复核。** 在[零场重插](conditional.md)中取 $\dim A=2$，$N\ge4$。在 $A$ 取正交轴 $X,W$，在另一块取 $Y$。本页以条件角图的一个同号四腿差给出 (1) 的等价刻画。它用普通两点及一枚同号二荷，未在任何图上观察路径。

## 差矩阵

用带 $\sqrt2$ 的实轴。给定 $a$，以 $\langle\cdot\rangle_A$ 表条件图。写
$$
   Q_{ij}(f)=\langle X_i X(f)W_j W(f)\rangle_A,\qquad
   C_{ij}(f)=R_i(f)R_j(f)-Q_{ij}(f).
$$
则在每一张条件图上
$$
   C(f)\succeq0,\qquad 0\le C_{ij}(f)\le R_i(f)R_j(f).               \tag{1}
$$
第一式和左下界均由[同号两腿型](../spur/mixed.md#同号两腿的双线性型)。具体地记 $\zeta=X+\mathrm iW$，同号源的一侧二阶差
$$
    2\langle\zeta_i\bar\zeta(f)\rangle_A
                      \langle\zeta_j\bar\zeta(f)\rangle_A
           -\langle\zeta_i\zeta_j\bar\zeta(f)^2\rangle_A
                          =8 C_{ij}(f)
$$
按配对或同时转角得到。该差在各处非负且半正定。上界只用 $Q_{ij}\ge0$。

令 $H_X$ 为[重插读数 (1)](conditional.md#只留一块条件角变量)中的 $H$，$H_W$ 把 $X$ 全换成 $W$。由两块的条件独立，有限图上恒有
$$
     E_R(f,v)
        =\langle H_X H_W\rangle
               +\sum_{ij} v_i^\# v_j^\#\,\mathbb E[S_{ij} C_{ij}(f)] .
                                                                    \tag{2}
$$
这里 $H_X$ 和 $H_W$ 对另一块的条件均值都是同一个 $H_B$。在交叉项中 $R_i R_j$ 换成了 $Q_{ij}$。

## 磁链只消掉交叉项

在可积纪录和 W 下，$\langle H_X H_W\rangle\to0$。确实在
$\langle X(f)W(f)D_{XY}(v)D_{WY}(v)\rangle$ 中，两普通端颜色不同，故不能互配。由[全部含磁腿的词](../polar/all.md#恢复全部含磁腿的词)，必须依次经过 $D_{XY}$、$D_{WY}$，余下中段的颜色为 $Y$。结果是
$\alpha^2 G(vp_f,vp_f)$。两个带一份 $D$ 的交叉项和普通项在展开 $H_XH_W$ 时分别消去它。没有用纯张量等于 Wick 平方。

于是[重插条件](conditional.md)等价于
$$
             \boxed{\quad
           \sum_{ij}v_i^\# v_j^\#\,\mathbb E[S_{ij} C_{ij}(f)]
                            \longrightarrow0 .
                   \quad}                                           \tag{3}
$$
非负 $v$ 的每一项都非负。即使允许 $v$ 带号，核 $S\circ C$ 也是半正定的。未加权条件四腿差的消失会要求更强的输入。特别是用磁窗本身而非 (3) 中的 $S$ 矩阵作压缩时，
$$
       \sum_{ij}f_i^* f_j^*\,\mathbb E C_{ij}(f)
          =\operatorname{Var}(\langle X(f)^2\rangle_A)
             +\langle X(f)^2\rangle^2-\tfrac13\langle X(f)^4\rangle .
$$
此处第一项在 W 的快增长纪录上甚至可以有正下界，见[条件振幅投影](../twoplane/amplitude.md)。所以保留另一块的权是实质性的。

## 给 FKG 的一项等价读数

在 $A$ 内再给定两轴的相对平方振幅。用 $J_i$ 表此时 $X_i X(f)$ 的条件均值，$J'_j$ 表 $W_j W(f)$ 的条件均值。它们由两张条件 Ising 图给出，一个递增、一个递减，并且给定相对振幅后两种符号独立。因此
$$
                C_{ij}(f)=-\operatorname{Cov}_A(J_i,J'_j).
$$
若 $R_i R_j>0$，则 $C_{ij}/(R_iR_j)$ 也是一减去把相对振幅按 $J_i/R_i$ 倾斜后 $J'_j$ 的均值与原均值的比。故所需的是这个相对损失在 $v_i^\#v_j^\# S_{ij}R_iR_j$ 的总权下趋零。该总权平均有界。事实上 $\sum_{ij}v_i^\# v_j^\# S_{ij}R_iR_j$ 是 $\mathbb E[D_{XY}(v)X(f)\mid P_Bs]$ 的平方对 $B$ 角变量的条件均值，故用 Jensen 和原图高矩即可。零分母处由 (1) 直接去掉。

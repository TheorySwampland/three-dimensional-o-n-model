# 用另一块的条件二点在零场重插终点

**研究推导，待复核。** 以下在[可积二荷纪录](../polar/moment.md#从带真空因子的乘积公式恢复实际时间的经验矩)及 W 下，取 $N\ge3$，$1<\rho<3/2$。按[磁链子列](../polar/all.md#恢复全部含磁腿的词)取限。给出一个二阶充分条件。只在**原图、零场、无任何指定路径**时检验，不对余图作假设。结论包含全程实际时间的 Laplace 变换。

## 只留一块条件角变量

所有实轴读数带 $\sqrt2$，如 $X_i=\sqrt2\,s_i^1$。颜色分两块 $A,B$，$\dim A\ge1,\ \dim B\ge2$。$X$ 在 $A$，$Y,Z$ 是 $B$ 中两种正交颜色。令 $a_i=|P_A s_i|^2$。给定 $a$ 两块独立，角图中的腿均带实际半径。先在大偶周期图取条件。对固定光滑非负紧支磁窗 $f,g$ 和时间窗 $v$，写
$$
 \begin{gathered}
     f_i^*=\frac{f(i/R)}{R^3\sqrt{g_R}},\qquad
     v_i^\#=\frac{v(i/R)}{m_R},\qquad
              p_f=G*f,\qquad X(f)=\sum_i f_i^*X_i,\\
     R_i(f)=\mathbb E[X_iX(f)\mid a],\qquad
     S_{ij}=\mathbb E[Y_iY_j\mid a],\qquad
     b_i(f)=\frac{\alpha b_R}{\sqrt{g_R}}p_f(i/R).
 \end{gathered}
$$
$g_R,b_R,m_R,G,\alpha$ 同[实际时间切口](../tensor/cut.md)。记 $D_{XY}(v)=\sum_i v_i^\# X_iY_i$。定义
$$
 \begin{aligned}
    H&=D_{XY}(v)X(f)-\alpha Y(vp_f),\\
    H_B&=\mathbb E[H\mid P_B s]
          =\sum_i v_i^\# Y_i(R_i(f)-b_i(f)),\\
    E_R(f,v)&=\mathbb E H_B^2
      =\sum_{ij}v_i^\# v_j^\#\,
       \mathbb E[S_{ij}(R_i(f)-b_i(f))(R_j(f)-b_j(f))].
 \end{aligned}                                                       \tag{1}
$$
这里 $R_i(f)\ge0$ 由零场实配对，$\mathbb E H_B^2$ 自动有界，由条件 Jensen 和磁、张量窗高矩。$H$ 本身一般有非零二阶矩。

**充分条件。** 若对所有上述 $f,v$ 有 $E_R(f,v)\to0$，则真实零场普通桥满足
$$
 \boxed{\begin{aligned}
      \int T(v^\#)^n\,d\mu_{gf}
          &\longrightarrow n!\alpha^n\langle g,G(vG)^n f\rangle,
                           && n\ge0,\\
      \int e^{-uT(v^\#)}\,d\mu_{gf}
          &\longrightarrow \langle g,G_{uv} f\rangle,
                           && u\ge0 .
 \end{aligned}}                                                      \tag{2}
$$
$G_{uv}$ 为[势核](../polar/field.md#结论)。对给定的 $g,f,v,n$，第一行只需 $f$ 及递推中出现的 $f_{j+1}=v G f_j$，$f_0=f$，$j+1<n$，以同一 $v$ 作 (1) 的检验。$G$ 局部可积，故这些窗仍光滑紧支。下文不假设普通、二荷轴值可比。箭头均含先取热力学极限或对足够大的周期图作相应的上极限。

## 在剩下的两轴上作总阶归纳

若 (1) 趋零，令 $D=\sum_i v_i^\#(Z_i^2-Y_i^2)/2$。则所有固定 $j$ 有
$$
                     \langle H_B^2 D^j\rangle\to0 .                 \tag{3}
$$
用 (1)、条件 Jensen 及[实空间平滑](../polar/all.md#实空间平滑)的固定高矩作插值即可。将 $H_B$ 中的减号换为加号，记 $H_{B,+}$，同样有全部固定高矩界。

在 (3) 中先取 $a$，随后仅移动 $B$ 块。对当前 $a$，$R_i(f),b_i(f)$ 都是固定数，故 $H_B$ 是一个带符号的普通 $Y$ 磁窗。按[总标记次数归纳](../driven/total.md#总阶归纳)，在 $B$ 图上取一条由 $H_B,H_B$ 给出的 $Y$ 路，其定标时间为 $L=T(v^\#)$。允许先指定若干带偶数次标记的闭圈，在 $B$ 块内扣除它们的全部时间。**这一步保持 $A$ 的半径表 $a$ 不变**，不把 $R_i(f)$ 换成整体缩半径后的条件均值。以下核实所引归纳在此处的使用。

* 在每份 $a$、每份指定圈后的图上，$Y$ 路加衰减 $e^{-\lambda L}$ 后的总二次型非负，由[单轴删圈](../twoplane/tilt.md#历史的正核)应用于 $B$ 图和当前带号窗。
* 计算 $\langle H_B^2 D^j\rangle$，每条带标记的被动圈只有正偶阶，每枚在目标路上的标记给负的时间。先对 $a$ 积分后再作归纳。指定圈指数表为 $\mathbf r$，主路指数为 $k$ 时，绝对积分受 $\langle H_{B,+}^2(-D)^{k+|\mathbf r|}\rangle$ 乘一个固定常数上控，因换正号后所有项非负。所需下一阶余项同理。
* 若 $k+|\mathbf r|=j$ 而所有低总阶已消失，在衰减正性式的 $k$ 次 Taylor 截断上先取格距极限、再送 $\lambda\downarrow0$，得到乘 $(-1)^k$ 后的积分下极限非负。它们按严格正系数相加就是 (3)，故逐项消失。起点为 $j=0$ 的 (3)。最后对 $H_B+zY(g)$ 的衰减二次型用判别式和任意有限阶 Taylor 余项，得到混合项的每阶相消，见[一端换窗](../driven/loop.md#一端换成普通磁窗)。

因此若 $d\mu_{gi}^{B,1-a}$ 表在角图 $B$ 上的普通桥，从 $g$ 到点 $i$，含两端实际半径及两枚 $\sqrt2$，有
$$
          \mathbb E_a\sum_i v_i^\#(R_i(f)-b_i(f))
                 \int L^k\,d\mu_{gi}^{B,1-a}\longrightarrow0 .
                                                                    \tag{4}
$$
$L$ 是 $B$ 块的绝对时间，各点可用总量为 $1-a_i$。所用的衰减、闭圈和时间势全是 $B$ 块的工具。

## 接回物理路径

含 $b_i$ 的项利用[先指定一个颜色](../amplitude/carry.md#先给普通链指定一个未观测的颜色)，恰为
$\alpha\int T(v^\#)^k\,d\mu_{g,vp_f}$。含 $R_i(f)$ 的项给 $A$ 块的另一条普通路，起点 $i$，终点 $f$。两路在原图是两对指定端相互连接的密度，两种颜色强制唯一配对。具体地，$a$ 的分布含两角配分乘积，两份普通路密度中的分母约去后，将两块各自时间扣掉，对剩余振幅积分，恰恢复总半径为一减去两路时间的余配分。按[两臂时间](../twoplane/cut.md#一段的精确余图实验)，在 $i$ 合为一条路和一枚切口，只有切口前的时间受 $k$ 次权。因此 (4) 是
$$
          \int d\mu_{gf}\int_0^\zeta
                v_{I_s}^\# T_{<s}(v^\#)^k\,ds
                -\alpha\int T(v^\#)^k\,d\mu_{g,vp_f}\longrightarrow0 .
$$
内积分恰为 $T(v^\#)^{k+1}/(k+1)$。递推得到 (2) 首式。第二式由参考矩的指数增长界、下一阶截尾及[势核的恢复](../polar/field.md#从实际矩到势核)得到。所有矩递推只用一端的重新插入，也不要求真实路径先有 Markov 极限。

本页的条件在 $N=3$ 可只给定单轴的平方振幅，在 $N=4$ 可给定二维块的平方振幅。后者有[角度上的非负差](excess.md)。W 已使 $H$ 对未加势的任何固定 $Y(g)$ 渐近正交，却没有直接给出 (1) 的条件二阶矩趋零。

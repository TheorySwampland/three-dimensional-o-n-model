# 固定一个二平面的半径后，二荷条件核的平方有严格幂次增益

**研究推导，待复核。** 取三维最近邻、固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 假设 W，沿[可积二荷牛顿纪录](selector.md)。先在有限偶周期图条件抽样，取热力学体积、格距、平滑半径的依次极限；也可按此顺序取对角列。下面仅用[纯无迹张量](../frequency/residual.md#等式)的固定平滑窗矩收敛，以及给定半径后的圆周图。

## 结论

取两根实轴 $Y,Z$，用单位自旋写 $z_i=s_i^Y+\mathrm i s_i^Z$。给出全部其它真实坐标，记这些资料为 $\mathcal A$，帽号表示条件平均。剩下的 $z_i$ 是给定半径的零场铁磁圆周。只给出全部半径也相同。取
$$
        T_R(u)=\frac1{\alpha R^3 b_R}\sum_i u(i/R) z_i^2 ,
                   \qquad D_R(u)=\operatorname{Re} T_R(u).
$$
于是 $D_R$ 的极限是 $D=P_Y-P_Z$，其中 $P_j=\frac12{:X_j^2:}$，$X_j$ 为独立的牛顿场。$T_R$ 的极限是 $:(X_Y+\mathrm iX_Z)^2:/2$。令 $\eta\ge0$ 为固定光滑紧支近似单位，质量一，$u_x=\eta_{\ell,x}$，$0<\ell\le1$。对 $x,y$ 在固定紧盒 $K$ 内，记
$$
          C_R(x,y)=\widehat{D_R(u_x)D_R(u_y)},\qquad
                 r=\ell+|x-y|.
$$
有 $C_R(x,y)\ge0$，并且
$$
 \boxed{\begin{aligned}
   \limsup_R\mathbb E C_R(x,y)^2
              &\le C\ell^{-4/3} r^{-8/3},\\
   \limsup_R\ \ell^2\mathbb E\int_{K^2} C_R(x,y)^2\,dx\,dy
              &\le C_K \ell^{2/3}.
 \end{aligned}}                                                     \tag{1}
$$
特别地，给定 $\mathcal A$ 以后任取两份条件独立样本 $D_R^1,D_R^2$。对任意有界确定窗 $v$ 支在 $K$ 中，
$$
       \limsup_R\left\|
         \ell\int v(x)D_R^1(u_x)D_R^2(u_x)\,dx
                  \right\|_2\le C_K\|v\|_\infty\ell^{1/3}.          \tag{2}
$$
两份不需要分别给出第二个平面的半径。这里要求的正是两份的半径逐位置相同。

## 双角公式

写 $T_x=T_R(u_x)$，置
$$
         A=\widehat{T_x\overline{T_y}}=2C_R(x,y),\quad
         Q=\widehat{T_x^2\overline{T_y}^{\,2}},\qquad
         U=\widehat{|T_x|^2|T_y|^2}.
$$
等式用全角不变性。三项非负，并有
$$
           A^4\le Q U,\qquad
           A U\le
               \widehat{T_x\overline{T_y}|T_x|^2|T_y|^2}.           \tag{3}
$$

确实，对给定半径的任意圆周图，用 $c(B)$ 表整数角荷 $B$ 的 Fourier 系数。由[两份角度](../elliptic/forecast/gram.md#两份角度)，
$$
               c(B)c(E)\le\sqrt{c(B+E)c(B-E)} .
$$
取 $B=2(\delta_i-\delta_j)$ 和 $E=2(\delta_k-\delta_l)$。乘上四处半径平方、对应的四枚非负窗权及单位，先逐项开根再作 Cauchy，正好给 $A^2\le\sqrt{Q U}$。第二条是在各个角荷上用
$$
        c(B)c(E)\le\tfrac12(c(B+E)+c(B-E))
$$
后求和，即对角余弦用 Ginibre。$|T_x|^2|T_y|^2$ 的展开在所有角荷同时反号下不变。

## 一个跨窗收缩及两个跨窗收缩

对任意固定 $\ell$，三个无条件矩均有格距极限，且有
$$
   \begin{aligned}
      \lim_R\mathbb E A&\lesssim r^{-2},\\
      \lim_R\mathbb E Q&\lesssim r^{-4},\\
      \lim_R\mathbb E\big[T_x\overline{T_y}|T_x|^2|T_y|^2\big]
                         &\lesssim r^{-2}\ell^{-4}.
   \end{aligned}                                                    \tag{4}
$$
具体按极限复高斯磁腿收缩。若两窗分离且距离与 $r$ 同阶，每根跨窗磁线付 $C/r$。首式有两根，次式四根全跨窗。末式在 $x$ 窗比反荷多两根正磁腿，故至少两根跨窗。余下至多四根内线按放缩每根付 $C/\ell$。定标到单位窗后内线图的各点度数至多二，积分有界，因为 $|x|^{-1}$ 局部平方可积，消去一个点时直接用 Cauchy 即可。相近两窗的证明用全部线按 $\ell$ 放缩。

由 (3) 及两次 Hölder，
$$
       \mathbb E A^2
       \le(\mathbb E A\sqrt U)^{2/3}(\mathbb E Q)^{1/3}
       \le(\mathbb E A\ \mathbb E[A U]\ \mathbb E Q)^{1/3}.
$$
代入 (4) 即得 (1)。固定 $\ell$ 后，所有位置均可先按条件 Jensen 和[张量统一矩](../../large-charge/tensorhardy.md#结论)控制，因此允许上极限移入固定盒积分，$8/3<3$ 给出末行。将 (2) 平方，按条件独立后正是 (1) 中的平方核配上两枚窗。

## 共同半径下的有限套对比

在此固定半径圆周中，$D_R$ 是给定半径的一维加一维振幅差。故给定 $\mathcal A$ 后，$D_R$ 的未平滑位置向量仍有格条件，且关于整体反号对称。任意固定有限套条件独立样本的两两交叉项都满足 (2)。另一方面，每份自己的平方收缩按[局部恢复](../thickness/recovery.md#局部平方)给出 $P_Y+P_Z$。这份和在各样本间相同，因为给出两轴总半径和其它真实轴以后，取对角无迹张量
$$
   (s_i^Y)^2+(s_i^Z)^2-\frac2N
$$
的极限。该极限除以 $\alpha$ 后是 $(1-2/N)(P_Y+P_Z)-(2/N)\sum_{j\ne Y,Z}P_j$，其中余下各 $P_j$ 可由已给磁场平滑后平方恢复。这里用到 $N\ge3$。

具体记 $C_\eta=\int G(\eta*\eta)$，取 $\eta$ 对称。对有限实系数表 $a,c$ 写 $D_a=\sum_j a_j D^j$，$D^j$ 为共同极限的各份样本。于是对于固定光滑紧支 $v$，
$$
   \frac{\ell}{2C_\eta}\int v(x)
      \left[D_a(u_x)D_c(u_x)
                  -\mathbb E(D_a(u_x)D_c(u_x))\right]dx
               \ \longrightarrow\ (a\cdot c)(P_Y+P_Z)(v)            \tag{5}
$$
于二阶均方成立。固定半径的平滑积分可先以有限点逼近，依靠同一张量矩界和窗的平移连续性即可。按条件独立取任意有限套，格距后仍可保留原来各份的联合分布极限，不必把极限条件资料等同于若干张连续场。特别，(5) 没有主张归一后的多份和在格点或连续极限与单份同律。

# 周期图上给出整个远端后的旋转和互信息

取[周期观测](torus.md)的三维临界 XY 假设。$R$ 为最短边，最大边为 $O(R)$，$a_R^2$ 是全格自由态轴向单分量二点。设 $T=1+\max_{r\le R}\mathcal T_r$，$2\theta=1-\delta<1$。下面把一端的有限精度改为完整真实自旋，并给出平面在 $\Delta=3/4$ 时的精度损失。全格距非零极限仍是前提。

## 定理

在周期图的格点集 $D$ 观测自旋。取 $d=3$ 时 $D$ 任意，取 $d=2$ 时要求 $D$ 位于固定个时间层，不要求层间隔。令 $V$ 是距 $D$ 至少 $cR$ 的所有格点的任意真实记录，允许独立噪声的后处理。令
$$
 Z_d=R^d a_R^2,\quad Y=\sqrt{t/Z_d}\,s_D+N,\qquad
 \Lambda_d(R)=1+\sum_{0\le j\le\lceil\log_2 R\rceil}
             (2^j/R)^{3d}(a_{2^j}/a_R)^8 ,
$$
其中 $N$ 是与其它数据独立的标准高斯。用 $J$ 在 $Y$ 的每点同时作直角旋转，保持 $V$ 不动。对 $0\le t\le t_0$ 有

$$
 \boxed{\quad
 I(Y:V)+I_J(Y,V)\le C_{t_0,c}
      \left(t T^{1-\delta}+t^4\Lambda_d(R)\right).
 \quad}                                                             \tag{1}
$$

当 $d=3$ 或 $\Delta<3/4$ 时 $\Lambda_d$ 一致有界。当 $d=2,\Delta=3/4$ 时对每个 $\epsilon>0$ 有 $\Lambda_d\le C_\epsilon R^\epsilon$。这些估计直接来自正则变化。故在最末情形，$t\le t_0\Lambda_2(R)^{-1/4}$ 仍给 $C_{t_0,c}T^{1-\delta}$ 的代价。该精度损失只来自四步卷积。

特别地，对[相距半周期的两道消边报告](../winding/read.md)，令 $x\le1$，$x\le t R/X_R$，$X_R$ 为全格自由态点积二点的盒和。则

$$
 \int_0^x\int_0^1\mathbb E\|C_{u,v}\|_{\rm HS}^2\,dv\,du
   + I_{J_1}(\mathcal Y_x,\mathcal U_1)
   \le C_{t_0}\left(t T^{1-\delta}+t^4\Lambda_2(R)\right).           \tag{2}
$$

这里积分的第二个上限是**一**。只须将第一道切口的两个相邻层作独立自旋观测再压成其和，使各层精度为 $2\beta_\chi x$。远端消边报告是完整角度加独立噪声的函数。用互信息的双精度公式和旋转下的数据处理即得。因而式 (2) 同时控制整个低精度条带，并非只控制双低精度的方形。

## 条件化后再对齐

只需证明给定远端真角 $V$ 的结论。以 $S=s_D$，令 $S'$ 给定 $V$ 后从同一条件自旋律独立抽取。对每一张固定角表均有

$$
 \log\mathbb E[e^{u S\cdot S'}\mid V]
       \le \tfrac12 u^2\operatorname{Tr} A_0^2
          +C\left(u Z_d T^{2\theta}
                        +(u Z_d)^4\Lambda_d(R)\right)                \tag{3}
$$

其中 $0\le u\le3 t_0/Z_d$，$A_0$ 是下节构造的确定矩阵。为处理混号背景，先将各给定角当作固定外端。左侧对 $u$ 求导得到两份柱在同点增边后的点积之和。由[任意实偏移的逐边比较 (1)](../../lee/phase/rayleigh.md#任意偏移的比较)，每条竖边的点积均值至多为所有外部角对齐时的读数，因为它自身的相位是零。零偏移的图包括同一批竖边。此步不要求混号场下的连通协方差比较。

随后逐点照[局部重叠展开](torus.md#局部重叠中的主项)。对每个 $i$ 选用半径 $r\asymp_{t_0,c}R$ 的完整小盒，不触及给定记录。二维时调整时间半长以使保留层离端面至少 $c'r$。令 $G_i$ 为该盒零场自由单分量核在盒内 $D$ 上的限制。利用[带离边权的磁化估计](posterior.md#两个周期切口)，只需 $2\Delta<2b<d$、$b<1$ 即有对应点积上界
$$
          C a_R^2 T^{2\theta}+2u(G_i^2)_{ii}+C u^3(G_i^4)_{ii}.
$$
这里可在小盒内再把全部外面固定到同一角，按增场单调性只增大原点积。几何级数的条件通过 $u r^d a_r^2$ 充分小保证。

## 平滑分块及四步卷积

为避免平面上的人工分界错误，改用平方和为一的非负光滑分割 $\varphi_k$。在按 $R$ 缩小的环面上取固定多个直径小于 $1/8$ 的坐标盒并平滑覆盖，归一化平方和后拉回。函数的格点 Lipschitz 常数至多 $C/R$。记 $G_\infty$ 为全格自由单分量核，定义

$$
 G(i,j)=\sum_k \varphi_k(i)\varphi_k(j)G_\infty(i-j),
                        \qquad A_0=G\otimes I_2 .
$$

每一项在自己的小坐标盒中取位移，故半正定。以最近周期位移记 $g_{ij}=G_\infty(i-j)$，并置 $l_{ij}=1+|i-j|_\infty$。则
$$
      0\le g_{ij}-G(i,j)\le C(l_{ij}/R)^2 g_{ij},
                \qquad \|G\|\le C Z_d .
$$
第一个差额来自 $1-\sum_k\varphi_k(i)\varphi_k(j)=\tfrac12\sum_k(\varphi_k(i)-\varphi_k(j))^2$。对 $a_l^2\le C a_R^2(R/l)^{2b}$ 取 $\Delta<b<1$ 且 $2b<d$。由于 $d+2-4b>0$，用 $G_i(i,j)\le g_{ij}$ 后按距离二进求和得
$$
             \sum_i (G_i^2)_{ii}\le\operatorname{Tr}G^2+C Z_d^2 .
$$

对每一条四步闭路，取最长边长度所在的二进档 $l$。最长边的核至多 $C a_l^2$，去掉该边后，其余各步按长度至多 $C l$ 求和各付 $C l^d a_l^2$。根有 $O(R^d)$ 个选择，最长边的位置只有四种。因此

$$
 \sum_{i,j,k,h\in D} g_{ij}g_{jk}g_{kh}g_{hi}
           \le C Z_d^4 \Lambda_d(R).
$$

此式同时控制 $\operatorname{Tr}G^4$ 和 $\sum_i (G_i^4)_{ii}$。在 (3) 的导数估计中代入并积分即可，其中 $u^2 Z_d^2$ 可并入 $C_{t_0}u Z_d$。

## 在真实外部律下扣除

记 $M_0=\mathbb E SS^{\mathsf T}$ 是**没有给定记录**的周期二阶矩。对相距至多 $R/8$ 的两点，在包含它们且有固定比例余量的普通盒中，先取自由图，再将外面固定同角。全格自由态和周期图的点积都夹在两个读数之间，这是增边及把外部全用无限强度接线的 Ginibre 比较。固定点积比自由点积至多多出两均值的乘积，所以

$$
      |(M_0)_{i\alpha,j\alpha}- g_{ij}|\le C a_R^2 T^{2\theta}
                                 \qquad(|i-j|_\infty\le R/8).
$$

对更远的两点，取两个不交小盒分别围住并将两盒外都固定到同一角，即有同量级的上界。由 $0\le G(i,j)\le g_{ij}$ 和行和，

$$
 \begin{aligned}
 \operatorname{Tr}(A_0^2-A_0 M_0)&\le C Z_d^2 T^{2\theta},\\
 \operatorname{Tr}(A_0^3 M_0)&\le C Z_d^4(\Lambda_d(R)+T^{2\theta}).
 \end{aligned}
$$

在给定 $V$ 的真实报告上用[后验双抽样 (2)](posterior.md#一般报告)，取 $U=\sqrt\lambda S$，$\lambda=t/Z_d$，$A=\lambda A_0$。其中的 $M$ 是给定 $V$ 的非中心二阶矩乘 $\lambda$，两条含 $M$ 的迹均为线性式，故先对 $V$ 积分就可用上式，绝无须对每张角表作下界。与 (3) 合并即有

$$
 \mathbb E D(\mathcal L(Y\mid V)\Vert\mathcal N(0,I+\lambda A_0))
       \le C_{t_0,c}(t T^{2\theta}+t^4\Lambda_d(R)).
$$

左边上控互信息。将[匹配高斯的旋转 Fisher 界](../pressure/rotation.md)逐张条件律应用再平均即可得到旋转部分，因为 $V$ 保持不动，且 $A_0$ 与共同旋转对易。这证明 (1)。

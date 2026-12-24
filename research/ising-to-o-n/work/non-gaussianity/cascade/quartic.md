# 单点四次势对磁四阶亏损的前两阶响应

**研究推导，待复核。** 在三分量和四分量上取负的块不变四次球谐势。磁四阶亏损对该势的一阶导数恰是负的[同图接触质量](../symmetric/shared.md#一处四荷给出确切接触质量)乘常数。二阶上界可以去掉两枚四荷完全自接的真空费用，只留两条和三条内线。四分量中，三线的费用只需为一个旋转不变量的导数支付。以下估计只在势强为零处使用，尚未获得一段势强上的控制。

## 图、势与亏损

取有限零场铁磁单位球面图，按两块 $A,B$ 分色，$N=d+e$，$d,e$ 为各块维数。三分量取 $d=1,e=2$，四分量取 $d=e=2$。令 $X,Y$ 是 $A,B$ 各一根轴，自旋不乘 $\sqrt2$。设 $f\ge0$，$M=\sum_i f_i s_i$，$\mathbb E M_X^2=1$。取
$$
 \begin{aligned}
   T&=|M|^2,\qquad U=|M_A|^2/d,\qquad V=|M_B|^2/e,\\
   G_{ij}&=\mathbb E X_i X_j,\qquad W_i=\mathbb E X_i M_X .
 \end{aligned}
$$
定义四次齐次多项式
$$
   J(v)=
    \begin{cases}
       |v_A|^4-\dfrac67|v_A|^2|v|^2+\dfrac3{35}|v|^4,& N=3,\\[3pt]
       (|v_A|^2-|v_B|^2)^2-\dfrac13 |v|^4,& N=4 .
    \end{cases}
$$
直接求 Laplace 即知 $J$ 无迹。取实数 $a_i$，写 $L=\sum_i a_i J(s_i)$，$\mathbb E_t$ 表按 $\exp(-tL)$ 倾斜后归一。设
$$
                     D(t)=\mathbb E_t U\,\mathbb E_t V-\mathbb E_t UV.
$$
任意实 $t$ 都有 $D(t)\ge0$。确实倾斜只给两块振幅加逐点因子，给定振幅后保留独立的角图，两磁平方的条件均值单调方向相反，见[振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)。整体正交不变时 $D(0)=1-\mathbb E M_X^4/3$。

## 结论

令 $z=s^1+\mathrm i s^2$ 取任意正交实轴，$z_f=\sum_i f_i z_i$。则
$$
 \boxed{\begin{aligned}
   -D'(0)&=c_N\sum_i a_i\mathbb E[z_i^4\bar z_f^{\,4}]
      =96c_N\int\sum_i a_i\,T_i^1 T_i^2\,d\Pi_2,
                  & c_3&=\tfrac1{140},\qquad c_4=\tfrac1{36},\\
   |D''(0)|&\le C_N\sum_{i,j}|a_i a_j|
                \left(G_{ij}^3 W_iW_j+G_{ij}^2 W_i^2W_j^2\right).
 \end{aligned}}                                                     \tag{1}
$$
$\Pi_2$ 与实际时间 $T_i^a$ 用[两条普通桥的单位](../symmetric/shared.md#一处四荷给出确切接触质量)，指定外端配对，只除一次真空配分。

四分量还有
$$
 \begin{aligned}
   D(t)&=\frac{(\mathbb E_t T)^2}{16}
                   -\frac{\mathbb E_t T^2}{24}
                      +\frac{\mathbb E_t J(M)}{16},\\
   D''(0)&=-\operatorname{Cov}\left(\frac{T^2}{24}-\frac T2,L^2\right)
                    +\frac1{16}\mathbb E[J(M)L^2],\\
   |\mathbb E[J(M)L^2]|&\le C\sum_{i,j}|a_i a_j|G_{ij}^2 W_i^2 W_j^2 .
 \end{aligned}                                                      \tag{2}
$$
当 $a_i\ge0$ 时，末式绝对值内的量非负。这是保留了二阶中的全部四次谐波部分。

## 一阶导数

因为 $\mathbb E L=\mathbb E UL=\mathbb E VL=0$，求导得
$$
       D'(0)=\mathbb E[UVL],\qquad
       D''(0)=-\operatorname{Cov}((U-1)(V-1),L^2).
$$
上述零值也可先给定一枚 $s_i$，磁二阶矩是单位矩阵与 $s_i s_i^{\mathsf T}$ 的线性组合，随后用球谐正交。给定 $s_i$ 后，磁四阶张量是 $s_i^{\otimes4}$ 的一个固定系数倍加含单位矩阵的项，由保持 $s_i$ 的全体正交变换得到。于是 $UV$ 的四次球谐分量是该固定系数乘 $-J(s_i)/2$ 或 $-J(s_i)/16$，分别对应三、四分量。固定系数由 $\mathbb E[z_i^4\bar z_f^{\,4}]/\mathbb E|z_i|^8$ 给出。对均匀单位方向 $\Omega$，
$$
      \frac{\mathbb E J(\Omega)^2}{\mathbb E|\Omega_1+\mathrm i\Omega_2|^8}
           =\begin{cases}1/70,&N=3,\\4/9,&N=4.\end{cases}
$$
这可按 $|\Omega_A|^2\sim\operatorname{Beta}(d/2,e/2)$ 和 $|\Omega_1+\mathrm i\Omega_2|^2\sim\operatorname{Beta}(1,(N-2)/2)$ 积分。一阶式随即由所引同图接触公式得到。

## 去掉完全自接项

令 $P$ 为 $M$ 的任一坐标单项式，次数 $2r$ 取二或四。将
$$
                         \mathbb E[P J(s_i)J(s_j)]
$$
作[实配对展开](../../large-charge/universalwire.md#拆点的积分规则)，把 $i,j,M$ 的外腿分别看成三组，位置重合也不合并组。四次无迹保证各四腿组内部不能自接。两组必各有同数 $\ell$ 条线到 $M$，另有 $4-\ell$ 条线从 $i$ 到 $j$，$M$ 组自接 $r-\ell$ 对。记 $B_\ell^{(r)}(i,j)$ 为该类配对的总质量，保留每条 $M$ 腿的位置系数 $f$，除以真空配分，外腿颜色收缩一律改为一。内圈权照旧。于是固定颜色张量的每类贡献绝对值至多为 $C_N B_\ell^{(r)}(i,j)$。

用 $P_0$ 表将 $P$ 的实参 $M$ 按整体旋转平均，故 $P_0$ 是 $T^r$ 的常数倍。若 $\ell=0$，全部 $M$ 腿成对自接，旋转 $P$ 完全不改变该项收缩。因此
$$
 \left|\operatorname{Cov}(P-P_0,J(s_i)J(s_j))\right|
                 \le C_N\sum_{\ell=1}^r B_\ell^{(r)}(i,j).
$$
再看 $P_0$。令 $H=z_i^4\bar z_j^4$，则
$$
 \operatorname{Cov}(T^r,J(s_i)J(s_j))
      =\frac{\mathbb E J(\Omega)^2}{\mathbb E|\Omega_1+\mathrm i\Omega_2|^8}
                       \operatorname{Cov}(T^r,H).
$$
这是因为把 $T^r$ 的单位矩阵都接起来后，两端无迹张量的非零收缩必为四对全互接，故比值只须在同一均匀单位方向上计算。

选 $z$ 的平面含 $X$，以 $Z$ 表平面外的一根实轴。与[平面和第三色的相反符号](../symmetric/initial.md#平面和第三色的相反符号)同理，
$$
      \operatorname{Cov}(M_X^{2r},H)\ge0,\qquad
      \operatorname{Cov}(M_Z^{2r},H)\le0.
$$
具体地，条件于该平面的全部平方振幅，$H$ 可取实部，因为角反射消去虚部。$M_X^{2r}$ 在平面角上是非负系数余弦字符之和，$\Re H$ 也是。由角图 Ginibre，两者条件协方差非负，条件均值皆递增。余块维数一或二，$M_Z^{2r}$ 的条件均值递减，且与 $H$ 条件独立。平面振幅的 FKG 即给两式。

取 $b_r=\mathbb E T^r/\mathbb E M_Z^{2r}$，即 $b_1=N$、$b_2=N(N+2)/3$。于是
$$
 \begin{aligned}
 |\operatorname{Cov}(T^r,H)|
   &\le |\mathbb E[(T^r-b_r M_Z^{2r})H]|
            + b_r\mathbb E[(M_X^{2r}-M_Z^{2r})H]\\
   &\le C_N\sum_{\ell=1}^r B_\ell^{(r)}(i,j).
 \end{aligned}
$$
第二步用两处括号在旋转平均下都为零，故 $\ell=0$ 均已消失。这里不能直接按相连性在配对展开中删掉 $\ell=0$，因为共用的球面分母使其权重未必分解为两个真空均值之积。

## 三组外腿的计价

取 $v=e_1+\mathrm i a,\ w=e_1+\mathrm i b$，其中 $a,b$ 是垂直于 $e_1$ 的实单位向量，可令 $p=v\cdot w$ 在 $[0,2]$ 内自由选取。对正实数 $\alpha,\beta,\gamma$，令
$$
       F=\alpha v\cdot s_i+\beta w\cdot s_j+\gamma M_1 .
$$
按[球面锥管的矩界](../symmetric/exponential.md#给每种访问次序自己的边权)，若
$$
      \mathbb E F^2=2\alpha\beta p G_{ij}
                         +2\gamma(\alpha W_i+\beta W_j)+\gamma^2\le7,
$$
则 $\mathbb E F^{8+2r}\le C_N$。所有配对收缩均非负，抽出三组次数为 $4,4,2r$ 的项可得
$$
        \alpha^4\beta^4\gamma^{2r}p^{4-\ell}
                           B_\ell^{(r)}(i,j)\le C_N .
$$
写 $G=G_{ij}$、$u=W_iW_j$。先设 $G,u>0$。

* 若 $u\le G$，取 $\alpha W_i=\beta W_j=\gamma=1,\ p=u/G$，则 $B_\ell^{(r)}(i,j)\le C_N G^{4-\ell}u^\ell$。
* 若 $u>G$，取 $\alpha W_i=\beta W_j=1/\gamma=\sqrt{u/G},\ p=1$，则 $B_\ell^{(r)}(i,j)\le C_N G^{4-r}u^r$。

零值情形可由小正边权及正窗逼近。合并上节即得 (1)。

在四分量，势保持块交换对称。代入 $UV=T^2/24-J(M)/16$ 得 (2) 前两式。$\mathbb E[J(M)J(s_i)J(s_j)]$ 中三组皆无迹，只余 $\ell=2$，故得 (2) 末式。三组对称张量的收缩仅有一种，正负号与单点均匀球面下 $\mathbb E J(\Omega)^3=16/945$ 相同，因为单点下保留的每一配对均取这一收缩且权重为正。这也给出所述非负性。

## 三维代价与所需区间

取[普通磁纪录的设定](../symmetric/exponential.md#设定和结论)，三维最近邻周期磁化率端点 $\beta_*$，先取热力学极限。设 $g=g_R$，$n=R^3$，在 $Q_{CR}$ 内取 $|a_i|\le1$、$W_i\lesssim\sqrt g$，其余 $a_i=0$。则
$$
 \begin{aligned}
  \sum_{i,j}|a_i a_j|G_{ij}^2 W_i^2W_j^2
        &\lesssim n^2 g^4,\\
  \sum_{i,j}|a_i a_j|G_{ij}^3 W_iW_j
        &\lesssim n g\log(2R).
 \end{aligned}
$$
首式用 $g_l\lesssim g(R/l)^\rho$、$\rho<3/2$ 对平方求和，次式用红外界 $G_{ij}\lesssim(1+|i-j|)^{-1}$。例如 $b_R\asymp g_R\asymp R^{-1}$ 时按 $Y_R=nb_R^2$ 为除数，$t\mapsto D(t/Y_R)$ 在零处的二阶界为 $O(\log R)$，(2) 中四次谐波部分则为 $O(1)$。

真正的剂量还须看一阶系数。写 $A_R=-D'(0)>0$，则 $D(0)>0$，取 $t=2D(0)/A_R$，Taylor 公式及 $D(t)\ge0$ 给
$$
       \sup_{0<s<2D(0)/A_R} D''(s)
                      \ge \frac{A_R^2}{2D(0)} .
$$
因而若 W 使 $D(0)\to0$，须在该区间产生相对于 $A_R^2$ 的无界正曲率。若四荷振幅相对于 $Y_R$ 趋零，也应以 $A_R$ 为除数重选剂量。零处的二阶界未涵盖这一段，且三线项还缺损失控制。

# 同一张带场角图保留任意时间切口

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)和[该温度的周期热力学极限](../../continuity/sphere.md)，先热力学再格距。假设 W，沿[宽二荷纪录及磁链共同子列](../tensor/apply.md#结论)，$3/2<\rho<2$。允许磁谱总质量无穷、纯二次场有不可积接触。

## 结论

[任意已走时间的切口 (1)](cut.md#结论)和[任意停时的可见续路 (1)、(5)](visible.md#结论)都成立。特别地，取非负光滑紧支起窗 $w$，光滑紧支实窗 $h,\phi,\psi$，可相互重叠。按[切口](cut.md#结论)的单位，$I_s$ 为真实位置除以 $R$，时间除以 $m_R=R^3 b_R$，$\mu_{w,h}$ 为普通桥，$p_h=G*h$。令 $|J_s|\le1$ 只读至 $s$ 的全部步列和实际时间，允许独立辅助随机数，不能预读剩余停留或真实终点。则
$$
 \boxed{\begin{split}
    &\int d\mu_{w,h}\int_{0<s<u<T}\!
                      \phi(I_s)J_s\psi(I_u)\,ds\,du\\
    &\qquad=\alpha\int d\mu_{w,\psi p_h}
                              \int_0^T \phi(I_s)J_s\,ds+o(1).
 \end{split}}                                                        \tag{1}
$$
误差对所有这些 $J$ 一致。由线性只须证 $h\ge w$，$\phi,\psi\ge0$。取三根互异坐标 $X,Y,Z$ 各乘 $\sqrt2$。磁窗含 $1/(R^3\sqrt{g_R})$，单点不含。用场 $\lambda Y(h)$，先固定 $\lambda>0$，整图归一后期望为 $\mathbb E_\lambda$。

## 两处用同一平面

给定 $|X|$ 和三色以外的全部坐标。$X$ 的符号为无场铁磁 Ising，独立于 $Y,Z$ 的带场 XY，后者的平方半径为 $a=(Y^2+Z^2)/2$。写 $K_{ij}\ge0$ 为 $X_iX_j$ 的条件均值，帽号表给定这些资料后的角平均。置
$$
        v_j(a)=\lambda^{-1}\widehat{\mathbb E}_{a,\lambda}Y_j
               =\widehat{\mathbb E}_{a,\lambda} Z_j Z(h) .
$$
后一式由全局旋转。对任一 $0\le b\le a$ 有 $0\le v_j(b)\le v_j(a)$，因半径因子、边强和场强都随半径增加，余弦 Ginibre 适用于把场看成连接一个公共辅助点的边。

在角图上从 $w$ 向 $i$ 读一条带场横向真桥 $\mu^{a,\lambda}_{w,i}$，两端为 $Z$，质量 $\widehat{\mathbb E}_{a,\lambda} Z(w)Z_i$。场在余图读，末点保留真实停留。记这条桥用掉的逐点实际时间为 $L$，总时间除以 $m_R$ 记 $s$。定义
$$
 \begin{aligned}
       A_i(J)&=\int J_s\,d\mu^{a,\lambda}_{w,i},
       & U_J&=\frac1{m_R}\sum_i \phi(i/R)X_i A_i(J),\\
       P_\psi&=\frac1{m_R}\sum_j \psi(j/R)X_j v_j(a),
       & W_\psi&=P_\psi-\alpha X(\psi p_h).
 \end{aligned}
$$
有 $|A_i(J)|\le A_i(1)\le v_i(a)$，由 $w\le h$ 和横向二点的正性。因此
$$
                  \mathbb E_\lambda |U_J|^2
                           \le \mathbb E_\lambda P_\phi^2 .          \tag{2}
$$
逐项展开，用给定资料后的 $K_{ij}\ge0$ 即可。

## 逐路差和双角上界

在固定的整图格点 $i,j$ 上写
$$
 \begin{aligned}
     C_{ij}&=\mathbb E_\lambda K_{ij} v_i(a)v_j(a),\\
     B_{ij}&=\mathbb E_\lambda X_iX_j Z_i Z_j,\\
     D_{ij}&=\lambda^{-2}\mathbb E_\lambda
                              X_iX_j(Y_iY_j-Z_iZ_j)\\
           &=\lambda^{-1}\mathbb E_\lambda X_iX_j Z_i Z(h)Y_j
             =\mathbb E_\lambda K_{ij}
                          \int v_j(a-L)\,d\mu^{a,\lambda}_{h,i}.
 \end{aligned}                                                       \tag{3}
$$
前一个等号用 $Y,Z$ 旋转对 $Z_iY_j$ 和场的导数。后一个用两根 $Z$ 腿必互接，余下的 $Y$ 腿与场在扣过时间的角图上读。于是
$$
 \boxed{\qquad
       0\le D_{ij}\le C_{ij}
          \le\sqrt{D_{ij}(D_{ij}+2B_{ij}/\lambda^2)}
          \le D_{ij}+\lambda^{-1}\sqrt{2D_{ij} B_{ij}} .
            \qquad}                                                \tag{4}
$$
下界由余图单调性逐路给出。上界在固定的角图上将实场视为到共同点 $o$ 的边，取 $z=(Y+\mathrm iZ)/\sqrt2$、$z_o$ 模一。用[双角 Gram 比较](../reconnect/cluster.md#固定半径的两窗双角比较)于两枚荷表 $i-o,j-o$，保留各点半径因子，得到
$$
    \lambda^2 v_i(a)v_j(a)\le
      \sqrt{\widehat{\mathbb E}_{a,\lambda}(Y_iY_j-Z_iZ_j)
                  \ \widehat{\mathbb E}_{a,\lambda}(Y_iY_j+Z_iZ_j)} .
$$
这是因为两份单荷期望乘积为左边的一半，同号、反号角矩分别为根内两项的一半。乘 $K_{ij}$ 取期望再用 Cauchy 即得 (4)。$B_{ij}$ 非负可给出各轴绝对值后平均 $X,Z$ 的符号。以上均允许 $i=j$。

对于任一核 $M$，记 $M(\phi,\psi)=m_R^{-2}\sum_{ij}\phi(i/R)\psi(j/R)M_{ij}$。用 $\mu^\lambda_{w,h}$ 表带场的整图普通桥，和[实场切口](cut.md#固定实场下的读法)一样，换终窗时仍保留原场。由[两块共同测度](../traceaxis/color.md#一份公共的底层测度)及同点拼接，
$$
 \begin{aligned}
   &\int d\mu^\lambda_{w,h}\int_{0<s<u<T}\phi(I_s)J_s\psi(I_u)\,ds\,du\\
   &\quad=\frac1{m_R^2}\sum_{ij}\phi(i/R)\psi(j/R)
               \mathbb E_\lambda K_{ij}
                     \int J_s v_j(a-L)\,d\mu^{a,\lambda}_{w,i},\\
   &\int d\mu^\lambda_{w,\psi p_h}\int_0^T\phi(I_s)J_s\,ds
                 =\mathbb E_\lambda U_J X(\psi p_h) .               \tag{5}
 \end{aligned}
$$
确实前段为角图上的 $Z$ 桥，中段是另一块的 $X$ 桥，末段在扣去前段时间的角图上由 $Y_j$ 接到一枚场腿。挑出场腿的重数与阶乘差相消，因子 $\lambda$ 被 $v_j$ 的分母消去。其余场在最后的余表上读。两刀在同一处甚至同一次停留中也按有序时间积分，如[实场切口 (3)](cut.md#固定实场下的读法)。特别取 $w=h,J=1$，第一式就是 $D(\phi,\psi)$。

把 (5) 第一式的 $v_j(a-L)$ 换成 $v_j(a)$ 即得 $\mathbb E_\lambda U_J P_\psi$。由于损失逐路非负，误差绝对值至多是把 $J$ 换成一并把 $w$ 放大到 $h$ 所付的同一损失，即 $(C-D)(\phi,\psi)$。这不需要 $A_i(J)$ 随半径单调。

## 对角处只付几何平均

在任一固定紧盒内有
$$
           \sup_{\lambda>0}\limsup_R
                  \frac1{m_R^2}\sum_{i,j}\sqrt{D_{ij}B_{ij}}<\infty .
                                                                      \tag{6}
$$
这里两个位置都在定标紧盒内。说明极限顺序。取 $r$ 二进，$R^{-1}\lesssim r\lesssim1$，只计 $1\vee|i-j|_\infty\asymp rR$，最末一档计入同点。对任一足够大的整数 $n$，该档的两份质量满足
$$
 \begin{aligned}
      m_R^{-2}\sum B_{ij}&\lesssim_\lambda r^{3-2\rho},\\
      m_R^{-2}\sum D_{ij}&\lesssim_{\lambda,n} r^{3-\rho-3/n}.
 \end{aligned}                                                       \tag{7}
$$
第一行把 $X,Z$ 旋转四十五度，将 $X_iZ_i$ 写成横向两个平方之差的一半。按[实场分离上界 (2)](../offdiagonal/window.md#结论)及纪录，每枚标记付 $O_\lambda(r^{-\rho}b_R)$。同点直接用有界自旋及 $R^\rho b_R\gtrsim1$。

第二行用 (5) 的真实两次时间，小胞边长取 $r$。在第一次选点后，第二点所在的可能小胞有常数个。故只须对 $\mu^\lambda_{h,h}$ 积分紧盒内总时间乘最大胞时间。由[实际时间高矩 (2)、(5)](../offdiagonal/separate.md#真实时间的高阶界)，最大胞时间的 $n$ 阶矩至多 $C_{\lambda,n}r^{n(3-\rho)-3}$。这里取该文固定场下从格点底层开始的递推，常数可依赖 $\lambda$，紧盒总时间有全部固定高矩。故 Hölder 给出 (7)。尺度超过一时有限档按一处理。

对每个固定的 $r>0$，两行在 $\limsup_R$ 后的常数可取为与 $\lambda$ 无关。第一行由[分离实场极限](../offdiagonal/window.md#实场与格距极限)的纯横向词同零场，再用零场的 (7)。第二行由[磁场在末图集中 (1)](../saturation/center.md#结论)将真实桥换成零场，误差用总时间的四次矩。第一行取固定壳可以先用有限个互离的长方体直积逼近，边界用固定 $\lambda,r$ 的有界密度。

在每档用 Cauchy 合计。所得幂次为 $(6-3\rho-3/n)/2>0$。先固定 $\lambda$ 用 (7) 控制底部任意多档，逐档取格距上极限后按不含 $\lambda$ 的常数求和。这就给出 (6)。尤其
$$
          \limsup_R (C-D)(\phi,\psi)\lesssim \lambda^{-1}.         \tag{8}
$$

## 撤场

记 $Q_\psi=G(\psi p_h,\psi p_h)$。对固定 $\lambda$，
$$
 \begin{aligned}
         D(\psi,\psi)&\longrightarrow\alpha^2 Q_\psi,\\
    \mathbb E_\lambda P_\psi X(\psi p_h)&\longrightarrow\alpha Q_\psi,
        &\mathbb E_\lambda X(\psi p_h)^2&\longrightarrow Q_\psi .
 \end{aligned}
$$
第一项是 $h,h$ 桥上 $\psi$ 时间平方的一半。第二项先把 $v_i$ 还原为 $Y_i/\lambda$，是 $\psi p_h,h$ 桥上的一次 $\psi$ 时间。第三项是 $\psi p_h,\psi p_h$ 桥的质量。因此都由末图磁场集中和[零场占用 (1)](../saturation/zero.md#宽纪录)得到。

由 $\mathbb E_\lambda P_\psi^2=C(\psi,\psi)$ 与 (8)，有
$$
     \limsup_R\mathbb E_\lambda |W_\psi|^2\lesssim\lambda^{-1},
           \qquad
     \limsup_R\mathbb E_\lambda |U_J|^2\lesssim 1+\lambda^{-1} ,
$$
后式用 (2)。据 (5)、(8) 和 Cauchy，(1) 的两项在带场下之差绝对值的上极限为 $O(\lambda^{-1/2})$，$\lambda\ge1$。对每个固定 $\lambda$ 仍用末图磁场集中撤场，最坏的附加因子只需紧盒内的时间平方，故对 $J$ 一致。再送 $\lambda\to\infty$ 即得 (1)。

[可见续路](visible.md)自任意阶次序起只用 (1)、[可见坐标](../onset/visible.md#取限与结论)、紧区时间高矩及六面触面上界，全部适用于这里的宽纪录。因而该文的停时条件律及真实起终端的短时紧性一并得到。

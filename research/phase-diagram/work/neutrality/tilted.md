# 逐轴开路加权下的径向转动

**研究推导，待复核。** 对[两平面的边能量](../fieldpower/perspective.md)取另一组转动。固定两轴之一的符号开路时，任意垂直于该轴的真转动仍不改变加权律。由此得到四个带不同核的可逆式。

## 开路与半径

有限连通铁磁零场 $O(4)$ 图，取不同点 $x,y$。固定内部正交基，坐标记作 $a,b,c,d$，令
$$
 z=a+\mathrm i c,\qquad w=b+\mathrm i d,\qquad r_i=|z_i|^2 .
$$
沿用[两端旋转](window.md#记号)的 $G,H,X=G_{xy},Y=H_{xy},E$，其中尖括号读给定 $r$ 后两张独立角图，$E$ 使用半径密度 $\lambda$，所有概率均先归一。用 $m,q,q_3$ 表示原球面模型两点的一、二、三次归一球谐。

在第一张角图内设
$$
      \widetilde G_{ij}
           =\frac{4\langle a_xa_y c_i c_j\rangle}{X},\qquad
      D=G-\widetilde G .
$$
在第二张角图内同理定义 $\widetilde H_{ij}=4\langle b_x b_y d_i d_j\rangle/Y,\ D'=H-\widetilde H$。在开立方体内 $X,Y>0$。

$\widetilde G$ 是先按第一角图实配对中的 $a_xa_y$ 开路律扣去整条路所占的平方半径，再取剩余二点 $G$ 的平均。确实 $c_i,c_j$ 必须彼此相连，剥离另一条路后按[访问时间](../doubling/occupancy.md#删去不触根的路)积分即得。包括开路到过 $i,j$ 的情况，这两个端点在剩余图中也使用新半径。因此 $\widetilde G$ 半正定，且 $0\le\widetilde G_{ij}\le G_{ij}$。另有逐项界
$$
 \boxed{\quad
   0\le 2X D_{ij}
     \le \langle z_x z_y\bar z_i\bar z_j\rangle
     \le G_{xi}G_{yj}+G_{xj}G_{yi}.
       \quad}                                                        \tag{1}
$$
$i=j$ 时中间取等。第一步也可直接用[能量比较 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)，其记号中的 $4D_{xy|ij}$ 在乘回半径后恰为 $X D_{ij}$，能量协方差非负，对角时为零。最后一步的中间读数等于
$$
        4\langle a_x a_i c_y c_j\rangle
                   +4\langle a_x a_j c_y c_i\rangle
$$
因为两组同号标签各只能接到异号。再对两项各用一次正交坐标的负相关，即上面同一能量比较中的 $D_{xi|yj},D_{xj|yi}\ge0$。这些式子对重合的标签也成立。第二平面有对称的全部陈述。

## 四个可逆式

下标 $e,f=0,1$，记 $G^0=G,G^1=\widetilde G,H^0=H,H^1=\widetilde H$，定义
$$
 \begin{aligned}
    P_{ef}&=X^eY^f,\qquad K^{ef}_{ij}=G^e_{ij}H^f_{ij},\\
    \mathcal L_{ef} F
      &=\sum_{ij}K^{ef}_{ij}\partial_{ij}F
                +\sum_i (H^f_{ii}-G^e_{ii})\partial_i F .
 \end{aligned}
$$
对任意实光滑表函数 $F,B$ 有
$$
 \boxed{\qquad E[P_{ef} B\mathcal L_{ef} F]
          =-E[P_{ef}\nabla B^{\mathsf T} K^{ef}\nabla F] .
              \qquad}                                               \tag{2}
$$
确实在原球面律乘 $(2a_xa_y)^e(2b_xb_y)^f$，对 $c,d$ 的全局转动不变。给定全部 $a,b$ 的绝对值和 $c,d$ 后，余下是两个独立铁磁 Ising 符号图，所以对不读 $a,b$ 符号的测试该权可换成非负的条件期望。给定 $r$ 后，权的均值为 $P_{ef}$。转动生成元 $J$ 满足 $Jc_i=d_i,\ Jd_i=-c_i$，从而
$$
           J r_i=2c_i d_i,\qquad J^2r_i=2(d_i^2-c_i^2).
$$
乘上所选权，对 $B J^2F$ 在整图积分一次分部，再给定 $r$ 用两张角图独立性。两个坐标矩各给相应核的一半，因子二与四正好消去，得到 (2)。

例如 $F=\log(X+\eta)$，$\eta>0$，有
$$
 \begin{aligned}
  E\left[\frac{\nabla X^{\mathsf T}(G\odot H)\nabla X}{X+\eta}\right]
       &= E[X(\mathcal L_{10}-\mathcal L_{00})F]\\
       &=E X\left[\sum_i D_{ii}\partial_i F
                    -\sum_{ij}D_{ij}H_{ij}\partial_{ij}F\right],
 \end{aligned}                                                       \tag{3}
$$
其中 $\odot$ 为逐项乘积，$E X[\cdots]$ 表示整个乘积的平均。此式左边可单调送 $\eta\downarrow0$。右端的一阶项由 (1) 只读两枚同号标签，二阶项仍缺合适上界。

(2) 在开立方体内还给逐点等式，对每个 $i$，
$$
        \sum_j\partial_j(\lambda P_{ef}K^{ef}_{ij})
             =\lambda P_{ef}(H^f_{ii}-G^e_{ii}) .
$$
在 $e=f=1$ 的式子减去另两份单次加权式各乘缺少的一个因子，再补未加权式乘 $XY$，漂移项全部消去。于是按行取散度有
$$
   \boxed{\quad
     \operatorname{div}\big(\lambda XY(D\odot D')\big)
       =\lambda\big[Y(G\odot D')\nabla X
                          +X(D\odot H)\nabla Y\big].
          \quad}                                                     \tag{4}
$$
没有对 $D,D'$ 声明矩阵序。

## 同一份首轴记录中的平面

只保留 $a$ 轴的一个权，并在给定 $|a|$ 及全部垂直分量后先积掉 $a$ 符号，所得非负权除以 $m/2$ 后记新律为 $\nu_a$。它不指定 $a^\perp$ 中的基。对每一个包含 $a$ 的平面，该平面的平方半径边缘相对普通律有密度 $2X/m$。对垂直于 $a$ 的平面则为 $2Y/m$，$X$ 表该平面的读数，$Y$ 表正交平面的读数。

因此当 $q\lesssim m^4,\ q_3\lesssim m^9$，在 $\nu_a$ 下任取 $a^\perp$ 内固定单位方向 $c$，以 $a,c$ 为第一平面，均有
$$
   \begin{aligned}
    \nu_a(X<\delta m)&\le2\delta,\qquad
    \nu_a(X>B m)\lesssim B^{-3},\\
    \nu_a(X\ge\delta m,\ Y>B m^5)&\lesssim\delta^{-3} B^{-1}.
   \end{aligned}
$$
后两项来自 $EX^4\le q/3$ 和[三次荷界](../fieldpower/switch.md#三枚荷把系数提高到六)的 $E X^4 Y\le q_3/12$。这些界可以在同一份真实自旋记录上对固定有限组平面合用，也可对 $c$ 的均匀面积积分。对既不含 $a$ 又不与之垂直的平面，这里没有得到上述密度。

# 两处二腿接点之间恰有一条指定边

**研究推导，待复核。** 取有限零场铁磁球面图，$N=3,4$，可用确定的非等平方半径。记 $z=s^1+\mathrm i s^2$，含实际半径。所有标签是非负磁窗，包括乘任意正系数的真点。用
$$
 \begin{gathered}
   G(x,y)=\langle z_x\bar z_y\rangle,\qquad
   H_x(P,Q)=\langle z_x^2\bar z_P\bar z_Q\rangle,\\
   K=\langle z_x^2\bar z_y^2\rangle,\qquad
   J(P,Q)=\langle z_x^2\bar z_y^2\bar z_P z_Q\rangle .
 \end{gathered}
$$
给 $x,y,P,Q$ 四个编号，及 $F_x,F_y$ 两枚辅助窗。考虑指定三条普通桥
$$
                     (x,P),\quad (x,y),\quad (y,Q)
$$
的共表质量 $M(P,Q)$，各桥按[实际时间](../traceaxis/active.md#普通链的绝对时间)给出。我们希望只付上述三条边各自的费用。把它们放入 $J(P,Q)$ 以后，另有 $x,y$ 之间两条边且 $P,Q$ 直接相连的项。在 $P,Q$ 靠得特别近时，需要把这项分开。

## 假设与结论

各不同编号间给数 $L_{ij}\ge1$，对称，满足
$$
                 L_{ij}\ge \min(L_{ik},L_{kj}) .
$$
涉及辅助窗的各数为一。令 $L=L_{xy}$。设有 $c_x,c_y>0$，在 $x,y,P,Q,F_x,F_y$ 中任两不同编号有 $G(i,j)\lesssim L_{ij}$，且
$$
 \begin{gathered}
        G(x,F_x),G(y,F_y)\gtrsim1,\qquad
         G(x,F_y)G(y,F_x)\le\tfrac12 G(x,F_x)G(y,F_y),\\
        H_x(F_x,i)\lesssim c_x L_{xi}\quad (i\ne x),\qquad
        H_y(F_y,i)\lesssim c_y L_{yi}\quad (i\ne y),\\
             K+J(F_x,F_y)\lesssim c_x c_y L .
 \end{gathered}                                                     \tag{1}
$$
第二行含两次同一辅助窗。则
$$
                \boxed{\qquad
     M(P,Q)\lesssim c_x c_y L\, L_{xP}L_{yQ}.
                        \qquad}                                    \tag{2}
$$
所有隐常数只依赖初始比较常数。不用 $G(x,y)$ 下界，不用 $G(P,P),G(Q,Q)$ 上界。

## 先作两次换端

由[一访三角 (3)](../traceaxis/active.md#换端时的两项)，
$$
                    H_x(i,j)\lesssim c_x L_{xi} L_{xj}
                       \quad(i,j\ne x),
                                                                    \tag{3}
$$
允许 $i=j$。$y$ 同理。[两个净一荷的换端 (5)](../larger/axial.md#两个净一荷同时换端)给
$$
  J(P,Q)\lesssim J(F_x,Q)G(x,P)+H_y(x,Q)H_x(P,F_x)
          +K\,[G(x,P)G(Q,F_x)+G(P,Q)] .
$$
最后一项已用普通配对上界。先交换两端代 $P=F_x$ 换掉 $Q$，得到 $J(F_x,Q)\lesssim c_xc_y L L_{yQ}$，再代回得
$$
     M(P,Q)\le J(P,Q)
               \lesssim c_x c_y L (L_{xP}L_{yQ}+ L_{PQ}) .          \tag{4}
$$
故只剩 $L_{PQ}>L_{xP}L_{yQ}$。这时
$$
    L_{xP}=L_{xQ}=a,\qquad L_{yP}=L_{yQ}=b .
$$
交换 $x,P$ 与 $y,Q$ 两组不影响问题，可以假定 $a\ge b$。

## 把两个外点给同一个零方向

令
$$
 \begin{gathered}
       A=z_x,\quad B=\bar z_y,\quad
       U_i=s_i^1+\mathrm i s_i^3,\qquad
       r=1+G(x,P+Q)+G(y,P+Q),\\
       D=P+Q+\lambda (1+G(y,P+Q)) F_x,\qquad F=F_y .
 \end{gathered}
$$
$\lambda$ 取充分大的固定数。按[四标签行列式 (1)](../newton/minor.md#三个分组的真腿-gram-阵)及 (1) 的对角优势，
$$
  M_0=\langle A B U_D U_F\rangle
       =\tfrac14\langle z_x z_y\bar z_D\bar z_F\rangle
       \gtrsim r .
$$
这里内积按 $z,\bar z$ 的收缩为一读取。事实上 $U$ 互不相接，连接 $A,B$ 时内积均为 $1/2$。行列式中的 $G(x,P+Q)G(y,F)$ 至少为 $G(x,P+Q)$ 的固定倍，负项 $G(y,P+Q)G(x,F)$ 由辅助项支付。

沿用 $r$。记 $G(x,D)\lesssim r,\ G(y,D)\lesssim\min(b,r)$，且 $G(D,F_x),G(D,F)\lesssim b,\ r\lesssim a$。有
$$
  \begin{array}{lll}
          H_x(y,D)\lesssim c_x L a,&
          H_x(D,F)\lesssim c_x a,&
          H_x(D,D)\lesssim c_x a r,\\
          H_y(x,D)\lesssim c_y L b,&
          H_y(D,F)\lesssim c_y b,&
          H_y(D,D)\lesssim c_y b r .
  \end{array}                                                       \tag{5}
$$
前两列由 (3)，末列用 $H_x(D,D)\lesssim G(x,D)H_x(D,F_x)$ 及 $y$ 的同式。再由 (4) 证明中保留的 $J(P,F_y)$ 上界及线性，
$$
                         J(D,F)\lesssim c_x c_y L a .
$$

以 $H=A B U_D U_F$ 为背景，四个可变位置为添 $A$，添 $B$，添 $U_D$ 和删 $U_F$，分别记 $1,2,3,4$。$m_S$ 表照 $S$ 中的指定动作完成以后的矩。由[四标签平方根](../blocktilt/diamond.md#四个标签的平方根)，
$$
     M_0 m_{1234}\le3(m_{12}m_{34}+m_{13}m_{24}+m_{14}m_{23}).
$$
具体多项式为
$\langle A B U_D(1+t_1 A)(1+t_2 B)(1+t_3 U_D)(U_F+t_4)\rangle$，
按一次截断及反演在右半平面稳定，偶次系数非负，故该处的互补二次项证明适用。逐项有
$$
 \begin{array}{rlrl}
       m_{12}&\lesssim J(D,F)+J(F,D),&
           m_{34}&\lesssim G(x,D)G(y,D),\\
       m_{14}&\lesssim H_x(y,D),&
           m_{24}&\lesssim H_y(x,D),\\
       m_{13}&\lesssim H_x(D,D)G(y,F)+H_x(D,F)G(y,D),\\
       m_{23}&\lesssim H_y(D,D)G(x,F)+H_y(D,F)G(x,D).
 \end{array}
$$
首行左侧只含一条 $xy$ 直连和两条外臂，$J(F,D)\lesssim c_x c_y L b$ 也由 (4) 的证明。末两行因三枚 $U$ 全部向外，放大到同平面同号，抽去单枚 $B$ 或 $A$ 的伙伴，按[共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)即可。这些步骤不将 $D$ 的自配带入。

代入 (5) 给 $M_0 m_{1234}\lesssim c_x c_y L a b r$。最后
$$
                   M(P,Q)\lesssim m_{1234}
                          =\langle A^2 B^2 U_D^2\rangle
$$
由保留所需配对即得。除掉 $M_0$ 证明 (2)。

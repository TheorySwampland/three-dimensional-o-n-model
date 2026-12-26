# 两条普通桥在根各切一次后保留四个前缀

**研究推导，待复核。** 取三维最近邻临界自由 XY，$\beta_\chi$。以下是[普通臂的环带换元](../axis/annulus.md#用一个普通背景把两个出口分开)在两对内点时间标记上的版本。只用一枚外加偶极。$R=2^j,\ j\in\mathcal E$ 取[非高斯联合纪录](slope.md)，$1\le L\ll R$，$x,y\in Q_{L/2}$。$A_s,B_s$ 用[真实荷比](ratio.md)的包络，$A_R\asymp a_R,\ B_R\asymp b_R$。

在普通桥的一次实际时间切口反向，得到从该点发出的两枚同号正端，见[两处时间切口](../drift/triangle.md)。分别在 $x$ 和 $y$ 作此事。每份各由同图两条编号路径组成，两个前缀表之间用独立真空。每份从各自的两枚正端读至首次到达 $\partial Q_L$，不读出口当次的停留。不得预读各臂最终的负配偶。写
$$
   Z=z_1+z_2,\quad W=w_1+w_2,\qquad
    p,q,\qquad d\alpha,d\beta
$$
为两份的出口正荷、剩余点振幅和未归一前缀传递权。$p,q$ 在 $\partial Q_L$ 及外面均为一。用 $C^p$ 计含实际外腿振幅的荷矩。两份前缀内的步列不限相交。

## 同向恢复

取四枚负标签 $u_1,u_2,v_1,v_2$ 距零均至少 $cR$，$U=u_1+u_2,V=v_1+v_2$，固定 $c>0$。有某个 $\epsilon>0$ 使
$$
 \boxed{\qquad
  F=\iint C^{pq}(Z+W-U-V)\,d\alpha d\beta
             \lesssim (A_R B_R)^2 (L/R)^\epsilon .
 \qquad}                                                           \tag{1}
$$
两对根可同址，四个负端也可任意重合。这里 $pq$ 是点振幅相乘。左边的联合图只从两个内出口开始使用，故费用中保留了每一份内点标记的真实二荷单位。

取 $a=\lfloor R(L/R)^{1/4}\rfloor e_2,\ b=R e_3$。由[单侧换元 (2)](../axis/exchange.md#一侧换元)，逐前缀均有 $G^{pq}(a,b)\gtrsim A_R$。用[差方向开迹交换 (3)](../../large-charge/dipole.md#输入和交换)于
$$
                Z+W-U-V,\qquad a-b .
$$
同时交换 $W$ 的两枚正腿。负伙伴为 $U+V+a$ 中两枚不同的标签，设其和为 $D$。用 Ginibre 在第一份只保留 $p$，第二份只保留 $q$，得
$$
      A_R C^{pq}(Z+W-U-V)
       \lesssim \sum_D C^p(Z-U-V+D)\,
                         C^q(W+a-b-D).
$$
若 $D$ 含 $a$，第一份有两出口与一枚 $a$，第二份只有两出口。若不含 $a$，则相反。各自所有负腿都在盒外。

按[同时读活动腿](../amplitude/shadow.md#两根活动腿)恢复，$Z,W$ 分别变回 $2x,2y$。对于 $r=x$ 或 $y$ 和任意指定的远负腿 $i,j,k$，有
$$
 \begin{aligned}
        C(2r-i-j)&\lesssim A_R B_R,\\
      G(r,b)\,C(2r+a-i-j-k)&\le
                    \sum_{i\ {\rm chosen}} C(2r-i-b)C(r+a-j-k)\\
                      &\lesssim A_R^3 B_R(L/R)^\epsilon .
 \end{aligned}
$$
首行用[单远端 (2)](../drift/occupation.md#本地数据)。次行从 $2r+a-i-j-k$ 与 $r-b$ 的差向中剩余的 $r$ 读起，对三种负伙伴求和。$C(r+a-j-k)$ 用[全过去的同号点裂](../axis/scale.md#结论)及[所有更远方向的有效半径](../axis/radius.md#对任意远端的推论)。$G(r,b)\asymp A_R$。因此 $A_R F$ 至多 $C A_R^3 B_R^2(L/R)^\epsilon$，证明 (1)。

## 两个平方

固定两份前缀后，在 $pq$ 上对 $Z$ 的两根活动腿再读各一段，按共同的已读历史停止，尚未碰到外端，且不读新的出口停留。记新出口表 $Z'$，传递权 $d\omega$，新消耗后的相对剩余振幅为 $j$。允许在已读历史中筛选事件，未保留部分不积分。令
$$
 \begin{aligned}
   B&=\iiint C^{pqj}(Z'-U) C^{pqj}(W-V)\,d\omega d\alpha d\beta ,\\
   D&=\iiint C^{pqj}(Z'-W-U+V)\,d\omega d\alpha d\beta .
 \end{aligned}
$$
在余图上用[双份 Ginibre](../../infrared/charged.md#证明)和 Cauchy，有
$$
                       B^2\le F D .                               \tag{2}
$$
确实同向读数恢复 $Z$ 的中段后，至多为 (1) 左边。反向项中 $W$ 虽仍在内盒，必须保留 $Z$ 已读的中段，不能直接把它放大为无条件的 $C^{pq}(Z-W-U+V)$。

$B$ 的下界与[两根普通臂的对应公式 (4)](../axis/annulus.md#仅在读到两个内出口之后施加共同削弱)相同。取两份独立的完整同图双臂表，每份允许两个负配偶自由指派。第一份在内前缀后的两条余段为 $A_1$，读到中段停止以前的两条前缀为 $A_0$。第二份在内前缀后的两条余段为 $B_1$，内前缀为 $B_0$。对只看步列和相对标记的停止与筛选，$B$ 至少为独立两表在该筛选下的未归一积分，权为
$$
               \prod_i p_i(B_0)^{2N_i(A_1)}
                        p_i(A_0)^{2N_i(B_1)} .
$$
$p_i$ 表本段相对剩余振幅，$N_i$ 是所计两臂到达总次数。比较各步相对份额，第一份的两个后段从 $p$ 改用 $pq$，第二份从 $q$ 改用 $pqj$，每次到达多付相应振幅平方，而真空比只增不减。特别在收费相遇集为空时，权恰为一。

以上可先在充分大自由盒对内前缀使用。内盒固定时被削弱的格点有限，故原格外腿固定时所有余图荷矩可按局部密度比取自由极限。对非负积分用[时间切口的穷竭](../drift/triangle.md#两处时间切口)及 Fatou 即可。尚需对反向项 $D$ 保留足够的内外分离。

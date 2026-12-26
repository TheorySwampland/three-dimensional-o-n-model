# 局部削弱与普通桥前缀的幂次换端

**研究推导，待复核。** 三维零场临界自由 XY，假设[非零全格距磁极限](../normalization.md)。沿用[首达前缀](shadow.md)的 $G,g_r,b_r,d_r$ 和最大范数。令 $Q_s$ 为以原点为心的盒，$R\ge 8s$，$s\ge1$。有常数 $C,\eta>0$ 使下述各式成立。

## 局部改图

将接触 $Q_s$ 的任意边强降低到任意非负值。允许给 $Q_s$ 内指定外腿附加 $[0,1]$ 振幅。记改图二点为 $B$，四点为 $C_B$。则对每一份改图、每个 $z\in Q_s$ 及 $|u|,|v|\ge R$ 有
$$
 \boxed{\qquad
      \left|\frac{B(z,u)}{G(u)}-\frac{B(z,v)}{G(v)}\right|
                          \le C(s/R)^\eta .
 \qquad}                                                            \tag{1}
$$
因此存在 $L_B(z)\in[0,1]$，以它替换左侧任一比值仍成立。误差在原格二点单位下控制，不以可能极小的 $L_B(z)$ 归一。

## 真实前缀

令 $\Pi_u$ 为原格普通桥 $0\to u$ 按质量归一后，读到首次触及 $\partial Q_s$，尚未读当次停留时的全部真实前缀律。则
$$
 \boxed{\qquad
          \|\Pi_u-\Pi_v\|_{\rm TV}\le C(s/R)^\eta .
 \qquad}                                                            \tag{2}
$$
这把[无接触列上的前缀](../axis/prefix.md)在现假设下由对数改为正幂，远端可跨任意多个尺度，也可换成无穷远。两个估计可直接取到任意正混合终点。以下同一行列式给出两式，(2) 并非将 (1) 对未归一的前缀传递权直接积分。

## 放一枚未改动的辅助腿

先假设 $R\le |u|,|v|\le 2R$。取 $s\ll l\ll R$，$y=l e_1$。对 $a=u,v$，
$$
                B(y,a)/G(a)=1+O(l/R+s g_l/(l g_R)).                \tag{3}
$$
原格平移用[任意方向相对梯度](../../large-charge/relativegradient.md)，正规变化使其系数有界。忽略碰到 $Q_s$ 的步列，余下步列在改图上质量不降，所损至多 $C s g_l/l$，见[小盒命中](../../non-gaussianity/transport/box.md)。上界用 Ginibre。可取 $l=\lfloor R(s/R)^\lambda\rfloor$，其中 $0<\lambda<1/(2+2\Delta)$，当 $s/R$ 充分小，误差为 $O((s/R)^{\eta_1})$。

由[差方向交换 (3)](../../large-charge/dipole.md#输入和交换)从 $z$ 出发，分别用于两项，得
$$
 \left|B(z,u)B(y,v)-B(z,v)B(y,u)\right|\le C_B(z+y-u-v).             \tag{4}
$$
右侧至多原格四点，由[点裂界 (3)](../pole/history.md#结论)至多 $C g_R^2 d_R/d_l$。又 $d_R/d_l\lesssim (l/R)^\delta$，任取 $0<\delta<D_2-2\Delta$。用 (3) 和 $B(z,a)\le C g_R$ 即得 (1)。

对 (2)，按[首达的两根活动腿](shadow.md#两根活动腿)记前缀传递权为 $d\alpha$，$z$ 为出口，$B=G_p$ 为每条前缀自身的余振幅核。此时有精确式
$$
 \begin{aligned}
   \int B(z,a)\,d\alpha&=G(a),\\
   \int C_B(z+y-u-v)\,d\alpha&=C(0+y-u-v).
 \end{aligned}
$$
末项是带标号原点一枚正腿的原格四点。将 (4) 除以 $G(u)G(v)$ 再积分，右边仍至多 $C d_R/d_l$。由 (3) 及第一式，左侧两乘积中的辅助比值换成一时，积分总误差至多 $C(s/R)^{\eta_1}$。余下正是全变差的两倍，得 (2)。

一般端距比沿二进半径选任意中间点，误差成为收敛几何和。$s/R$ 有固定正下界时直接增大常数。以前缀全变差的完备性取无穷远，所得各盒前缀概率在截短下相容。它们与[普通单臂](../../xy-threshold/arm.md)的有限步列极限一致。

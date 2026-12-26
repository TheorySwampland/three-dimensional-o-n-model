# 改键后只需保持三类短表

研究推导，待复核。三维零场最近邻模型，任意固定 $N\ge2$。初态取任一零磁化温度的混合周期极限，要求有[反射谱锥与单点比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)。这里混合指空间平移混合。特别可取[周期磁化率端点](../../../ising-to-o-n/work/continuity/endpoint.md)。改键后仅用有限铁磁图的[标签交换](../../../ising-to-o-n/work/large-charge/labelexchange.md)，不要求继续反射正。

在初态记 $z=s^1+\mathrm i s^2$，$g_l=\langle z_0\bar z_{le_1}\rangle$，$b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$。固定 $\rho>0,\ \sigma>\max(1,2\rho)$，对正整数 $d$ 定义
$$
     D(d)^2=\max_{1\le l\le d}(l/d)^\sigma g_l,\qquad
       B(d)=\max_{1\le l\le d}(l/d)^\rho b_l .
$$
两者不增，缩短距离付出的幂分别为 $\sigma/2,\rho$。以下权始终用初态。

在一只格立方盒 $E$ 中放普通端与双荷端，符号任意，双荷表示两枚同号标签，取平衡表 $P$，$C(P)$ 是当前图中相应的复矩。每端选一个正整数 $d_i$，不超过盒边长，也不超过到其余各端的最大范数距离下截一。**两个同号普通端之间不要求此距离条件**，包括重合情形。置
$$
                  W(P)=\prod_{\rm 普通}D(d_i)\prod_{\rm 双荷}B(d_i).
$$
基本表取以下三种及其共轭，正负同点也保留。
$$
    G(u,v)=C(u-v),\qquad H_x(u,v)=C(2x-u-v),\qquad
                  A=C(2x-u-2y+v).
$$
在 $A$ 中指定 $x,y$ 为双荷。各表允许任意合法距离。

## 由短表到长表

设当前图含 $E$，基本表均满足 $C\le K W$。再要求在 $E$ 内沿第一坐标轴相距 $r$ 的每对点，若 $g_r=D(r)^2$，则当前普通二点至少 $g_r/2$。对任意固定端数上限 $n$，有
$$
             \boxed{\quad 0\le C(P)\le C_{n,K} W(P).\quad}           \tag{1}
$$
常数也可依赖初态、$\rho,\sigma$，不依赖 $E$。若盒边长采用点数，轴距至多该数减一。

核对[逐腿权递推](../../../ising-to-o-n/work/large-charge/tensorhardy.md#从标签交换到逐腿权)的输入。取充分小的固定 $\kappa<1/64$。对 $d\ge 2/\kappa$，置 $s=\lfloor\kappa d\rfloor$，取 $r\le s$ 使 $r^\sigma g_r$ 在此前最大。则
$$
     A_r:=g_r=D(r)^2,\qquad
     \frac{D(d)}{\sqrt{A_r}}\le C_\kappa (r/d)^{\sigma/2},
        \qquad A_r\ge c\kappa^{-1}D(d)^2 .                            \tag{2}
$$
确实 $D(s)^2=(r/s)^\sigma g_r$。对 $s\le l\le d$ 用 $g_l\le C(s/l)g_s$，对 $l<s$ 用定义，分别得 $D(d)^2\le C(s/d)D(s)^2$。故最后一式的 $c$ 与 $\kappa$ 无关。

每个长双荷中心 $x_i$ 都取这样的伙伴 $v_i=x_i\pm r_i e_1$，符号取留在盒中者。写 $A_i=g_{r_i}$，$B_i=B(r_i)$，$D_i=D(d_i)$。短双荷可直接拆为两个普通端，费用有固定正下界。跨中心的异号普通配对至多 $C K D_iD_j$，因为位移后仍有原距离的一半，普通端原来忽略的同号对从不需要作此配对。双荷中心内的异号配对在 $x_i,v_i$ 间，介于 $A_i/2$ 与 $K A_i$。由 (2) 选 $\kappa$ 使不同长双荷中心的交叉配对至多 $\epsilon_n\sqrt{A_i A_j}$。于是[若干辅助偶极的分母 (10)](../../../ising-to-o-n/work/large-charge/tensorhardy.md#多个辅助偶极的分母)仍至少为 $c_n\prod A_i$，只须在该归纳中把每个单偶极的下界换为 $A_i/2$。

抽出一枚双荷及两枚伙伴时，基本表 $H$ 给 $C K B_i$ 乘两根伙伴各自的权。来自本中心的伙伴用 $\sqrt{A_i}$，来自其它长中心的孤腿可用 $D_j$，其余按原递推给 $\sqrt{A_j}$ 或普通端的 $D_j$。确实两伙伴同号，彼此即使重合也不缩短它们到被抽双荷的准许距离。两个带伙伴的相反双荷用基本表 $A$，四处准许距离分别取 $r_i,r_i,r_j,r_j$，费用至多 $K B_iB_j\sqrt{A_i A_j}$。这些正是所引递推的 (8)、(9) 两项。该递推先处理至多两个带辅助腿的双荷，再对裸双荷数归纳，冻结每个共同标签，交换另一根同号腿。裸双荷的净费用为
$$
              B_i D_i/\sqrt{A_i}\le C_\kappa B(d_i)
$$
由 (2) 和 $\sigma/2>\rho$ 即得。原来的普通端不参加添加辅助偶极，任意中间表里都保持原符号，故对同号普通端放宽距离不影响归纳。这给 (1)。

## 初态的统一常数

初态满足以上条件，轴上用等号。$G$ 用最大坐标中垂面反射。$A$ 直接用[分离多点式 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#分离多点)，即使两个普通端重合也按相反号计。该证明在此只需初态的反射正、轴向对数凸、单点比较及有界小距离的正下界。其普通端费用 $\sqrt{g_{\lfloor d/4\rfloor}}$ 至多 $C D(d)$。$H$ 的两个普通端允许比那里更近，说明如下。

令 $d=d_x$，长距离时按 (2) 取 $r$ 及轴点 $a$，于是 $g_{\lfloor r/16\rfloor}\lesssim_\sigma g_r$。用[轴点链 (8)](../../../ising-to-o-n/work/large-charge/tensorhardy.md#一个双荷与两个普通端)，
$$
     H_x(u,a)\lesssim B(r)D(d_u)\sqrt{g_r},\qquad
     H_x(v,a)\lesssim B(r)D(d_v)\sqrt{g_r}.
$$
这里不要求 $u,v$ 分离。若 $r$ 有界，直接按两对普通端配对即可。再用同文的四标签式
$$
 \sqrt{g_r H_x(u,v)}
       \le \sqrt{G(x,v)H_x(u,a)}+\sqrt{G(x,u)H_x(v,a)} .
$$
$G(x,v)\lesssim\min(D(d)^2,D(d_v)^2)$，对 $u$ 同样。平方后每项均至多常数倍的 $B(r) D(d_u)D(d_v)D(d)/\sqrt{g_r}$，由 (2) 即得所需。$d$ 有界时仍用普通配对。以上只在初态调用反射。固定盒中只有有限个基本表和距离，故取足够大的偶周期，初态上界可统一留出一倍余量，轴上可取下界 $3g_r/4$。

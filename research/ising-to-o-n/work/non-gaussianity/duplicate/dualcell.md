# 有限个相隔格胞的辅助偶极与可删槽

**研究推导，待复核。** 三维最近邻零场球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取同温度周期热力学极限 $\pi$。本页的估计只需固定次数，常数可以依赖总次数。由此可以用[成组交换](../../xy-cft/endpoint/groups.md#共同交换)代替对特定真连接逐条剥离。不给普通磁衰减添加严格幂，不要求 W。

## 输入

记 $z=s^1+\mathrm i s^2$。$X_t,a_t=X_t/t^3,g_t,b_t$ 同[任意内尺度](../replica/collar.md)，都按 $\pi$ 计算。取
$$
  3/2<\rho<3,\qquad 0<\tau<\min(1/8,3-\rho),\qquad
  B_t=\max_{\ell\le t}(\ell/t)^\rho b_\ell,\qquad c_t=\min(1,B_t/a_t),
$$
另置 $e_t=\min(a_t,\max_{\ell\le t}(\ell/t)^{3-\tau} b_\ell)$。设 $C$ 为零场球面的带号标签矩，可按当前格点半径取，记
$$
 \begin{aligned}
 V(x,y)&=C(x-y),& H_x(F,P)&=C(2x-F-P),\\
 K(x,y)&=C(2x-2y),& J_{xy}(F,G)&=C(2x-2y-F+G).
 \end{aligned}
$$
所有普通窗均非负，用实际半径。令 $U_t^x$ 是 $Q_t(x)$ 的均匀概率窗。取 $\Lambda\ge1$，在所用点、半径和固定倍扩大邻域假设
$$
 \begin{aligned}
  &V(x,y)\lesssim a_t,\qquad V(x,U_t^x)\asymp a_t,\\
  &H_x(U_t^x,U_t^x)+H_x(U_t^x,y)\lesssim\Lambda e_t a_t,\\
  &K(x,y)+J_{xy}(U_t^x,U_t^y)/a_t\lesssim\Lambda e_t^2 ,
               \qquad t=1\vee |x-y|_\infty .
 \end{aligned}                                                       \tag{1}
$$
无 $y$ 时对所有所用 $t$ 要求。下文 $\ll$ 容许乘 $C_0\Lambda^{C_0}$，$\lesssim$ 不含此因子。

**原图满足 (1)，取 $\Lambda=1$。** 第一行用[盒和与轴值](entrance.md#对前缀只用一次反射)。第二、三行用[内窗 (2)–(3)](../replica/collar.md#不在内尺度要求纪录)，指数取 $3-\tau$，没有外窗时该证明不需外端纪录。截到 $a_t$ 的上界直接按普通配对。$t$ 有界时只付常数。

## 结论

取固定数目的格胞，各直径至多 $C_*s$，异胞相距至少 $L\ge s$。每胞任选固定数目的真点 $x$，逐点选尺度 $1\le r_x\le s$。同胞的不同编号须满足
$$
            1\vee|x-y|_\infty\ge\gamma\max(r_x,r_y) .
$$
各处任取真腿 $z_x/\sqrt{a_{r_x}}$ 或真二荷 $z_x^2/(c_{r_x}a_{r_x})$ 或其共轭。另可放任意固定数目的普通窗腿 $P$，各支在本胞内边长 $C_*t$ 的盒上，$1\le t\le s$，高度至多 $C_*/(t^3\sqrt{a_t})$，要求对真点 $x$ 有
$$
           \max(t,\operatorname{dist}(x,\operatorname{supp}P))
                                      \ge\gamma r_x .
$$
特别可将普通窗一律取 $s$ 级，允许穿过任意真点。令 $Y$ 为整个乘积，则
$$
                         0\le C(Y)\ll1 .                            \tag{2}
$$
无尺度纪录要求。

还给出一个更强的可选表。下文省略 $r$，如 $a_x=a_{r_x}$，$I_x=\delta_x/\sqrt{a_x}$。每个真二荷位置选取反号本地窗
$$
       F_x=U_{\lfloor\kappa r_x\rfloor}^x/\sqrt{a_x},
                     \qquad 0<\kappa\ll\gamma .
$$
实际只给 $r_x\ge 2/\kappa$ 的位置添窗，其余二荷拆成两个同号普通真腿，所需 $1/c_x$ 为固定常数。用 $T_x$ 表真二荷在 $I_x$ 上的一枚同号腿，$E_x$ 为反号的 $F_x$ 腿，$A_j$ 为其余普通真腿或窗腿。对每胞作
$$
  Y_i(w)=\prod_{x\in i} T_x(E_x+w_{x,-})(1+w_{x,+}T_x/c_x)
                     \prod_{j\in i}(1+w_j A_j),\qquad Z_i=Y_i(0).
$$
可将某些整胞改成只有删除槽的 $\prod_{x\in i}(T_x+w_{x,1})(E_x+w_{x,2})$，其常数项仍是 $Z_i$。写
$$
        M(w)=\frac{C(\prod_iY_i(w))}{C(\prod_i Z_i)},\qquad
                       W=(s/L)^{1-2\tau}.
$$
每一批背景对的矩都有固定正底及固定上界。取系数时有
$$
 \boxed{\quad
      [w_u w_v]M\ll
       \begin{cases}
          1 & \text{两槽同胞},\\
          W & \text{两槽异胞}.
       \end{cases}\quad}                                            \tag{3}
$$
各系数非负。普通二点及 (1) 用到的邻域只需包括每枚真点至所用最大间距的固定倍盒。若只有一胞，跨胞条件为空。

## 一枚真二荷与两枚伙伴

由[轴值比较](entrance.md#对前缀只用一次反射)，$a_D/a_r\lesssim r/D$ 于 $D\ge r$。同[内外两档 (3)](../frame/dipole.md#从内窗传给大胞以外的腿)，有
$$
             e_D\lesssim c_r (D/r)^\tau a_D\qquad(D\ge r).
                                                                    \tag{4}
$$
确实 $c_r=1$ 时已截短。否则 $3-\tau$ 包络在 $\ell\le r$ 的贡献用 $X_r\le X_D$。若最大点 $\ell>r$，它是该指数的二荷纪录，对 $u\le r$ 有 $b_\ell g_u/g_\ell\lesssim B_u$，见[普通增长 (1)](../twoplane/regular.md#结论)。按二进壳求和，以 $B_u\le(r/u)^\rho B_r$、$\rho<3$ 得 $b_\ell/g_\ell\lesssim B_r/a_r$。再用 $\ell^3g_\ell\lesssim X_D$。固定倍率的取整和缩小下限只改常数。

记 $p_x(P)=V(x,P)$。省略 $U_t^x$ 上标，以 $h_x(A,B)=H_x(A,B)/(p_x(A)p_x(B))$。[平方根换端 (3)](../traceaxis/active.md#换端时的两项)给 $\sqrt{h_x}$ 的三角不等式。相邻倍增尺度的均匀窗用包含关系及 (1)。由 (4) 从 $\lfloor\kappa r_x\rfloor$ 到 $D\gtrsim r_x$ 求几何和，再用 $U_D$ 作中间腿，得
$$
 \begin{aligned}
    h_x(F_x,U_D)&\ll c_x(D/r_x)^\tau,\\
    H_x(F_x,y)&\ll c_x\sqrt{a_x}(D/r_x)^\tau a_D,
                               \qquad D=|y-x|_\infty .
 \end{aligned}                                                       \tag{5}
$$
第二行用未除 $p_x(y)$ 的换端式，不需该点值下界。

写 $W_{ii}=1,W_{ij}=W$ 于异胞。对每枚普通伙伴 $P$，可为另一真点的真腿或近窗、$F_x$ 本身或给定普通窗，若 $x,P$ 分属 $i,j$，则
$$
    p_x(P)\lesssim\sqrt{a_x} W_{ij},\qquad
                   H_x(F_x,P)\ll c_x a_x W_{ij}.                     \tag{6}
$$
事实上点距为 $D$，伙伴的尺度为 $t\lesssim D$ 时，第二项除以 $c_x a_x$ 的余价由 (5) 至多
$$
                 (D/r_x)^\tau a_D/\sqrt{a_x a_t}
                  \lesssim (r_x/D)^{1/2-\tau}(t/D)^{1/2}.
$$
同胞有常数上界，异胞可支付 $W$。普通窗支撑接近 $x$ 时有 $t\gtrsim r_x$。在 $Q_{r_x}(x)$ 内由 (1) 和窗包含，余价至多 $C\Lambda(r_x/t)^3\sqrt{a_x/a_t}\lesssim C\Lambda$。外部按壳将 (5) 求和，用 $\sum_{r_x\le D\lesssim t}(D/r_x)^\tau X_D\lesssim (t/r_x)^\tau X_t$，这里 $D$ 二进，余价仍有界。第一项同理由 (1) 第一行及盒和给出。普通腿两两配对本胞有界，异胞至多 $C W$，两体积窗在同胞也可用方差和 Cauchy。由于 $p_x(F_x)\asymp_\kappa\sqrt{a_x}$，以 $F_x$ 换端即有
$$
        H_x(P_j,Q_l)\ll c_x a_x W_{ij}W_{il}.                       \tag{7}
$$

## 两枚反号真二荷

对于 $x,y$ 在 $i,j$，$D=|x-y|_\infty$，有
$$
            J_{xy}(F_x,F_y)\ll c_x a_x c_y a_y W_{ij}.             \tag{8}
$$
详列异尺度时各项。置 $U=U_D^x,V'=U_D^y$，暂记 $J=J_{xy}$。由[换端 (5)](../larger/axial.md#两个净一荷同时换端)，
$$
 \sqrt{J(F,G)p_x(U)}\le
       \sqrt{J(U,G)p_x(F)}+\sqrt{H_y(x,G)H_x(F,U)}
               +\sqrt{K(x,y)C(x+G-F-U)} .
$$
$F=F_x$，$G=F_y$ 或 $V'$。对 $J/(p_x(F)p_y(G))$，末两项在开方前的代价均至多
$$
                      C\Lambda^C c_x c_y
                            (D/r_x)^\tau(D/r_y)^\tau a_D .
$$
第二项由 (5) 及 $H_y(x,V')\lesssim\Lambda e_D a_D$。第三项用普通配对，$C(x+G-F-U)\lesssim p_x(F)p_y(G)$，因为 $V(G,U)\lesssim p_y(G)$ 及 $V(F,G)\lesssim p_x(F)p_y(G)/a_D$，均直接由 (1) 第一行。于是只付 $C K(x,y)/a_D$，用 (4) 各付一端。换另一中心同理。最终 $J(U,V')$ 用 (1) 得同一费用。乘回 $p_x(F_x)p_y(F_y)\asymp\sqrt{a_x a_y}$ 后，由 (6) 上方同一距离比较得到 (8)。

## 添加整对及取系数

每个本地背景偶极有
$$
            V(I_x,F_x)\gtrsim1/\kappa
$$
由 (1) 和 $a_{r_x}\lesssim\kappa a_{\lfloor\kappa r_x\rfloor}$。异处交叉普通边由真点间距有与 $\kappa$ 无关的常数上界。按[多偶极分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)，选 $\kappa$ 充分小即可给任意子表固定正底。上界按普通配对。此后固定 $\kappa$。

二槽若没有重复槽，删去某一对的一腿留下另一腿当普通断口，按[单腿交换](../../xy-cft/endpoint/groups.md#只指定一枚时)反复抽取普通配对即可。有一次重复时，对该同号真二荷一起用[成组交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)，以空表作第二份表，抽出两枚反号伙伴，用 (7)，余下仍按普通配对。若两槽异胞，每项必跨胞一次，否则各胞净荷应均为零。分母有正底。此证也允许重复处自己的反号伙伴同时被删掉。

若两槽都重复，非零时两处反号。先只保留 $x,y$ 的原两对，按 (8)。以后逐一添加其余背景对 $P,Q$，其中 $P$ 正、$Q$ 负。设已保留的背景为 $B$，$L_B(G)=C(BG)/C(B)$，两枚重复腿连同其 $1/c$ 因子为 $U_+,U_-$。由[四标签三角式 (1)](../../large-charge/labelexchange.md#三角不等式)，
$$
 \left|\sqrt{L_{BPQ}(U_+U_-)}-\sqrt{L_B(U_+U_-)}\right|
        \le\sqrt{\frac{L_B(U_+Q)L_B(PU_-)}{L_B(PQ)}} .
$$
分母一致有正底，分子两项只含一次重复。$x,y$ 若分属异胞，至少一项跨胞。添加次数固定，故得 (3)。

最后 $M$ 右半平面稳定，因各固定腿可取导数，每一删除槽可按 $w(1+E/w)$ 放入，见[标签多项式](../../xy-cft/endpoint/groups.md#标签多项式)。于是 $\prod_u t_u\, M((\mathrm i/t_u)_u)$ 实稳定且首一，奇次槽系数由总荷为零消失。任取槽子表，令该子表各 $t_u$ 相同，其余取最高项，根平方和为相应二槽系数之和的两倍，由 (3) 控制。故每个系数都 $\ll1$。原模板正是全取槽的系数，恢复底档的固定因子即得 (2)。此处始终使用整对背景，任意号的模板均可逐点删去所添伙伴。

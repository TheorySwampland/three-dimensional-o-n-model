# 任意弱外根和一枚普通腿的逐点时间

**原格推导，待复核。** 采用[全阶格差](regular.md)的 W、H、图、$A_i,a(s),a_s,M_1(s)$。另记 $g_s=a_s^2$，$b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle_\infty$，$d_s=b_s/g_s$，$\Gamma_s=s^3 b_s$。$g_s,b_s$ 的正规变化指数为 $-q,-D_2$，$1<q=2\Delta<D_2<3/2$。写
$$
               H_y(i)=C(2i-y-w)=2\int T_i\,d\Pi_{wy}.
$$
这里是当前零场图的复矩及总质量为 $A_y$ 的普通桥。$w$ 可以按非负端权求和。

## 分离的标记与普通端

任给固定 $\epsilon,\delta>0$ 和非负整数 $k$，对 $i,y\in Q_s$、$|i-y|_\infty\ge\delta s$，有
$$
 \boxed{\quad
   s^k|\partial^k H_y(i)|
        \le C_{k,\delta,\epsilon} M_1(s)^\epsilon b_s a(s).
       \quad}                                                       \tag{1}
$$
差分可任意分给 $i,y$ 的六个坐标，$s$ 充分大即可。对 $k=0$ 且 $a(s)>0$，还有
$$
      H_y(i)\ge c_{\delta,\epsilon} M_1(s)^{-\epsilon} b_s a(s).    \tag{2}
$$

为证上界，给出 $i,y$ 各自的半径 $l=\lfloor c_\delta s\rfloor$ 盒界，取 $c_\delta$ 充分小，使盒界和四倍盒分离，并另给 $S=\partial Q_s(i)$ 上的角表。若 $S$ 离 $y$ 不够远，则将 $S$ 换成 $\partial Q_{4s}$，下文统一采用这一选择。外侧给定 $S$ 后对 $z_w$ 的预测绝对值至多为
$$
       m_{Q_{4s}}(w)
          \le C M_1(s)a(s)/a_s .
$$
事实上用固定多座半径 $s$ 的盒覆盖 $Q_{4s}$，按[直接场端的分片](../winding/replace.md#每次只保留有明腿直接到达的支撑)上盖成各硬端磁化之和，再分别用[一份硬端 (3)](regular.md#先保留一份硬端)的证明。$B$ 固定充分大，所有三倍盒均在 $Q_{8s}$，其均值受 $C a(s)$ 控制。

给定三张壳后，两枚内点的差分各自按条件预测读出。它们的二阶范数分别至多为 $C_k l^{-k_1} b_l$ 和 $C_k l^{-k_2} a_l$，$k_1+k_2=k$。前者用[两枚同位腿 (1)](../witten/pair.md#结论)，取两腿同号且重合、共同平移。后者用[一荷预测 (3)](../witten/propagate.md#条件与结论)。每张壳的边缘都可分别切到自身的四倍自由盒作上界，理由同[单根格差](regular.md#先保留一份硬端)。故条件独立和 Cauchy 给
$$
           s^k|\partial^k H_y(i)|\le C_{k,\delta} M_1(s)b_s a(s) .
$$
在稍放大的位置区、分离降到 $\delta s/2$ 时仍成立。

另一方面 $H_y(i)$ 逐项非负，且
$$
        \sum_{i,y\in Q_{2s}} H_y(i)
                \le C s^6 b_s a(s)
$$
由[双弱端的一访 (1)](../wire/pair.md#结论)先对 $i$ 求和，再用 $Q_{2s}$ 上的 $A_y$ 均值上界得到。按[消矩证明 (6)](regular.md#消矩时只使用一次平均)在六维作平移平均，保持分离至少 $\delta s/2$，得到
$$
      \frac{s^k|\partial^k H_y(i)|}{b_s a(s)}
          \le C_{k,m,\delta}[(s/l')^{k+6}+M_1(s)(l'/s)^m]
$$
对一切 $1\le l'\le c_{k,m,\delta}s$，$a(s)>0$ 时成立。取 $m$ 大、$l'$ 为小固定倍的 $sM_1(s)^{-\epsilon/(k+7)}$ 向下取整，取整为零时用上面的总和，即得 (1)。若 $a(s)=0$，则 $w$ 与完整盒不连通。

为证 (2)，用[任意弱端下界](../arm/point.md#固定起点只增加一个三点项)和[弱根的格差 (1)](regular.md#单点和差分)，得 $A_y/A_i\le C_{\epsilon} M_1(s)^{\epsilon/2}$。代入[单点换位 (5)](../saddle/average.md#在远处标记一次)即得 (2)。所引选择只须在 $i$ 的固定小比例邻域取辅助点，$i$ 与 $y$ 分离，且它们到弱端有足够大的完整邻域。这里的比例可依 $\delta$ 固定。$w$ 是多点端权时，在上、下界的证明中先取一枚点，最后求和。

## 保留到短距离

写 $M=M_1(s)$。对 $i,y\in Q_s$，$r=1\vee|i-y|_\infty$，有
$$
  \boxed{\quad
       H_y(i)\le C_\epsilon b_r
              \left[A_i+M^\epsilon(d_s/d_r)a(s)\right].
       \quad}                                                       \tag{3}
$$
确实另取 $u\in Q_s$ 满足 $|u-i|_\infty\asymp s$。按[同号三角](../../large-charge/collisionlimit.md#两条格点比较)及[完整邻域二点](../arm/transfer.md#真实外端)，
$$
   H_y(i)G(i,u)\le H_u(i)G(i,y)+A_i C(2i-y-u),\qquad G(i,u)\gtrsim g_s .
$$
右侧第一项用 (1) 及 $G(i,y)\lesssim g_r$，第二项用[一枚远端 (2)](../../large-charge/onefar.md#结论)及 Ginibre，右端三点至多 $C b_r g_s$。同位时直接取 $H_i(i)=A_i$。

给定任一 $\delta>0$，若
$$
                         1\le r\le c_\delta s M^{-\delta},
$$
则对固定充分小的 $c_\delta$ 有
$$
                   H_y(i)\asymp_\delta b_r A_i
                               \asymp_\delta b_r A_y .              \tag{4}
$$
事实上[一次差分](regular.md#单点和差分)及 $A_i\gtrsim a(s)$ 给 $A_y\asymp A_i$，在 (3) 中用 $d_s/d_r\lesssim(r/s)^\alpha$，取 $0<\alpha<D_2-q$、$\epsilon<\alpha\delta$ 即得上界。下界在尺度 $r$ 直接用同一个单点换位，$A_y/A_i$ 已有固定上界。必要时增大 $B$。有界距离沿完整路径作[有限荷换位](../../embedding/energy.md#有界电荷的局部换位)。

## 在远处给过时间剂量

固定 $i,y$ 及所比较的 $Q_s$。若另有非负时间剂量 $v$ 支在 $Q_{B's}$ 外，$B'$ 相对 $B$ 充分大，则 (1) 的零阶、(2)–(4) 可把每个二点和一次时间都换成带相同 $e^{-v\cdot T}$ 的真实积分。例如在 (4) 的距离范围内，
$$
       \int T_i e^{-v\cdot T}\,d\Pi_{wy}
              \asymp_\delta b_r\int e^{-v\cdot T}\,d\Pi_{wy}.
$$
确实按[远处删圈的保护 (3)](../fractal/protect.md#先读一条普通桥)，保留 $Q_{Bs}$ 未动，在每一张余图使用比较，放开保护即得。支在该盒充分大倍数以外的非负纵场也可先按[真实场路保护 (4)](../wire/field.md#完整格块的保护)移去，桥和所有二点用对应的真实横向路。各边都只需按非负积分比较，未将有号差分传过保护事件。

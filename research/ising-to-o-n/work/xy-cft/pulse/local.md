# 内区补场后的荷矩与局部时间

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$W_R$ 是 $Q_R$ 外全正固定时的中心磁化，$a_s^2=g_s$ 为零场全格轴向复点积，$b_s^2$ 是相同轴距的中性二荷二点。令 $h_s=1/(s^3a_s)$，$d_s=b_s/g_s$。使用[齐次场上界](../surplus/selection.md)。该输入依赖[齐次行和](bound.md)，并不用本页。

## 局部磁矩的上盖

假定 $s$ 充分大、$R\ge 1000s$，在有限自由原格子图上加非负纵场 $h$，普通边可删弱。设
$$
             W_R\le C_0 a_s,\qquad
             h_i\le C_0 h_s\quad(i\in Q_{10R}).
$$
其它位置的场任意。对位于 $Q_{2R}$ 的任意固定数目的普通标签及二荷标签，有
$$
         \boxed{\qquad 0\le C_h(P)\le C_{n,C_0} W(P) .\qquad}        \tag{1}
$$
$C_h(P)=\langle z^P\rangle_h$，$W(P)$ 为[最近距离上盖](tilt.md#局部输入)，各距离在 $s$ 截断，$n$ 为标签数。允许重合，未消去的各枚读数可带逐点振幅。以下使用的上盖图还满足所引页面第二项普通偶极下界。

用 Ginibre 补到全格，加齐次场 $h_*=(1+C_0)h_s$ 及六个外半空间 $H_j=t\mathbf1_{\{\pm x_k>10R\}}$，$t$ 可任意大。先在有限自由盒中作比较，再取穷竭。由正场磁化次可加及齐次上界，$Q_{8R}$ 内磁化至多 $C a_s$，齐次下界还给每点至少 $c a_s$。每个半空间的单独磁化上界来自盒包含和 $W_R$。写 $r_{xy}=\min(s,1\vee|x-y|_\infty)$。增场点积至少等于零场点积，也至少为两磁化的积，故
$$
                G_h(x,y)\asymp g_{r_{xy}}
$$
在该上盖图内区成立。上界用 $G_h=2K_h+H_h$，横向核 $K_h$ 可逐路撤场，同号矩 $H_h(x,y)\le m_x m_y$。

把总场写为六份 $h_j=h_*/6+H_j$。每份仍是[整层平移场](../amplitude/planar.md#从一枚真实场腿消去二荷上界的对数)。首先在 $Q_{8R}$ 内有
$$
        U_x=\langle z_x^2\rangle_h\lesssim b_s,\qquad
        C_h(2x-y)\lesssim a_s b_{r_{xy}} .                        \tag{2}
$$
具体地，先固定充分小的 $\kappa>0$，使 $C a_s\le\epsilon_0 a_{\lfloor\kappa s\rfloor}$ 达到所引整层的磁化门槛。对 $B_x(h_j,y)$ 逐路撤去其它五份，取与第 $j$ 个面平行、距 $x$ 为 $l=\min(r_{xy},\lfloor\kappa s\rfloor)$ 的一枚端 $v$。同层的 $B_x(h_j,v)\lesssim a_s b_l$，两普通腿的 $B_x(v,y)$ 撤场上界为 $C g_l b_l$，而 $K_{h_j}(x,v)\gtrsim g_l$。由[中间腿 (3)](../amplitude/face.md#通过一个中间端换位)得 $B_x(h_j,y)\lesssim a_s b_l$，即使 $y$ 不在该层。$y=x$ 时直接用 $B_x(h_j,x)\le m_x K(x,x)$。对 $j$ 求和，再取距 $x$ 为 $\lfloor\kappa s\rfloor$ 的普通点用[换腿下界 (1)](../arm/transfer.md#有限图的换腿)，得 $U_x\lesssim b_s$。最后用 $C_h(2x-y)\le4 B_x(h,y)+U_xm_y$。所有近边界处可向内取辅助方向。

中性二荷满足
$$
                     C_h(2x-2y)\lesssim b_{r_{xy}}^2
                         \qquad(x,y\in Q_{3R}).                    \tag{3}
$$
先处理 $1\le |x-y|_\infty\le\kappa s$，用[向内搬动与三维插值](../amplitude/interior.md#向内搬一对点)。说明增加齐次场后的输入。可以把未知上盖的族取为全格的 $h_*+h'$，其中 $h'$ 在以第一点为心的 $Q_{2R+30r}$ 内消失，$1\le r\le\lfloor\kappa s\rfloor$。先以六个外半空间上盖，故 (2) 的证明在第一点的 $Q_{R/2}$ 仍适用。无论平移还是反射后取场的逐点最大，齐次底场都保持 $h_*$，不占用半径余量。辅助偶极和分离标记只需普通核比较、(2) 及一双荷到两普通腿的界 $C b_l g_l$，两腿都距中心至少 $l$。最后一项按直接配偶数分组，两条直配时撤场改用[一枚远腿 (2)](../../large-charge/onefar.md#结论)，一条时按 (2) 再乘 $C a_s$，零条时按 $C b_s a_s^2$。于是所引三维插值中的平方根上盖 $B$ 仍满足 $B^2\le C(1+B^{p/(p-1)})$，$p>2$，得短距结论。

若两点相距更大，先对每个过长的坐标分别取整数或半整数镜面，将第二点该坐标移到第一点相应坐标附近。保留一个原来最远的坐标差为 $\lfloor\kappa s/2\rfloor$，其余坐标差可均改为零。每步把场补成它与镜像场的逐点最大，按所引同侧比较，上界只增。关于任一轴只反射一次，第一点反射后的该坐标在原两点的该坐标之间。于是最终每份反射前像的第一点各坐标仍在 $[-3R,3R]$，齐次底场之外的场在第一点的 $Q_{6R}$ 内仍消失。用短距结论即得 (3)。

对有两普通端 $u,v$ 的三点，按上述直接配偶数分类还有
$$
      C_h(2x-u-v)\lesssim b_l g_L,\qquad
       l=\min(r_{xu},r_{xv}),\quad L=\max(r_{xu},r_{xv}).
$$
一条直配项中留下的 $a_s^2$ 由 $g_L$ 吸收。至此[各自宽度的辅助偶极](../amplitude/external.md#各自宽度的辅助偶极)的全部输入成立，把 $\star$ 的权取为常数，净荷不为零时用共同自由点补足。跨中心距离改为截断距离仍满足三角不等式，短偶极一律按截断后的最近距离取，故同一递推给 (1)。固定倍率位置放大只须保持辅助点在 $Q_{3R}$ 中。各式的上盖图读数既可取自由极限，也可对所用的有限张表在充分大自由盒上放宽常数使用。

## 同号两腿及实际场臂

仍在 $Q_{2R}$ 中有
$$
 \begin{aligned}
      H_h(x,y)&\lesssim a_s^2 d_s/d_{r_{xy}},\\
      P(x,y)=\langle\sin2\theta_x Y_y\rangle_h
             &\lesssim a_s b_s\,g_{|x-y|_\infty}/g_s
                               &&(|x-y|_\infty\ge s).
 \end{aligned}                                                     \tag{4}
$$
首行先在上盖图用[局部裂腿 (4)](../amplitude/split.md#一个局部比较)，由 $m_i\asymp a_s$、(2) 即得。大于 $s$ 时用同号次乘。次行在这里**另外要求** $x$ 的大固定倍 $s$ 邻域完整，或已有 $K_h(x,v)\gtrsim g_s$ 于一枚距 $x$ 约 $\kappa s$ 的 $v$。完整时撤场核在该处有此下界，见[留盒比较](../arm/transfer.md#真实外端)，再用 $2K_h(x,v)\ge G_0(x,v)-m_xm_v$，取 $\kappa$ 充分小。对全场直接取 $v$ 为中间腿，
$$
 \tfrac12 P(x,y)=B_x(y,h)
   \lesssim g_s^{-1}\big[
           a_s B_x(y,v)+ K_h(x,y) B_x(v,h)\big].
$$
两普通腿撤场后由[一枚远端](../../large-charge/onefar.md#结论)有 $B_x(y,v)\lesssim b_s g_{|x-y|_\infty}$，另一项用 $2K_h(x,y)\le G_0(x,y)$ 及 (2)。这里未用远处场端逐路增边。

下面记 $T_Q=\sum_{i\in Q}T_i$。若 $Q$ 是 $Q_{2R}$ 内边长 $t\le s$ 的立方体，$z$ 是该范围内的一个点，则
$$
 \begin{aligned}
       \int T_Q^k\,d\mu_{zh}&\lesssim_k a_s\Gamma_t^k,\\
       \int T_Q^k\,d\mu_{hh}&\lesssim_k t^3 b_s\Gamma_t^{k-1},
                    \qquad k\ge1 .
 \end{aligned}                                                     \tag{5}
$$
首行对 $z$ 在盒内、盒外均成立。为保留 $a_s$ 及 $b_s$，按[同一负源](../pressure/net.md#在同号比较中同时使用全部负腿)与[奇次切口](../pressure/visit.md#用奇数枚切口)处理。给出所需细节。

* 在上盖图中令 $\omega=\star/a_s$，这里仅是将共同自由点的标签系数取作 $1/a_s$。对普通点 $x$ 有 $c(x)=C(x-\star)/a_s\asymp1$，$c(x,x)=C(2x-2\star)/(2a_s^2)\lesssim d_s$。普通点对在距 $l\le s$ 时还由 (4) 得 $c(x,u)=C(x+u-2\star)/(2a_s^2)\lesssim d_s/d_l$。因此引用同一负源时不需额外窗补下界。
* 对第一行，切开 $p$ 个互距至少 $\delta t$ 的接合，还要求各点距 $z$ 至少 $\delta t$。一枚共同端及普通端 $z$ 的收费可用[仅一枚真实场腿 (3)](../amplitude/planar.md#一枚特别端的费用)的辅助偶极递推。每枚二荷各付 $b_t$，普通腿付 $a_t$，$\star$ 付 $a_s/a_t$。与 $\star$ 的普通点积至多 $C a_s$，双荷直接配到 $\star$ 和一枚相距至少 $\delta' t$ 的普通腿时由 (2) 至多付 $C_{\delta'} a_s b_t$。两枚普通腿的三点、六腿及偶极分母用 (1) 证明中的输入，允许 $z$ 极远，因距离下界不受截断影响。故分离的 $p$ 枚切口至多付 $C_{p,\delta}a_s b_t^p$。
* 对第二行，$p$ 取奇数，切开后剩两枚同号净荷。用[外场净荷 (1)](../pressure/net.md#同一尺度的输入)的同一递推，分离项至多 $C_{p,\delta} b_s b_t^{p-1}$。原证先消去负双荷，余下的局部负普通腿 $u$ 仍各以 $d_s/(d_t g_t)$ 为系数加入上述 $\omega$。这保持 $c(x)\gtrsim1$ 及 $c(x,x)\lesssim d_s$、$c(x,x')\lesssim d_s/d_t$ 于互相分离的正中心，因含 $u$ 的同点项用 (2) 与两普通腿三点界，异点项用普通 Wick 即可。于是所引树递推仍适用。

其余按所引[局部时间分格](../pressure/visit.md#用奇数枚切口)吸收集中项。第一行在有界尺度用总质量 $\le C a_s$，第二行用 $\int T_i\,d\mu_{hh}=2U_i\lesssim b_s$。连续两奇数阶之间或低于所取高阶时以 Hölder 插值。

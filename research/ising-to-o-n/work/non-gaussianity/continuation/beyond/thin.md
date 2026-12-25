# 负响应只需检验两个前缀各自的大磁响应

**研究推导，待复核。** 在[同侧末步首达](../further/separation.md)的 $N=3,4$、$x=1$ 分支，右端余项可再限到三段距离均很大，且两条独立路径各自的余图对同一个端点集合都有幂次异常。单份异常在普通前缀测度下有幂次小概率。还有一个更强的共同限制 (10)，共同续接质量必须比均值上界大近一整个幂次。两份异常在实际同端桥下的代价仍待控制。这里不假设四点 Wick 或二荷纪录。

## 保留的时间对

沿用[端点及单位](../further/README.md#模型和所求结论)、[首达的测度和记号](../further/separation.md#记号与结论)，特别 $X_R=R^{1+o(1)}$，$a_R^2=X_R/R^3$，$w$ 是非负起窗，$G(w,i)\lesssim a_R$ 于固定倍数盒。以下各估计先固定 $R$ 在充分大偶周期图上做，再取热力学极限。用 $x=1$ 所给的 $G(y,z)\lesssim_\epsilon(1+|y-z|)^{-2+\epsilon}$ 于所涉有限区域。

把可用条件中的 $b$ 减至 $2^{-14}\log R$，$J$ 和 $B$ 用同一个新门槛。原证明仍适用，因为近端只付一次 $e^b$，远端费用中 $1/b$ 仅改常数。对 $J$ 中每对时刻，分别记两段前缀为 $T,U$（只写占时表），当前位置为 $i,j$。按 $1+|i-y|,1+|j-y|$ 各自所在的二进区间 $[d,2d),[D,2D)$ 分档，必要时对换使 $d\le D$。令
$$
 E=E(i,j,d,D)=\{z\in\mathcal D_R:
       d\le1+|i-z|<2d,\ D\le1+|j-z|<2D\}.
$$
以下两个量在**分别**扣除自己前缀的图上读，
$$
 c_i(z)=\frac{G_{1-T}(i,z)}{1-T_i},\quad
 c_j(z)=\frac{G_{1-U}(j,z)}{1-U_j},\qquad
 A_h=\sum_{z\in E}c_h(z)\quad(h=i,j).
$$
把 $J$ 再加如下四个条件记作 $J'$，
$$
 \boxed{\qquad d>D^{5/6},\qquad |i-j|>D^{3/4},\qquad
       A_i>d^{9/8},\qquad A_j>D^{9/8} .\qquad}                    \tag{1}
$$
存在 $\eta>0$ 使
$$
 \int(J-J')\,d\mathcal M\lesssim R^{1-\eta},\qquad
 \sum_y b_y^2\le C_\delta R^{1-\eta_\delta}
                   +\int\min(1,J'/b)\,d\mathcal M .               \tag{2}
$$
第二式中余项系数可取一，即隐常数只乘第一项。由[首达下界的推论](../further/separation.md#记号与结论)，当宽纪录上 $1+X_R/R=O((\log R)^\lambda)$，$\lambda<4/3$，在归一化 $\mathcal M$ 下仍有 $\mathbb P(J'\ge(1-\xi)b)\to1$ 对每个固定 $0<\xi<1$ 成立。

## 单桥上的两个矩

写 $\mathsf E_h$ 为用普通桥 $\mu_{wh}/a_R$ 积分，质量有上界，无需下界。这里前缀当作一条以 $h$ 结束的完整桥，含在终点的一次停留。记 $p$ 为它的余图平方半径，$C_h(v)=G_p(h,v)/p_h$，$v$ 为任意确定的非负权。则
$$
    \mathsf E_h C_h(v)\lesssim G(h,v),\qquad
    \mathsf E_h C_h(v)^4\lesssim G(h,v)^2 G(v,v).                  \tag{3}
$$
第一式也从同号一访及逆幂支付得到。给出两式共同的证明。由[角度不等式 (1)](../../slow/angle.md#有限图)及四阶上界，
$$
  G_p(h,v)^4\lesssim p_h
   \langle z_h^2\bar z_v^2\rangle_p G_p(v,v)
 \le C p_h\langle z_h^2\bar z_v^2 |z_v|^2\rangle_p .
$$
末步在给定前两轴平方振幅后对两张荷表的实部用 XY Ginibre。展开两个余弦所得的和荷与差荷，在对 $|z_v|^2$ 的两个端点求和后相同。再用两个条件期望对振幅的单调性和[振幅格条件](../../traceaxis/slope.md#其余振幅的条件序)。第一式只须用荷表 $z_h\bar z_v$。

因而须在桥上积分这两张单表并分别除以 $p_h,p_h^3$。按[指定链的切口](../../stair/energy.md#两次时间标记与一条额外的桥)，不含逆幂时，积分值为原图相应荷表再加两根实腿 $X_w X_h$ 的矩除以 $a_R$，$X=\sqrt2s^3$，这两根腿只能彼此配对。逆幂只改常数。确实给定整份配对，在 $h$ 至少有一或两次接合属于追加的表（两枚 $z_h$ 不能互配），还留有参数为 $N/2$ 的空槽。余量 $p_h$ 至少含这些量，所需的逆一次、三次矩分别因 $N/2+1>1,\ N/2+2>3$，由 Dirichlet 分配以总重数加一的固定次幂上控。按[局部重数的吸收](../../stair/energy.md#停留时间可带对数权)放大一星，再以两块振幅的负相关分出实腿 $G(w,h)$，与真空抽对其余腿，最后用[半径导数 (8)](../../traceaxis/slope.md#积分两侧的导数)将各二点还原。因 $G(w,h)\lesssim a_R$，得到 (3)。

写 $s_i=d,s_j=D$，令 $B_h=\sum_{z,z'\in E}c_h(z)c_h(z')G(z,z')$。下文 $\lesssim_*$ 允许任意固定小的 $D^\epsilon$ 损失。对 $h=i,j$ 有
$$
 \mathsf E_h A_h\lesssim_* d^3s_h^{-2},\qquad
 \mathsf E_h A_h^4\lesssim_* d^{10}s_h^{-4},\qquad
 \mathsf E_h B_h\lesssim_* d^{10/3}s_h^{-8/3}.                    \tag{4}
$$
前两式是 (3)，用 $G(\mathbf1_E,\mathbf1_E)\lesssim_* d^4$。换成 $E$ 与边长 $O(r)$ 小盒的交，$1\le r\le d$，两式中的 $d$ 可换成 $r$。一、四阶插值给出小盒总量的二阶矩 $\lesssim_* r^{16/3}s_h^{-8/3}$。将 $1+|z-z'|\asymp r$ 的点对用 $O((d/r)^3)$ 座放大小盒覆盖，同乘 $r^{-2+\epsilon}$，再二进求和即得第三式。特别两份大响应分别在各自测度下至多有 $O_\epsilon(s_h^{-1/8+\epsilon})$ 质量，这里前两式也可只损失 $s_h^\epsilon$。

## 两条前缀和共同终点

令 $\mathsf E=\mathsf E_i\otimes\mathsf E_j$，$M=\sum_{z\in E} c_i(z)c_j(z)$。用独立性，先给定一段 $h$，另一段记 $k$，在 (3) 取 $v=\mathbf1_E c_h$，插值得
$$
  \mathsf E_k M^{5/3}\lesssim_*
             s_k^{-22/9} A_h^{11/9} B_h^{2/9}.
$$
对只依赖 $h$ 段的事件 $F$，再用 Hölder 得
$$
 \mathsf E[\mathbf1_F M^{5/3}]
  \lesssim_* s_k^{-22/9}
       \big(\mathsf E_h[\mathbf1_F A_h^{11/7}]\big)^{7/9}
       (\mathsf E_h B_h)^{2/9}.                                   \tag{5}
$$
不加条件取 $h=i$，由 (4) 知 $\mathsf E_i A_i^{11/7}\lesssim_* d^{41/21}$，故
$$
             \mathsf E M^{5/3}\lesssim_* D^{-22/9}d^{5/3}.          \tag{6}
$$
若 $F=\{A_h\le s_h^{9/8}\}$，只用一次矩乘 $s_h^{(9/8)(4/7)}$。代入 (5) 得
$$
 \mathsf E[\mathbf1_F M^{5/3}]\lesssim_*
 \begin{cases}
     D^{-22/9} d^{77/54},&h=i,\\
     d^{17/27}D^{-89/54},&h=j
 \end{cases}
 \ \le D^{-1-1/54}.                                                \tag{7}
$$

最后处理负导数。写 $q=1-T-U$，$r=q_iq_j$，在可用前缀上设 $W_{ij}=rV(t,s)$，其它前缀上设为零。对 $\ell\le |i-j|<2\ell$ 有
$$
                   \mathsf E W_{ij}^{5/2}\lesssim_*
                                e^b\ell^{-6}.                      \tag{8}
$$
确实，用 $g=G_q(i,j),\ k=K_{2,q}(i,j),\ k_3=K_{3,q}(i,j)$，由[两外段的混合导数和 (4)–(5)](../../stair/outer.md#不截中段的一个额外因子)，
$$
    W_{ij}^{5/2}\lesssim (k/r)^{5/2}
              \lesssim k^2g/r^{5/2}\le k_3/r^{3/2}.
$$
这里用了抽对 $k\lesssim g^2$。按[前缀的密度比 (3)](../further/separation.md#在首次公共点前收取密度差)付 $e^b$ 改为同表的两条外段。应用所引 (4) 取 $m=3$、逆幂 $3/2$，两窗都用 $w$，除以 $a_R^2$ 后至多剩 $C K_3(i,j)\lesssim_* \ell^{-6}$，即得 (8)。

在两枚时间标记处分别切路，放开首达与留盒对后段的限制，所得后段质量至多 $G_{1-T}(i,y)G_{1-U}(j,y)$。因前缀不交，两个分母的积恰为 $r$。故按 $y\in E$ 求和，乘上负导数就是以 $W_{ij} M$ 作上界。对固定 $d,D,\ell$，任一只看两段的附加限制 $F$，该档积分由 Hölder 和 (8) 上控为
$$
 C_\epsilon R^3a_R^2 D^\epsilon e^{2b/5}
            \ell^{3/5}\sup_{i,j}
              \big(\mathsf E[\mathbf1_F M^{5/3}]\big)^{3/5}.        \tag{9}
$$
这里 $i$ 有 $O(R^3)$ 个选取，每个 $i$ 至多有 $O(\ell^3)$ 个 $j$，上确界只取本档。

总有 $\ell\lesssim D$。若 $d\le D^{5/6}$，(6) 右侧至多 $D^{-19/18}$（略去任意小幂）。若 $\ell\le D^{3/4}$，(6) 给 $\ell\,\mathsf E M^{5/3}\lesssim_* D^{-1/36}$。若 (1) 最后两个条件任一个失败，用 (7)。因此去掉 (1) 造成的各档费用，至多
$$
   C_\epsilon R^3a_R^2 e^{2b/5}D^{-1/90+\epsilon}.
$$
由于 $D\gtrsim R^{1/16}$，$2b/5=(\log R)/40960$，可以吸收档数及所有任意小幂，得 (2)。

## 共同续接质量和负导数必须同时落在窄区间

设 $l=|i-j|$，$h=G_q(i,j)/(q_iq_j)$（不可用时置零），$W=W_{ij}$，$\rho=1/100$。可以再将 $J'$ 限到
$$
 \boxed{\quad W\ \ge\ D^{-\rho}\frac{D^2}{d\,l^3},
 \qquad D^{-\rho}l^3 W h\ \le\ M\ \le\
             D^\rho (d/D)^{4/3}l\, W^{1/3} .\quad}                \tag{10}
$$
仍有 (2)。尤其在该区间，对充分大的 $R$ 有
$$
 D^{-1/32}\le M\le D^{1/2},\qquad
 D^{-2-1/32}\le W\le l^{-5/3},\qquad
 h\lesssim D^{-16/25}.
$$
作为对照，$\mathsf E M\lesssim_* d D^{-2}\le D^{-1}$（略去任意小幂）。

为证 (10)，除刚才由独立性和 (3) 得到的一阶界，还有
$$
  \mathsf E M^4\lesssim_* (d/D)^4,\qquad
  \mathsf E W^2 h\lesssim_* e^b\ell^{-6}.                          \tag{11}
$$
第二式中 $W^2h\lesssim k^2 g/r^3\le k_3/r^2$，同 (8) 即得。第一式再用 (3) 得 $\mathsf E_j M^4\lesssim_* D^{-4} A_i^2 B_i$。对 $B_i$ 如 (4) 证明中按距离 $r'$ 分档。每一座边长 $O(r')$ 的小盒中，把 $A_i^2$ 乘小盒总量的平方后积分，由 Cauchy 至多为
$C_\epsilon D^\epsilon (d^6 (r')^{10}d^{-4})^{1/2}$。再乘盒数 $O((d/r')^3)$ 及磁核上界 $C_\epsilon D^\epsilon(r')^{-2}$，每档至多 $C_\epsilon D^{2\epsilon}d^4$，求和即得。

若 (10) 的首个下界、第二个下界或最后的上界失败，分别有
$$
 \begin{aligned}
 WM &\le D^{-\rho}D^2 M/(d l^3),\\
 WM &\le D^{-\rho} l^3 W^2h,\\
 WM &\le D^{-3\rho}(D/d)^4 l^{-3}M^4 .
 \end{aligned}
$$
各项取 $\mathsf E$ 后都至多是 $\lesssim_* e^b D^{-\rho}\ell^{-3}$ 的量。按 (9) 的位置数求和，$D\gtrsim R^{1/16}$ 足以吸收 $e^b$。最后 $W\lesssim h^2$ 来自混合导数及抽对，所以
$$
   M\gtrsim D^{-\rho}l^3 W^{3/2},
   \qquad W\lesssim D^{12\rho/7}(d/D)^{8/7}l^{-12/7}.
$$
用 $D^{3/4}<l\le4D$ 及 (10) 的 $W$ 下界，可得所列 $M,W$ 的区间。又
$h\le D^{2\rho}(d/D)^{4/3}l^{-2} W^{-2/3}\le D^{-2/3+8\rho/3}$。
这些都是必要条件，未估计联合满足它们时的积分。

## 未闭合之处

对 $d,\ell\asymp D$，(6) 只给 $D^{-7/9}$，而 (9) 需要比 $D^{-1}$ 更小一个幂次。若能证明对 $E$ 这样的集合 $\mathsf E_i A_i^{11/7}\lesssim_* d^{11/7+\alpha}$，某个 $\alpha<2/21$，则 (5) 已足以节省一幂（按余量相应调小 $b/\log R$）。目前只有 $\alpha=8/21$。独立前缀上的小概率不能直接转给 $\mathcal M$，因为接到同一个终点要重新按 $M$ 加权。即使余项消失，沿宽纪录得到的也只是原页的对数下界，尚未由此否定 $x=1$ 或四点 Wick。

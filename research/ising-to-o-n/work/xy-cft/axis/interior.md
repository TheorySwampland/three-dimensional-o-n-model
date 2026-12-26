# 软峰先读一臂后，另一臂终点处的整行二点

**研究推导，待复核。** 三维最近邻零场临界自由 XY。沿用[软峰环境](../drift/offset.md)的平方半径 $q$、$F^q_{ij}=\sqrt{q_i q_j}G^{J^{\sqrt q}}(i,j)$、普通桥 $\Pi^q$ 及 $a_R=X_R/R^3,D_R=a_R X_R$。取 $D_R\le R^\sigma$，其中模型常数 $\sigma>0$ 充分小。用 $Q_N$ 自由穷竭，先送 $N$ 再送 $R$，误差趋零均指 $\lim_R\limsup_{N\to\infty}$。

## 加权测度与结论

允许[坐标软墙](../drift/offset.md)或[轻微倾斜](tilt.md)，即
$V(w)=\lambda_R\mathbf1_{n_R\cdot w\ge0}$，$n_R\to e_1$。可取 $\lambda_R=\log^2 R/R$、$R^{-1+2\eta}$，或[超线性穿越](../drift/speed.md#一项应用)的 $R^{-1-\delta'}$。从全一平方半径出发运行[根闭迹删除](../drift/soft.md)至时刻一，$q$ 为末态。

固定 $A>a>0$，置
$$
       C_R=\{u:|u|_\infty\le AR,\ u_1\le-aR\},\qquad
       B(u,v)=G(u-v)-G(u-\theta v),
$$
$\theta$ 为关于零层的反射。取 $0\le f_x\le1$ 支于 $C_R$。在 $q$ 上从 $x$ 到 $0$ 读普通桥 $P$，令 $r=q-T(P)$，$T$ 是逐点实际耗时。以下有限正积分保留 $q,P$ 和另一枚端点 $u$，
$$
    \mathcal I(Y)=\frac{\lambda_R}{X_R}\sum_{x,u\in C_R}f_x\,
           \mathbb E\int Y(q,P,u) F^r_{0u}\,d\Pi^q_{x0}(P).
                                                                    \tag{1}
$$
因此 $\mathcal I(1)$ 正是两窗 $f,\mathbf1_{C_R}$ 的软峰读数的均值。第二臂的起点虽然在零层，结论则在它的**终点** $u$ 上测量。定义
$$
       E_s(i)=\frac1{X_R}\sum_{v\in C_R}|F^s_{iv}-B(i,v)|.
$$
有
$$
    \boxed{\quad
       \mathcal I(1)=O_{A,a}(1),\qquad
       \mathcal I\left(E_r(u)+\frac1{R^3}\sum_{i\in C_R}E_r(i)\right)
                     \longrightarrow0 .
    \quad}                                                          \tag{2}
$$
可以在被积量中另乘任意模至多一的读数，包括随格距变化的环境筛选。不要求接触项消失。没有假设 $u$ 到已读臂 $P$ 有任何下界。

令 $B^r=F^r$，则任意固定 $k\ge1$ 有
$$
  \boxed{\quad
  \mathcal I\left(
   \frac1{X_R^k}\sum_{u_1,\ldots,u_k\in C_R}
     \left|\prod_{j=1}^k B^r(u_{j-1},u_j)
                -\prod_{j=1}^k B(u_{j-1},u_j)\right|\right)\to0,
                    \qquad u_0=u .
  \quad}                                                            \tag{3}
$$
特别是可以在另一臂的双副本二访中逐个替换两条内部二点。

## 先在末态图上计算

在 (1) 中补回 $0\to u$ 的第二臂。按[实际时间切口](../../non-gaussianity/intersection/response.md#时间与换终点)，两臂合成一条 $x\to u$ 的普通桥，在 $0$ 处选一次停留中的一个切口，切口积分恰付 $T_0$。因此未加 $Y$ 的固定端读数是 $U^q_0(x,u)/2$。对只读合成路径和切口的量，由[换序 (1)](../drift/soft.md#先取路径或先取环境)可以先在原格读路径，乘 $e^{-V\cdot T}$。固定 $R$ 后可取全空间桥，见[普通桥紧性](../drift/image.md#不损失的方向)。

将第一端移到零，末端记为 $b=u-x$，切口位置 $z=-x$。同一步列上，对所有 $x$ 的切口权之和至多
$$
             \sum_{z}\lambda_R T_z
               e^{-\lambda_R\sum_{w:\ n_R\cdot w\ge n_R\cdot z}T_w}
                             \le1.                                  \tag{4}
$$
并列点先合成一层，再按指数差相加即可。故 $\mathcal I(1)$ 的上极限至多 $X_{2AR}/X_R$，并且若只读平移后的整条路径，所得正测度受
$$
                   X_R^{-1}\sum_{|b|\le2AR}d\mu_{0b}                \tag{5}
$$
支配。若读数还依赖切口，可在保留其蕴含的整条路径事件后应用此界。

先证 (2) 将 $r$ 换成 $q$ 的版本。对任意 $i\in C_R$，
$$
    \frac1{X_R}\sum_{v\in C_R}|\mathbb E F^q_{iv}-B(i,v)|=o(1)
                                                                    \tag{6}
$$
一致成立。事实上均值按[衰减公式](../../non-gaussianity/interior/damping.md#二点和一访)是原图带时间杀死的二点。把路径限在 $Q_{LR}$，$L$ 固定充分大，误差逐对至多 $C a_R/L$，用六面镜像及滑动红外。取固定 $0<\xi<a/4$，在此盒内留于 $w_1<-\xi R$ 的路径不付杀死，达到 $w_1\ge\xi R$ 的路径必穿过全强度杀死的一段厚带。前两种剂量用[穿带](../drift/soft.md#穿过厚带)，较小剂量用[穿越时间](../drift/speed.md#全部区间)，穿带后权重总和可忽略任意多项式。按[单面镜像 (1)](../drift/image.md#结论)在两张面处夹逼，镜像点的移动只付 $O_{A,a}(\xi a_R)$，误差可对 $v$ 在绝对值外求和。再令 $L\to\infty$、$\xi\downarrow0$ 得 (6)。

对每个固定 $u$，用 (1) 对应的偏置
$$
       A_u(q)=\frac{\lambda_R}{2X_R}\sum_x f_x U_0^q(x,u).
$$
若 $\mathbb E A_u<R^{-8}$，直接舍去这样的 $u$，总损失为 $o(1)$，因为行误差一致有界。其余的偏置均符合[任意指定路径后验 (1)](../kelvin/bulk.md#结论)的多项式条件。对 $i,v\in C_R$ 相隔至少 $\xi R$ 的真点逐项应用，得到在 $A_u/\mathbb E A_u$ 概率下
$$
                 \mathbb E_{A_u}|F^q_{iv}-\mathbb E F^q_{iv}|=o(a_R)
$$
一致成立。同一结论对一端 $i$ 固定、另一端按 $R^{-3}\mathbf1_{C_R}$ 求和也成立。于是由 (6)，行的带号和除以 $X_R$ 后绝对均值趋零。对距 $i$ 小于 $\xi R$ 的部分，用
$$
                 (F^q_{iv}-B(i,v))_+\le G(i-\theta v)\le C_a a_R
$$
得到行正部在该处至多 $O(\xi^3)$，故无须将接触部分事先删去。先送格距再令 $\xi\downarrow0$，得到全部行的绝对值结论，对 $i=u$ 亦成立。乘回 $\mathbb E A_u$ 并求和，证得 $q$ 版本。

## 已读一臂的单点代价

令 $M_P$ 为 $P$ 的访问集。对 $r=q-T(P)$，有
$$
  0\le F^q_{iv}-F^r_{iv}
               \le\sum_{w\in M_P}H_{iv}(w),\qquad
  H_{iv}(w)=\langle z_i z_v\bar z_w^2\rangle
$$
右边用全格值。事实上避开 $M_P$ 的步列权只增，余下的质量按单访及 Ginibre 支付。按[远腿幂降](../drift/cone.md)及[一访求和](../drift/image.md#向外移动一面)，取模型常数 $0<\tau\le\epsilon$ 足够小，令
$$
          p_R(b)=G(b)[(1+|b|)^{-\epsilon}+R^{-\tau}] .
$$
若 $P$ 留在 $Q_{LR}$，则
$$
 \begin{aligned}
 \frac1{X_R}\sum_{v\in C_R}(F^q_{iv}-F^r_{iv})
       &\lesssim_L \sum_{w\in M_P}p_R(i-w),\\
          \sum_{|b|\le(2L+2A)R}p_R(b)&\lesssim_{A,L}R^{-\tau}X_R .
 \end{aligned}                                                       \tag{7}
$$
以下先把平移后的整条路径限于 $Q_{LR}$，原坐标可相应放大盒子。由 (5) 及六面估计，舍去质量至多 $C_A/L$；行误差有统一常数上界。在该盒内，
$$
  \mathcal I(|M_P|\mathbf1_{\text{留盒}})
     \lesssim X_R^{-1}\sum_{|b|\le 2AR}\sum_{w\in Q_{LR}}H_{0b}(w)
                   \lesssim_{A,L} X_R.
$$
对 (7) 取 $i$ 的体积平均，合计 $O_{A,L}(R^{-\tau} D_R)$。若 $i=u$，来自 $|w-u|\ge aR/4$ 的部分也已有同一界。

## 在另一端附近保留一次完整远游

对 $|w-u|<aR/4$，平移后仍以 $w$ 表示该点，末点为 $b$。到过 $w$ 以后还要经过切口，其位置距离 $b$ 至少 $aR$。因此由 (4)，这部分在 (1) 的费用至多
$$
  \frac{C_{A,L}}{X_R}
      \sum_{|b|\le2AR}\sum_{|w-b|<aR/4}
       p_R(b-w)\mu_{0b}\{\text{留盒，经过 }w\text{ 后曾离 }w
                                             \text{ 至少 }aR/2\}.   \tag{8}
$$
在第一次到达 $w$ 的入边前切开。以 $s$ 记入边的相邻点，起点即为 $w$ 时补入 $s=w$ 一项。由[任意历史触面界 (4)](return.md#把旧图翻到另一侧)，对以 $w$ 为心、半径 $\lfloor aR/3\rfloor$ 的六面求和，上式的路径质量至多
$$
  C_{A,L}\sum_{s:\ |s-w|\le1}
      \left[a_R G(s)+ R^{-\epsilon}a_R^2
                           \sum_{l\in Q_{LR}}H_{0s}(l)\right].
$$
确实前段参数损失总量至多为该段的访问点数，用一次单访就得到第二项，$s=w=0$ 的补项只须第一项。此处保留整条远游桥，未在它的中间另切。先对 $b$ 求和付 $O(R^{-\tau}X_R)$，再用 $\sum_{s,l}H_{0s}(l)\lesssim_{A,L}X_R^2$，故 (8) 至多为
$$
       C_{A,L} R^{-\tau}(D_R+R^{-\epsilon}D_R^2).
$$
取 $\sigma$ 足够小，送格距再送 $L\to\infty$，证得 (2)。

## 多步内部卷积

令
$$
    k_R(z)=X_R^{-1}G(z)\mathbf1_{|z|\le2AR}.
$$
逐项替换。由 $0\le B,B^r\le G$ 及行和界，如果待换的边前面已有 $j$ 条边，其费用至多是固定常数乘
$$
                  \mathcal I\sum_{i\in C_R} k_R^{*j}(u-i)E_r(i).
$$
零次卷积为在零点的单位质量。把 $E_r$ 分为 $E_q$ 及 (7) 的损失。对第一项，给定 $u$ 的 $A_u$ 偏置下的误差界对 $i$ 一致，且 $\|k_R\|_1$ 有界，故仍趋零。舍去 $\mathbb E A_u<R^{-8}$ 或路径出大盒时同样只付有界的行误差。

第二项先限于上述留盒部分，在 (7) 中将 $p_R$ 截至 $|b|\le(2L+2A)R$，再换成
$$
                    p_{R,j}=k_R^{*j}*p_R.
$$
它仍满足 $\|p_{R,j}\|_1\lesssim_{A,L,j}R^{-\tau}X_R$。且当 $|b|\ge aR/4$ 时，$p_{R,j}(b)\lesssim_{a,A,L,j} R^{-\tau} a_R$。事实上某个卷积因子的位移至少 $aR/(4j+4)$，若为 $p_R$ 即付 $C R^{-\tau}a_R$，若为 $k_R$ 则付 $C R^{-3}$ 并对 $p_R$ 求和。因此远点的估计和 (8) 的近点求和都逐字适用，证得 (3)。这避免丢掉任何近对角的二点质量。

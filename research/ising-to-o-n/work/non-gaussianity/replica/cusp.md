# 用同一条桥上的三荷读数向任意普通外尺度传递

**研究推导，待复核。** 取三维最近邻零场铁磁球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)，先送热力学极限。沿用[真三荷内向比较](majorization.md#假设与结论)的 $z,g_r,b_r,k_r$。以下只在**内端** $r$ 要求该页的假设，包括 W。不在外端或中间尺度要求二荷纪录或振幅匹配。

## 结论

为控制长方体反射的尺度常数，另假设对每个 $1\le d\le r$ 能取 $l\le d/100$，满足
$$
       r/l\le C(r/d)^C ,
$$
而且 $l$ 是共同参数的可积二荷牛顿纪录，或 $l=1$ 时免此要求及 $l\le d/100$。这里的纪录只用于在 $l$ 的固定几何上用[同面三荷多点界](../reconnect/three.md#等距量级的多点)。这份补充条件可由[坏档比例界](decade.md#回到两访)直接取得，所有足够大尺度都可用时也成立。

给定 $C_0<\infty$，若二进 $s\ge r$ 满足
$$
                X_s=\sum_{i\in Q_s}\langle z_0\bar z_i\rangle
                                      \le C_0s^3g_s ,
$$
则在上述内端下有常数 $c,C>0$ 使
$$
                  \boxed{\qquad
                      k_s\ \ge c\, k_r(g_s/g_r)^C.
                          \qquad}                                   \tag{1}
$$
常数可依赖内端假设的各项常数。证明不控制 (1) 中幂的最优值，尚不能据此在高分量数下无条件选出共同纪录。

## 两次切口的换端

先取有限图。$v_i\ge0$ 为任意确定系数。对一条真实普通桥 $\gamma$，记 $T_i$ 为它在 $i$ 的未定标时间，$q=1-T$，置 $\rho_i=v_iT_i$。给四枚非负窗 $a,b,c,d$。以下 $V_q$ 用余图实际半径，按[真实普通链](../traceaxis/active.md#普通链的绝对时间)计质量。置
$$
 \begin{aligned}
     J_{ab;c}&=\int V_q(\rho,c)\,d\mu_{ab}
             =\tfrac16\sum_i v_i\langle z_i^3\bar z_a\bar z_b\bar z_c\rangle,\\
     D_{ab;c,d}&=\tfrac12\int
                 \langle z_\rho^2\bar z_c\bar z_d\rangle_q\,d\mu_{ab}.
 \end{aligned}
$$
显然 $J$ 对三端全对称。$D$ 对两个二元组互换也对称。具体有
$$
 D_{ab;c,d}
    =\sum_{i,j}v_i v_j\big[
           \Pi(ai,ij,jb,ic,jd)+\Pi(ai,ij,jb,id,jc)\big],            \tag{2}
$$
其中 $\Pi$ 表有编号的指定配对总质量。切开原桥的两次访问并对时间次序求和，第二种次序交换 $i,j$，抵消 $1/2$。同一位置也必须保留两种次序。于是重接可得
$$
            D_{pp;W,W}=D_{WW;p,p},\qquad
            D_{pW;W,W}=D_{WW;p,W}.                                 \tag{3}
$$

[固定平面半径的双角比较 (2)](../reconnect/cluster.md#固定半径的两窗双角比较)给
$$
       J_{ab;c}^4
           \le 4 V(a,b)
            \left(\int V_q(\rho,\rho)d\mu_{ab}\right)
            \left(\int V_q(c,c)d\mu_{ab}\right) D_{ab;c,c}.         \tag{4}
$$
确实给定桥，再给定余图第三至第 $N$ 轴的坐标，留下前两轴的零场角图。在角图对 $\rho,c$ 用所引不等式，在联合积分上给三个因子及常数一用四次 Hölder。两窗同号平方的余图期望等于两个互异实色各取一根到对侧的磁积期望的两倍，故系数如上。这里 $\rho$ 可由已读路径任意确定。

## 窗和计费

取 $\Lambda=g_r/g_s\ge1$。以下常数指数 $C$ 可逐行增大。选择一枚支在严格正卦限的光滑非负概率密度 $\psi$，支撑是 $(3,2\epsilon,\epsilon)$ 附近的一座小球，半径小于 $\epsilon/8$。$\epsilon>0$ 充分小，只依 $C_0$ 及模型。取
$$
      p_i=\frac{\psi(i/r)}{r^3\sqrt{g_r}},\qquad
      W_i=\frac{\sqrt{g_r}\,\psi(i/s)}{s^3g_s},\qquad
      v_i=\frac{\chi(i/r)}{r^3\sqrt{k_r}},
$$
$\chi$ 光滑非负、非零，支在 $Q_{\epsilon/100}$。则在 $v$ 支撑上有
$$
     V(i,p)\asymp V(i,W)\asymp\sqrt{g_r},\qquad
     V(p,p)\lesssim1,\quad V(W,W)\lesssim\Lambda .
$$
外窗比较由[普通磁比较下的轴邻域](../arrival/distant.md#内外磁窗)得到。内窗用普通牛顿极限。由[真三荷取等](transverse.md#结论)，有 $J_{pp;p}\gtrsim1$，因为 $v$ 支撑上 $p$ 的归一化势有正底。由[逐枚交错](majorization.md#交错后的乘积比较)，固定每个 $i$，三根的和不小于二根的和，后者不小于一根的值，即
$$
    \frac{3\langle z_i^3\bar z_p^2\bar z_W\rangle}
              {\langle z_i^3\bar z_p^3\rangle}
                                \ge\frac{V(i,W)}{V(i,p)}.
$$
因此 $J_{pp;W}\gtrsim1$。允许在下文先对充分大的有限体积使用这些上、下界的常数倍。

取 $a,b,c$ 为 $p,W$ 中任意几枚。(4) 右边除最后一因子外均至多 $C\Lambda^C$。第一因子来自普通两点界，含 $V_q(c,c)$ 的积分是两条普通桥的质量，用实色四点上界即可。含 $\rho$ 的积分用下一节的两点估计。故
$$
                        D_{ab;c,c}\gtrsim\Lambda^{-C} J_{ab;c}^4 .   \tag{5}
$$

## 两个标记的短距增益

在 $\mu_{ab}$ 上固定桥，在余图读每点实坐标的绝对值，另在第一、第二实色分别开独立的条件 Ising 团簇。给定全部这些资料以后，每根轴上各块独立取符号。实色仍含 $\sqrt2$ 倍实际半径。对任一轴的块 $D$，用 $y_i$ 表该轴绝对值，$w_D(h)=\sum_{i\in D} h_i y_i$。对所选的两轴 $Y,Z$ 及 $h=p,W$ 写
$$
 H_E^{Y,h}=\sum_{i\in E}\rho_i y_i w_{D_i}(h),\qquad
 S^{Y,h}=\sum_D w_D(h)^2.
$$
另一色同样定义。令 $H_E,S$ 分别为四种读数的和，$H$ 表全域的和。以 $\mathbb E_*$ 表桥及上述资料的未归一积分。于是
$$
       \mathbb E_* H^{Y,c}=J_{ab;c},\qquad
                   \mathbb E_* H^{Y,c}H^{Z,d}=D_{ab;c,d}.
$$
第二式由独立符号及两种时间次序的对称性得到。固定桥时也可直接用 $\langle Y_\rho Y_c Z_\rho Z_d\rangle_q=\frac12\langle z_\rho^2\bar z_c\bar z_d\rangle_q$。

取 $i,j$ 在 $\chi$ 支撑内，$d\asymp 1+|i-j|_\infty$。使用[两访中心化差](../reconnect/third.md#把接线读成中心化局部词)
$$
      U=\Re(z_i^3\bar z_j^3-\zeta_i^3\bar\zeta_j^3),
$$
其中 $\zeta$ 所在平面垂直于 $X=S^1$，$z$ 所在平面包含 $X$。给定任意固定正偶数 $m$，有
$$
    0\le\langle U X_{p+W}^m\rangle
          \lesssim_m \Lambda^{m/2} k_r (r/d)^{3+\delta-1/2}.
                                                                    \tag{6}
$$
两处三荷全部互接时两份相消。其余每个接法在第一份中非负，在第二份中为零，同一中心内部自配为零。$d\ll r$ 时，在距 $i$ 为 $10d$ 的六张近镜面用内向假设，再以[远反射传播](../../continuity/prediction.md#结论)传至 $i,j$ 与两座普通窗之间的坐标面，付 $O(\sqrt{d/r})$。普通磁矩按 $\Lambda^{m/2}$ 收费。$d$ 与 $r$ 可比时，在固定比例间隙用[分离三荷上界](../reconnect/three.md#等距量级的多点)控制反射平方。$i=j$ 仍按两组各三枚标号读取。

取 $m=2$ 后，(6) 正控制 $\int T_i T_j V_q(i,j)d\mu_{ab}$，故求和给 (5) 所需估计。取 $m=4,6$ 后有
$$
                   \mathbb E_*[(1+S)H^2]\lesssim\Lambda^C .         \tag{7}
$$
确实放开块内指定的同块关系时，每块原来腿数都是偶数，所以可先按符号平均用相应实际磁词上控。再放开余图中的实色限制，切开原桥的两个标记。所得每处恰有三枚标签，切开的一根外端在每组，且没有组内自配。故在 (6) 中都以严格正的固定系数出现。对每档 $d$ 至多 $C r^3d^3$ 对，$1/2-\delta>0$ 给可和性。

按边长 $\eta r$ 分胞，$0<\eta<1/10$，用半开实立方体与格点相交，令 $P=\sum_E H_E^2$。在 $S\le L$ 时对同一轴的块作 Cauchy，再按[局部平方和](vanishing.md#短距只在二阶出现)放开限制，得
$$
   \mathbb E_*[\mathbf1_{\{S\le L\}}P]\lesssim
                  L\Lambda^C(\eta+r^{-1})^{1/2-\delta}.
$$
事实上本页 (7) 逐项只需 $m=4$，还可直接去掉 $\{S\le L\}$ 得同阶上界，不含 $L$。下文使用这个较强形式。

## 三个分离标记

若 $\eta r\ge1$，则
$$
   \mathbb E_*\sum_{E_1,E_2,E_3\ {\rm 两两不相邻}}
                               H_{E_1}H_{E_2}H_{E_3}
                         \lesssim\Lambda^C\eta^{-C}.                 \tag{8}
$$
相邻包括自身及闭包相交的胞。仍先放开块的要求和实色，切开原路的三枚时间，故只需上控三处各三枚真实标签与五枚普通外腿。以 $i,j,k$ 表三个真点。用互异共纵轴零向量 $u,v,w$ 的三次幂，普通腿用 $X$。所有目标收缩系数严格正，故只需
$$
     \left|\langle (u\cdot\mathbf S_i)^3(v\cdot\mathbf S_j)^3
                     (w\cdot\mathbf S_k)^3 X_{p+W}^5\rangle\right|
                      \lesssim \Lambda^C\eta^{-C}k_r^{3/2}.         \tag{9}
$$
以下说明对 $\eta$ 的幂依赖。

选三点坐标极差最大的轴为第一空间轴，用此轴上的两个相邻间隙中较大的一个，把某一点 $i$ 单独分开。若 $j-k$ 有一根横向坐标的模至少 $\eta r/8$，第一分面法向 $n$ 直接取第一轴，$m$ 取该横轴，$q_*$ 取另一横轴。否则 $j-k$ 的第一坐标模至少 $\eta r$。用
$$
   n=e_1\pm e_2,\qquad m=e_1\mp e_2,\qquad q_*=e_3 .
$$
选择符号让 $i-j$ 的第一坐标差不被第二坐标抵消。因 $j,k$ 的第二坐标差小于 $\eta r/8$，仍有 $c\eta r$ 的分隔。两种选择下 $n,m,q_*$ 正交，$|m\cdot(j-k)|\gtrsim\eta r$。所取外窗在各带号坐标或两坐标和差下都离中心有 $c_\epsilon r$ 以上间隙，且两窗落在同一侧。故关于法向 $n$ 的中间整截距面作反射 Cauchy 后，全部普通腿只在一组。若 $\eta r$ 有界而无足够格点余量，直接用自旋有界、磁矩和 $k_r\gtrsim r^{-3-\delta}$，(9) 仍成立。

高荷组中若有两处，先在反射范数内用[零向量张成](vanishing.md#三枚三荷的分离费用)把它们化为同一平面上的 $z_j^3\bar z_k^3$ 的有限线性组合。单处也可在一个平面读。在有普通腿的一组反射平方内，再用法向 $q_*$ 的面分开普通腿及高荷。普通矩由 $V(p+W,p+W)\lesssim\Lambda$ 控制。这次法向与首次法向正交，故高荷及全部镜像的 $q_*$ 坐标保持近中心，普通腿及其镜像一致在另一侧。若还有两处高荷的复制，在 $m$ 方向用它们投影中点附近的面再作反射 Cauchy。各次反射后只剩从**一处**同平面三荷沿至多三根正交轴复制的长方体，各边至少 $c\eta r$。收缩各边至同一枚 $l\lesssim\eta r$ 的固定倍数，只会增加相应反射平方。面对角面按截距奇偶类缩短，详见[长方体缩边](../radiallaw/cubic.md#一枚远腿的中间尺度)。按本页的补充条件取 $d$ 略小于 $\eta r$ 的固定倍数，便可取 $r/l\lesssim\eta^{-C}$。在 $l$ 上每个角只付
$$
              C\sqrt{k_{\lfloor c l\rfloor\vee1}}
                      \lesssim \eta^{-C}\sqrt{k_r},
$$
由同面分离上界及内向比较。$l=1$ 直接用自旋有界。依次开方回代得 (9)。对位置求和及原路的六种次序求和，得到 (8)。

## 从两访积回到一访

令 $\kappa=1/2-\delta>0$。若 $\eta r\ge1$，对于 $K\ge1$，由 (7) 的分胞估计和 (8) 有
$$
   D_{ab;c,d}\le K J_{ab;c}
                   +C\Lambda^C(\eta^\kappa+K^{-1}\eta^{-C}).         \tag{10}
$$
确实 $H\le K$ 时保留 $H^{Y,c}$，费用至多第一项。对 $H>K$，相邻胞乘积和至多 $27P$。若 $H^2\le C_1 P$，也直接使用 $P$ 的界。否则取 $C_1$ 足够大，任两胞及其相邻胞的总读数至多 $\sqrt{54 P}<H/2$。因此每个不相邻乘积都可乘上另外一枚与两者都不相邻的读数之和，再付 $2/K$。按 (8) 得 (10)。

若 $\eta r<1$，有确定性上界 $H\lesssim r^C\Lambda^C$。这是因为 $\sum_i v_i\lesssim k_r^{-1/2}\lesssim r^{(3+\delta)/2}$，所有停留不超过一，普通端总权至多 $C\Lambda/\sqrt{g_r}$，且 $k_r\le6g_r^3$。此时直接用 $D_{ab;c,d}\lesssim\eta^{-C}\Lambda^C J_{ab;c}$。

取 $\eta$ 为 $J_{ab;c}\wedge1$ 的充分小正次幂再乘小常数，$K$ 取 $(J_{ab;c}\wedge1)^{-1/2}$。因此对某个固定 $\xi>0$，
$$
              D_{ab;c,d}\lesssim\Lambda^C
                                     (J_{ab;c}\wedge1)^\xi .        \tag{11}
$$
$J_{ab;c}\ge1$ 时直接用 (7)，为零时由正性即可。上述估计涉及余图的地方都在有限图上作，最终的 $D,J$ 按 (2) 是有限个指定桥配对的和。也可先对每个固定的 $\eta,K$ 取热力学上极限再优化，使用 (5)、(10) 时只需追踪有限多份非负有界质量的共同聚点。

## 两次使用

现在由 $J_{pp;W}\gtrsim1$、(5)、(3) 及 (11)，依次有
$$
 \begin{aligned}
       D_{WW;p,p}=D_{pp;W,W}&\gtrsim \Lambda^{-C},&
                 J_{WW;p}&\gtrsim \Lambda^{-C},\\
       D_{WW;W,p}=D_{pW;W,W}&\gtrsim \Lambda^{-C},&
                 J_{WW;W}&\gtrsim \Lambda^{-C}.
 \end{aligned}
$$
第二行用 $J_{pW;W}=J_{WW;p}$。在每个 $i$ 与 $W$ 之间，以第一坐标、距 $i$ 为 $s/2$ 的镜面反射。真三荷付 $\sqrt{k_s}$，三枚 $W$ 腿按普通六阶付 $C\Lambda^{3/2}$。故最后一项至多 $C\Lambda^{3/2}\sqrt{k_s/k_r}$，即得 (1)。

这里各段只做有限步下界，不把依赖 $\Lambda$ 的幂误作匹配振幅时的精确指数。后一种情形另见[三次方传递](cube.md)。

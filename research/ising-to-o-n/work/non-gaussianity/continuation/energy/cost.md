# 在两条完整桥的同图律下积分异点配分增益

**研究推导，待复核。** 固定整数 $N\ge3$。沿用[异点导数](radial.md)的有界度、有界边强零场铁磁球面图，初始各点半径为一。用 $z=s^1+\mathrm i s^2$，$G_{ij}=\langle z_i\bar z_j\rangle$，$K_m(i,j)=\langle z_i^m\bar z_j^m\rangle$。指定桥用[绝对时间 (4)](../../traceaxis/active.md#普通链的绝对时间)的复色单位。取非负同窗 $f$，归一 $\langle z_f\bar z_f\rangle=1$，$\Pi_2$ 是两条 $f\to f$ 的同图指定配对，质量 $1-d\in[1/3,1]$，归一为 $Q$。这是[配分差](../meeting/pressure.md)的同一对概率律，实窗换成复色时权除以 $\sqrt2$。

## 按两个活动点计费

设 $I_t,J_s$ 分别为两桥于实际时间 $t,s$ 的位置，$q(t,s)$ 是只扣两条前缀得到的平方半径。各时间积分取各自全时段。对 $i\ne j$ 定义非负随机量
$$
   L_{ij}=\int\!\!\int\mathbf1_{\{I_t=i,J_s=j\}}
          \left|\,\partial_i\partial_j\log Z(q(t,s))\,\right|\,dt\,ds .
$$
这里 $Z$ 是方向配分。用两条实际前缀替代沿全时间表的等比例插值。两次微积分基本定理给出同一 $W_{\rm part}$，且同点混合项非正，见[同点导数](../meeting/pressure.md#将正增益定位到不同格点)，故
$W_{\rm part}\le\sum_{i\ne j}L_{ij}$。逐对分配一般依赖于插值方式。

写
$$
        H_{ab}=\langle z_a z_b\bar z_f^2\rangle,\quad
        A=H_{ii}+H_{ij}+H_{jj},\qquad B=\sqrt{H_{ii}H_{jj}} .
$$
有以下逐对上界，均不要求 Wick 反设或空间尺度条件。
$$
 \boxed{\begin{aligned}
  \mathbb E_Q L_{ij}
       &\lesssim \min\big\{ B^2,\ B^{3/4} A^{3/4}
                            G_{ij}^{2/3} K_2(i,j)^{1/12} \big\}
                                      && (N\ge3),\\
  \mathbb E_Q L_{ij}
       &\lesssim B^{3/4} A^{3/4} K_2(i,j)^{7/12} K_3(i,j)^{1/6}
                                      && (N=3,4).
 \end{aligned}}                                                       \tag{1}
$$
第二行也适用于已知 $|\partial_i\partial_j\log Z(q)|\lesssim U_2(q)$ 的点对，只需在两条前缀所见的表上成立。$U_m(q)=\langle z_i^m\bar z_j^m\rangle_q/(q_iq_j)^m$，下标 $q$ 的自旋含实际半径。

注意第一行中一荷、二荷的指数。下文由 $U_1^4\lesssim U_2$ 插值，一阶到 $4/3$ 阶的权为 $8/9,1/9$。第二行由 $U_2^{5/2}\lesssim U_3$ 插值，权为 $7/9,2/9$。这两行既保留了续接两条桥的质量，又对当前图的导数取了绝对值。

## 后两臂的四阶矩

把两条桥分别在被积分的停留内切开。先读前两臂 $f\to i,f\to j$，同表未归一测度记为 $\Lambda_{ij}$，$q$ 为它们留下的余图。两条后臂的质量为
$$
           h(q)=\tfrac12\langle z_i z_j\bar z_f^2\rangle_q ,
$$
因为两种配对等权。拆开停留的 Jacobian 为一。故
$$
 (1-d)\mathbb E_Q L_{ij}
         =\int h(q)\,|\partial_i\partial_j\log Z(q)|\,d\Lambda_{ij}.
                                                                    \tag{2}
$$
其中
$$
   \boxed{\quad \int h\,d\Lambda_{ij}\lesssim B^2,\qquad
                   \int h^4\,d\Lambda_{ij}\lesssim B^3 .\quad}       \tag{3}
$$
首式左端是 $\int T_i^1T_j^2 d\Pi_2$，由[同号两标记](../scales/groups.md#盒平均和例外表)即得。

对任一给定的 $q$，先取第一平面的振幅，再看条件角图。对 $P=z_i z_j\bar z_f^2$ 用[双角式 (1) 后的一般形式](../../slow/angle.md#有限图)，得
$$
    16 h^4 \le \langle P^2\rangle_q\,\langle|P|^2\rangle_q .
$$
为在同一张表中合并两项，须在条件角图上先合并再平均。具体地，用帽号表条件角平均。因为各项非负，$\widehat{|P|^2}\le q_iq_j\widehat{|z_f|^4}$。而
$$
         \widehat{P^2}\,\widehat{|z_f|^4}
                       \le\widehat{P^2 |z_f|^4}
$$
由 XY 余弦 Ginibre，展开窗后 $|z_f|^4$ 的每项与其共轭等权，和、差荷在求和后相同。因此对条件版本取 Jensen，
$$
       16h^4\le q_i q_j\langle z_i^2 z_j^2\bar z_f^4 |z_f|^4\rangle_q .
$$
舍掉 $q_iq_j\le1$，接回前两臂，给 $i,j$ 端各正号，$f$ 端各负号。放开配对只增加非负项，故
$$
       16 \int h^4\,d\Lambda_{ij}
               \le \langle z_i^3 z_j^3 z_f^2\bar z_f^8\rangle .
$$
对 $F(a)=\langle e^{\bar z_f+z_a}\rangle$ 在 $a=0$ 用[同号偏导负相关](../../reconnect/pin.md#钉点后的同号源)。右端为 $8! F_{iiijjjff}(0)$。可把这张导数表分成 $iii,jjj,f,f$ 四组，上控为各组的乘积。$F_f=1$，而 $F_{iii}\le F_{ii}^{3/2}$，因为连续添加同号腿的比值不增，且 $F_{ii}=H_{ii}/2$。有零值时用连续性。这给 (3)。此步骤中 $h$ 是两条指定后臂的共同质量，不能把它换成余图两单臂质量的乘积。

## 三种当前图的荷

用[两点直达线 (6)、(8)](../../replica/through.md#另一组指定桥全部连同一对点)有
$$
             \int U_m\,d\Lambda_{ij}\lesssim A K_m(i,j)
                              \qquad (m=1,2,3).                      \tag{4}
$$
另有
$$
               U_1^4\lesssim U_2,\qquad U_2^{5/2}\lesssim U_3,
                     \qquad U_m\lesssim1 .                          \tag{5}
$$
(5) 是[补满两端 (1)、(3)](endpoint.md)的结果。对第一行的第二项，由[一荷上界 (1)](radial.md#不相邻时的双重积分)和 Hölder，
$$
 (1-d)\mathbb E_Q L_{ij}
 \lesssim \left(\int h^4 d\Lambda_{ij}\right)^{1/4}
            \left(\int U_1^{4/3}d\Lambda_{ij}\right)^{3/4},
        \qquad U_1^{4/3}\lesssim U_1^{8/9}U_2^{1/9}.
$$
代 (3)、(4) 即得。第一行的 $B^2$ 用 (3) 首式和 $U_1\lesssim1$。若可以用二荷上控，改为
$$
              U_2^{4/3}\lesssim U_2^{7/9}U_3^{2/9}
$$
即证第二行。对三、四分量，所需导数界来自[振幅的两种符号](../../slow/edge.md#一对真实边)和[两星积分](radial.md#二荷幂比较需要什么)，后者允许任意弱的直接边。

## 宏观距离上的后果

取[周期磁化率端点和选态](../scales/README.md#模型与反设)。$g_R=G_{0,Re_1}$，$b_R^2=K_2(0,Re_1)$，此处二点取无限态。沿任一宽纪录 $b_l\lesssim(R/l)^\rho b_R$，$1<\rho<3$，取非负非零光滑紧支体窗采样，作前述归一。充分大有限偶周期图上，对固定 $C,c>0$ 有
$$
 \boxed{\begin{aligned}
 \mathbb E_Q\sum_{\substack{i,j\in Q_{CR}\\ |i-j|\ge c R}} L_{ij}
 &\lesssim R^6 b_R^{11/12}g_R^{17/12}   && (N\ge3),\\
 \mathbb E_Q\sum_{\substack{i,j\in Q_{CR}\\ |i-j|\ge c R}} L_{ij}
 &\lesssim R^6 b_R^{29/12}g_R^{3/4}     && (N=3,4).
 \end{aligned}}                                                       \tag{6}
$$
距离取最大范数。确实 $B\lesssim b_R$，由[远端平均 (2)](../../twoplane/average.md#结论)及[普通增长](../../twoplane/regular.md#结论)，宽纪录指数可先增至 $3/2$ 以上。用大盒指标乘常数支配光滑窗即可，该处二荷包络在固定倍率上可比。窗支撑可以包含 $i,j$。又 $A\lesssim g_R$，用同号两次偏导比较 $H_{ij}\le2G_{if}G_{jf}$ 和盒和上界。由轴向支配与固定倍率可比，$G_{ij}\lesssim g_R$，$K_2(i,j)\lesssim b_R^2$。同号源对数凹性给 $K_3(i,j)\lesssim K_2(i,j)^{3/2}$，如 (3) 中对三次导数的估计。将这些量代回 (1)，即得 (6)。

例如 $N=3,4$ 且 $x=\limsup\log_R X_R<21/19$ 时，(6) 第二行趋零。因为 $b_R\lesssim g_R\lesssim X_R/R^3$，右侧至多 $C R^{6-(3-x-o(1))19/6}$。可以把距离的下截断减小到 $R^\theta$。对 $1<\lambda<3-x$，$G_{ij}\lesssim (1+|i-j|)^{-\lambda}$，所有 $1\le l\le R$ 的距离档有
$$
        \mathbb E_Q\!\sum_{\substack{i,j\in Q_{CR}\\l\le |i-j|<2l}}
             L_{ij}
            \lesssim R^{3-3\lambda/2} l^{3-5\lambda/3}.
$$
取 $36/19<\lambda<3-x$，只须
$(3-3\lambda/2)/(5\lambda/3-3)<\theta<1$
就能对 $l\gtrsim R^\theta$ 求和得到小阶量。若 $x<21/19$，这给出**慢增长分支**上的远项控制。没有由 (6) 得到 $x>3/2$ 时的小阶量，也没有控制较短距离的总贡献。这里不能把已控制的距离范围直接接到[对数尺度的增益要求](../scales/interval.md#共同点少时必须出现多远的正增益)上。

## 整条路径上的依概率估计

实际上在 $N=3,4$ 和上述 $\lambda,\theta$ 下，无须宽纪录，任意趋于无穷的 $R$ 都有
$$
 \boxed{\qquad
   \lim_{R\to\infty}\limsup_{\rm vol}
      Q\!\left(\sum_{|i-j|\ge R^\theta} L_{ij}>\eta\right)=0
                   \qquad(\eta>0).
       \qquad}                                                       \tag{7}
$$
在周期图上距离取最短周期距离。先固定 $C$。在 $Q_{CR}$ 内以 $a_R^2=X_R/R^3$ 替代宽纪录上的 $g_R$。实际归一化窗有 $\|f\|_\infty\lesssim 1/(R^3 a_R)$，$G_{if}\lesssim_C a_R$，由[方差单位](../../../continuity/endpoint.md#方差单位和场)和固定倍率盒和比较。因而 $A,B\lesssim_C a_R^2\lesssim_C R^{-\lambda}$，无需二荷纪录。逐档和上界不变。

再证省去外部的概率误差一致可小。对单桥用[实配对路的触面比较 (6)](../../../continuity/real-wick.md#反射图和二阶球谐)。单一开路给两外腿的内积常数，按 $z,\bar z$ 或按点积读路只差 $2/N$，限制是否触面仍如此。越出大盒必须碰到六个格点面之一，每面和周期对面组成反射固定集，周期取得远大于 $CR$。实配对比较将触面质量上控为两端之一作镜射的二点。设 $C$ 比端窗支撑半径的固定倍数还大。由[轴向衰减 (6)](../../../continuity/prediction.md#逐点的尺度比较)及 $g_R\lesssim a_R^2$，取热力学上极限，得到
$$
 \limsup_{\rm vol}\Pi_1(\text{出盒})
          \lesssim \|f\|_1^2\,g_{\lfloor CR\rfloor}\lesssim C^{-1}
$$
其中右侧的窗可取热力学归一。由[多桥边缘 (4) 的证明](../meeting/sets.md#同图的多条桥近似延拓前两条)，$Q$ 一条边缘相对单桥的密度是 $U/(1-d)$，$\int U^2 d\Pi_1\lesssim1$。于是两条中有一条出盒的概率至多 $O(C^{-1/2})$。在盒内用 Markov 不等式，先送 $R$ 再送 $C$ 即得 (7)。这并不给盒外期望的一致可积性。

# 将二荷加权的终点转换为实际终点

研究推导，待复核。取[复制端点后的任意弱桥](replica.md#结论)的设定，完整倍率趋于无穷，仍用 $H,h,\Pi,B,\mathcal T$，终点密度的极限为 $h_*$。以下 $x$ 同时用作定标位置，$dx$ 表格胞计数。沿原始试验的共同极限，

$$
           \boxed{\qquad a=\alpha h_* .\qquad}                      \tag{1}
$$

这把[全部有序矩 (9)](replica.md#任意停止之后重新开始)的无初始筛选读数化为真实磁链。若测度允许任意初始图与外端的混合，可逐份使用，或对每个固定反例列取子列排除。下面重点是从一访比较中恢复**普通**终点的质量。单张表的二荷读数以 $\alpha_x$ 为比例，普通读数以 $l_x$ 为比例，不假设二者在每一点可比。

## 一个缩小的壳

取紧支于 $1<|v|_2<2$ 的光滑非负概率密度 $\varphi$，置
$$
   \varphi_s(v)=s^{-3}\varphi(v/s),\quad
     k_x(y)=\varphi_s(y-x),\qquad I_s=\int \varphi_s G .
$$
取一列二进 $s\downarrow0$ 使 $G(s/8)\lesssim G(s)$ 及 $\int_{Q_{8s}}G\lesssim s^3 G(s)$。例如最大化 $s^\sigma G(s)$，$2-\tau<\sigma<2$，先固定二进小上限。由轴向对数凸及磁历史即可。则
$$
      I_s\asymp G(s)\gtrsim s^{-1},\qquad
                   \sup_{x,y}L_{k_x}(y)/I_s\lesssim1 .
$$
记 $\mathcal T$ 与 $B$ 的共同极限仍用原字母。令
$$
                        Z_s=\mathcal T(k_B)/(\alpha I_s)
$$
其中可先取 $\varphi$ 径向。对任意非负连续紧支的 $f$，在终点支撑有固定余量的内区，
$$
                     \sup_s\int f(B) Z_s^2\,d\Pi<\infty.            \tag{2}
$$
这是[二访式 (1)](replica.md#结论)，按 $x$ 第一标记、$y$ 第二标记，$G(x-y)$ 与壳卷积至多 $C I_s$，另一段 $G(y-B)$ 的壳平均为 $I_s$，$\int a(x)dx$ 局部有限。每个 $s$ 先固定再取极限，因此格点上的高矩无需在所有内比例同时一致。

## 随机根闭迹与两种损失

固定一个非负连续紧支 $v$，记 $E_\theta=\exp[-\theta\mathcal T(v)]$，$\theta>0$ 固定。按[根闭迹衰减 (6)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#时间衰减)在 $\mathcal J$ 上用速率 $\theta v/M$，得余图 $p$，记其外端响应 $h_x^p$。在 $x$ 的固定测量盒上有
$$
 \begin{aligned}
  \lim_s\limsup_R\int
    \mathbb E_p\!\left|
        \frac{U_x^p(k_x,k_x)}{2 b g I_s^2}-\alpha_x\right| dx &=0,\\
  \lim_s\limsup_R\int_{x\ {\rm 核心}}
     \frac{\mathbb E_p[F^\infty_{x,k_x^\natural}-F^p_{x,k_x^\natural}]}
                        {g I_s}\,dx &=0,\qquad
        k_x^\natural(y)=k_x(y)\mathbf1_{\rm 核心}(y)\,\frac{\alpha_y}{l_y}.
 \end{aligned}                                                       \tag{3}
$$
窗下标按格胞体积归一，$U,F$ 均含原始半径或其相应剩余值，未除 $g,b$。本页核心选在[带权弱端](carrier.md#用同一个局部普通端单位)和[特殊荷权](weight.md#结论)的共同核心内，$l_x\ge R^{-\zeta}$。必要时把普通行误差大的点再以固定负幂比例删除，$\zeta$ 可预取充分小。

第一式的原始图结论由[单根秩一](flank.md#给定表的窗口)与[改图损失](margin.md#结论)。衰减损失用 $1-E_\theta\le\theta\mathcal T(v)$，故由一条内桥在 $x$ 的时间及另一标记的乘积控制。其有序和在改图与完整图给相同极限，因[单表展开 (4)](clasp.md#给定表的时钟系数)及[近链比较](margin.md#沿所有近链保留余图)，或对两次序求和直接用含两根二荷的角词并扣去余真空。小对角按[内桥时间](spine.md#给定表的近链与磁窗碰撞)舍去。用[行平均 (2)](clasp.md#结论)后，损失上极限至多
$$
           C\theta\iint G(x-y)\,v(y)\,
                              L_{k_x}(y)/I_s\,dxdy .
$$
固定 $x\ne y$ 时分式趋零，局部可积支配即可。移动窗只在固定 $s$ 时用有限连续网。

第二式先说明 $F^\infty-F^\mathcal J$。不带两处权时，普通窗由[等比例自由盒 (1)](wall.md#结论)有 $F^{\rm free}_{x,k}=l_x v_x+o(g)$ 的空间绝对平均，误差是负幂乘 $g$，先用固定分离盒。实际 $v_x$ 与 $g L_k(x)$ 的相对差在自由大盒倍率趋于无穷时趋零，用[过点面 (3)](mirror.md#放大固定倍数)逐点后再平均。把误差从表平均换到单表，用[普通行切线](carrier.md#用同一个局部普通端单位)。两端相对同一普通因子的版本也成立，简述如下。按该文的[邻步行列式 (3)](wall.md#在中间距离作辅助)与望远镜，**不先平均另一端**，已得
$$
 \operatorname{Av}_{x,y}\lambda
   |F^{\rm free}_{xy}
      -l_x\operatorname{Av}_{u\in x+Q_{R^{1/1000}}}F^{\rm free}_{uy}|
                       \lesssim R^{-c}g
$$
于任意分离盒对。对另一端再用一次，位置放宽固定比例，正矩与插值允许乘 $l_x$。以两项之和作切线上盖，用普通大窗及小窗 $l_i$ 均值、[格胞乘积的同一换序](ledger.md#将误差放在一张表上)得单表负幂版。最后的双小窗平均由[自由盒小窗下界 (4)](mirror.md#典型表上任意外部删弱)给真实二点的 $1-o_L(1)$ 比例下界。故可乘 $\alpha_y$ 及除 $l_x l_y$ 后仍作格胞平均，先取小 $\zeta$，固定 $s$，后送完整倍率。该论证还给出在固定正间距窗上普通端的定标相对损失可在任意两种符合小盒条件的端权下取平均。

衰减普通对的损失用同一不等式，费用由两端加权普通桥的一访给出。因为一访本身就是正三点，所需的上界直接以完整图代替 $\mathcal J$。在 $x,y$ 是这条桥的两端、$z$ 为标记时，生成的角词为
$$
        \frac{U_z^\infty(x,y)}{2 b g l_y}\,\alpha_y ,
$$
在 $x,y$ 核心上计算。$z$ 与 $x,y$ 分离时，用[乘积格胞 (1)](ledger.md#结论)，其中 $\alpha_y$ 另取一座在这些位置之外的普通窗定义。这种改定义只差 $o(1)$ 于一阶，亦可从头使参考窗离开全部测量区域。$\alpha_y$ 中 $y$ 作为二荷出现一次且在第一因子作普通端。两参考普通腿可从一开始取两只彼此分离的窗，用[一访体积](flank.md#给定表的窗口)中交叉项的版本。故在分离域极限为 $\alpha^2 G(x-z)G(y-z)$。


近 $z=x,y$ 的部分仍可删去。为此在[弱桥时钟](mass.md#结论)的近链版本把起点取为 $y$ 处的 $\mathbf1_{\rm 核心}\alpha_y/l_y$，终点 $x$ 用未定标普通腿。确认其使用条件。此起点混合的 $h_t$ 在核心点上至多 $C g l_t$，因为[普通端因子和行误差 (3)](carrier.md#用同一个局部普通端单位)与 $\alpha$ 的小盒条件。总量 $H\asymp n g$，由两只分离正窗和 $\alpha$ 的小盒平均。任意多项式稀疏的 $E$ 也有 $h(E)\le C R^{-c}H$，确实在求和时把 $y$ 作行端，$F^\infty_{yt}$ 换成 $l_y l_t G(y-t)$，总误差以 $R^\zeta\max\alpha$ 支付，主项按普通近距行和及 $\max l_t\le R^{o(1)}$。这就是[近窗混合](spine.md#给定表的近链与磁窗碰撞)所需的两条，故可用最大胞时间。固定 $s$ 的壳窗系数有界，因此先去掉任意小的端点碰撞，再恢复分离极限。若 $\alpha$ 是由交叉窗定义的，也保持此论证，且本页各式的 $\alpha$ 可统一从头用交叉窗。由此第二式的衰减费用上极限至多
$$
          \frac{C\theta}{I_s}\int dx\,dz\,
                         G(x-z)v(z) L_{k_x}(z) .
$$
仍由支配收敛趋零。这里特意在 (3) 第二式用 $dx$ 而不再除 $l_x$，使近碰撞在一个未定标终端下估计即可。至此证明 (3)。

## 在衰减图中移动一次普通端

对 $\mathcal J$ 或 $p$ 的普通核任取一只边长 $s$ 的小胞 $Q$，以 $Q^+$ 记包含其 $2s$ 邻域的固定倍数扩胞。以 $V_y=\alpha_y\mathbf1_{\rm 核心}(y)/l_y$，$N_s=n s^3 g I_s$。对 $x\in Q$ 核心点有
$$
       \sum_{y\in Q^+}F^p_{xy}(1+V_y)\lesssim l_x N_s .             \tag{4}
$$
只需完整图。用[带权行和](carrier.md#保留带权行和)的同一行误差，远于 $R^{1/2}$ 的二进壳上 $l_y,\alpha_y$ 的质量均至多体积常数倍，较近部分付一个固定负幂。取格距极限前固定 $s$，所选壳保证连续核的相应行和至多 $C s^3 I_s$，常数不读 $s$。下文在固定 $s$ 后的格点上取两倍常数。类似地对 $\mathbf1_{\rm 核心}(y)\alpha_y$ 在每小盒的均值用 $\alpha+o(1)$，除去多项式稀疏点不改它。因此在核心点上
$$
         F^\infty_{x,k_x^\natural}
                               \ge c l_x g I_s .
$$
这里 $k_x$ 是密度窗，$k_x^\natural$ 还乘 $V_y$。窗口在定标空间平滑，$\sum_{y\in Q^+}$ 则是不除 $n$ 的格点求和。由 (3)，在删弱 $p$ 后除一份随机集合 $E$ 外有
$$
            \sum_{y\in Q^+}F^p_{xy} V_y\ge c l_x N_s,
                  \qquad
       \lim_s\limsup_R H^{-1}\mathbb E_p h(E)=0 .                   \tag{5}
$$
对后一式确实先有 $\mathbb E_p\int_E l_x dx$ 趋零，由[带权弱响应 (2)](carrier.md#结论)取权 $l_x$，再加非核心点的稀集误差即可。$E$ 可在固定紧区对全部小胞统一取，因下界只用了 $k_x^\natural$。

在 $\mathcal J$ 上记从 $w$ 到 $Q$ 的原普通响应为 $h(Q)$。对每份衰减图，用[普通背景的一访及二访](port.md#把一次和二次访问同时归一)，终点权取 $V\mathbf1_{Q^+}$，中间速率 $\mathbf1_{Q\setminus E}/l_x$。以 $A_x=\sum_{y\in Q^+}F^p_{xy} V_y$ 写出
$$
 \left(\sum_{x\in Q\setminus E} h_x^p A_x/l_x\right)^2
  \le 4\left(\sum_{Q^+}h_y^p V_y\right)
         \sum_{x,z\in Q\setminus E}h_x^p F^p_{xz} A_z/(l_x l_z).
$$
最后的和由 (4) 至多 $C N_s^2 h(Q)$。以 (5) 代入左边，约去 $N_s^2$。在任何固定测量子区 $D_0$，取相交小胞，所有 $Q^+$ 放在固定稍大的 $D_1$ 中，重叠有界。求和并用 Cauchy 再平均 $p$，得
$$
       H^{-1}\mathbb E_p\sum_{D_1} h_y^p V_y
          \gtrsim
          \left(H^{-1}\mathbb E_p\sum_{D_0}h_x^p-o(1)\right)_+^2 .
                                                                    \tag{6}
$$
此处 $o(1)$ 先 $R$ 后 $s$ 趋零，常数可以读 $D_0,D_1$，不读 $\theta$。因 $h$ 的固定扩区总质量至多 $C H$，未要求每小胞总质量都相当于体积。

## 排除终点附近的零时间

取非负紧支连续 $f$，在 $D_1$ 为一。令 $v$ 在 $f$ 支撑的固定邻域为一。在每份衰减图对核心点用[一访三角](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#换端时的两项)
$$
         2 U_x^p(w,k_x) F^p_{x,k_x}
                          \ge h_x^p U_x^p(k_x,k_x).
$$
$F^p_{x,k_x}\le C l_x g I_s$，由 (4)。故按[根闭迹衰减](../../../ising-to-o-n/work/non-gaussianity/interior/equality.md#在同一份削弱图上作三角)和 (3)，
$$
  \liminf_s\int f(B) E_\theta Z_s\,d\Pi
                \gtrsim
          \left(\int_{\{B\in D_0\}} E_\theta\,d\Pi\right)^2 .        \tag{7}
$$
核实两点。将 $f(B)$ 换为 $f(x)$ 时误差用壳一次矩，(2) 给足。把右端的 $U/(2 b g I_s^2)$ 换为 $\alpha_x$ 时，以 $h_x/l_x$ 乘 (3) 第一式的绝对误差。该误差作为非负空间权在固定 $s$ 后逐点至多 $R^{o(1)}$，小盒平均至多**不读 $s$** 的常数，因上盖取 $\alpha_x$ 及 $U_x^\infty(k_x,k_x)/(2 b g I_s^2)$，后者在 $R^{1/3}$ 小盒平均后趋于 $\alpha$，见[一访体积](flank.md#给定表的窗口)。于是[带权弱响应 (2)](carrier.md#结论)和 Jensen 消去该误差。剩下的 $h_x^p\alpha_x/l_x$ 恰由 (6) 下估，右端再用同一根闭迹公式换回。$D_0$ 可用球或方盒，终点边界无质量。

若 $\mathcal T(v)=0$，在 $f(B)>0$ 处及充分小壳上 $Z_s=0$。所以 (2) 使 (7) 左边至多
$$
          C_f\left(\int f(B) E_\theta^2
                     \mathbf1_{\{\mathcal T(v)>0\}}\,d\Pi\right)^{1/2}.
$$
送 $\theta\to\infty$，得 $D_0$ 内终点不可能有 $\mathcal T(v)=0$。取可数套小盒及包含于任一给定终点邻域的 $v$，几乎必然每个终点邻域都有正定标时间。

最后按[有界区域的普通算子 (6)](../../../ising-to-o-n/work/non-gaussianity/radius/signal.md#只用有界区的普通算子)，在一只开球内用 $C=G_D,\ Q_\theta=\theta\alpha C(1+\theta\alpha C)^{-1}$。由[全部有序矩 (9)](replica.md#任意停止之后重新开始)，
$$
    \int f(B)e^{-\theta\mathcal T(D)}\,d\Pi
          =\int_D f h_*-\alpha^{-1}\int_D a Q_\theta f .
$$
初值附近按几何级数，然后用谱定理解析延拓。$a$ 局部一阶可积已足够，因 $G$ 局部短距幂小于二，$C^2$ 从 $L^2$ 到 $L^\infty$ 有界。$Q_\theta$ 正性保持且在 $L^\infty$ 一致有界，$Q_\theta f\to f$ 于二阶，见所引页。取非负紧支 $f$，左端趋零，得 (1)。未对衰减后每份图假定弱端与普通端的逐点归一可交换。

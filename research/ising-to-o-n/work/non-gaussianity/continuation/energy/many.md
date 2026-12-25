# 给定整条旧桥后的一阶时间预测

**研究推导，待复核。** 有限零场铁磁单位球面图，固定整数 $N\ge3$。按[实场桥的亲和度](../../plateau/affinity.md)用 $X=\sqrt2 s^1$，取非负同窗 $f$，归一 $\langle X_f^2\rangle=1$。令 $\Pi_j$ 为 $j$ 条同图指定 $f\to f$ 真实普通桥的未归一测度，$m_j$ 为其质量，$m_0=m_1=1$，$d=1-m_2=1-\langle X_f^4\rangle/3$。读完一条桥 $\omega$ 的全部步列及实际时间后，记 $q_i=1-T_i(\omega)$，$\Pi_1^q$ 是该余图的单桥，仍用原窗单位，含实际半径，质量记 $U$。本页不假设 W、空间齐次性或任何二点比较。

## 结论

给任意实权 $v_i$，令 $Y=\sum_i v_i T_i$，$Y_*=\sum_i |v_i|T_i$。有
$$
 \boxed{\qquad
  \int\left|\int Y\,d\Pi_1^q-\int Y\,d\Pi_1\right|d\Pi_1(\omega)
           \le C d^{1/6}\,\|Y_*\|_{L^2(\Pi_1)} .
         \qquad}                                                   \tag{1}
$$
左侧允许在读完旧桥后选择误差的符号，可把第二项换成 $U\int Y\,d\Pi_1$。这给[固定势下余图时间收敛](../../saturation/zero.md#宽纪录)的一阶有限图版，只用所选端窗的四点亏损。没有在任意稀有旧桥筛选下除以筛选概率。对于非负权，右侧只付待预测读数的原图二阶范数。

## 带场的随机桥数和负相关

置 $s\ge1$，$t=\sqrt{2s}$，用概率律
$$
   \mathbb P_s(n,d\boldsymbol\omega)
     =\frac{s^n}{n!P_s}\,d\Pi_n,\qquad
   P_s=\sum_{n\ge0}\frac{s^n}{n!}m_n=\langle e^{tX_f}\rangle .
$$
下文的桥数未必服从泊松分布。给定 $j$ 条，记去掉这些桥后的同窗指数矩与 $P_s$ 的比为 $R_j$，令 $d\Lambda_j=R_j d\Pi_j$，$j=1,2$。对任意非负读数 $F$ 有
$$
   \mathbb E_s\frac1{s^j}
       \sum_{\text{互异 }a_1,\ldots,a_j}
           F(\omega_{a_1},\ldots,\omega_{a_j})
                 =\int F\, d\Lambda_j .                             \tag{2}
$$
这是[给定其余桥的展开](../../plateau/tilted.md#先抽外场给出的其余桥)对有序编号的计数。由[高阶质量比](../../plateau/score.md#有限图不等式) $m_{n+j}\le m_n$，故 $\|\Lambda_j\|\le1$。

先取 $v\ge0$，记 $\mu=\int Y d\Pi_1$，$B=\|Y\|_{L^2(\Pi_1)}$。有
$$
    \int Y\,d\Lambda_1\le \mu,\qquad
    \int Y(\omega_1)Y(\omega_2)\,d\Lambda_2
                    \le\left(\int Y\,d\Lambda_1\right)^2 .          \tag{3}
$$
事实上令 $z=s^1+\mathrm i s^2$，
$F(p)=\langle\exp(\bar z_f+\sum p_i z_i)\rangle$。
则 $F(sf)=P_s$，且
$$
 \int T_i\,d\Lambda_1=\frac{F_{ii}(sf)}{F(sf)},\qquad
 \int T_i^1 T_j^2\,d\Lambda_2=\frac{F_{iijj}(sf)}{F(sf)} .
$$
按 $s$ 展开，一次切口放入两根同号的 $z_i$，各接不同的 $\bar z_f$，一切其它 $z_f$ 也须接 $\bar z_f$。放入 $a$ 个切口及 $k$ 根 $z_f$，共 $(2a+k)!$ 种指派，恰消负荷端的阶乘。给定指派，每个切口把一条桥分为两段，按 $X$ 的单位两段各计一次普通裸路权，正是实际时间积分，见[同点切口](../../plateau/score.md#用于四个同点切口)。同一点的两次标记仍有不同编号。$k$ 根未切的桥给 $s^k/k!$，故得两式。用[同号源负相关](../../reconnect/pin.md#钉点后的同号源)，每再加一根同号腿只会降低追加下一根指定腿的质量比，同样可用于非负背景。先取两枚为一组，再比较 $p=sf$ 与 $p=0$，得到 (3)。

## 截去单桥似然比的高尾

由[亲和度 (2)](../../plateau/affinity.md#两个实场)及[余图方差 (6)](../../plateau/affinity.md#同窗方差的线性界)，
$$
   \int(\sqrt{R_1}-1)^2\,d\Pi_1\le sd,\qquad
   \int(U-1)^2\,d\Pi_1+\int U^2 d'\,d\Pi_1\lesssim d ,
$$
其中 $d'$ 为余图以自身方差归一的亏损，末项用
$\int U^2 d'\,d\Pi_1=\int U^2d\Pi_1-m_3$。对 $\Pi_2$，先读第一条，写 $R_2=R_1R'$，在余图上应用亲和度，指数中的归一参数改为 $t\sqrt U$，得
$$
 \int (1-R_2)_+^2 d\Pi_2
  \le 2\int U(1-R_1)_+^2d\Pi_1+8s\int U^2d'\,d\Pi_1
  \lesssim sd .                                                      \tag{4}
$$
这里 $(1-ab)_+\le(1-a)_++(1-b)_+$ 对 $a,b\ge0$ 成立。首项在 $U\le2$ 上用亲和度，余下用 $U\le 2(U-1)^2$。因 $\Pi_2$ 两边缘均为 $U d\Pi_1$，两个编号中的任一个 $a$ 都有
$$
  \int Y(\omega_a)(1-R_2)_+\,d\Pi_2\lesssim B\sqrt{sd}.             \tag{5}
$$
在 $U(\omega_a)\le2$ 上用 (4) 和 Cauchy，其余用
$\|U\mathbf1_{\{U>2\}}\|_{L^2(\Pi_1)}\lesssim\sqrt d$。

置 $Z=Y\mathbf1_{\{R_1\le4\}}$，$\bar Z=s^{-1}\sum_a Z(\omega_a)$。由亲和度和 Cauchy，
$$
        \int Z\,d\Lambda_1\ge\mu-CB\sqrt{sd},\qquad
        \int Z^2 d\Lambda_1\le4B^2 .
$$
对第一式，去掉的部分按原单桥律计，$\Pi_1(R_1>4)\le sd$，保留部分只需控制 $(1-R_1)_+$。展开 $\bar Z$ 的平方，对异编号项用 $Z\le Y$ 及 (3)，在同编号项用上式，故
$$
        \mathbb E_s(\bar Z-\mu)^2
           \lesssim B^2\left(s^{-1}+\sqrt{sd}\right).              \tag{6}
$$
特别这里没有要求原图的二阶时间界在任意实场下保持不变。

## 任意旧桥筛选

任取单份读数 $0\le J\le1$，令 $\bar J=s^{-1}\sum_a J(\omega_a)$。由 (2)，$\mathbb E_s\bar J^2\le 1+1/s$ 且 $\mathbb E_s\bar J\le\int J d\Pi_1+C\sqrt{sd}$，后式由亲和度得到。于是
$$
 \begin{aligned}
 \int J(\omega_1)Y(\omega_2)\,d\Pi_2
 &\le\int J(\omega_1)Z(\omega_2)\,d\Lambda_2+CB\sqrt{sd}\\
 &\le \mathbb E_s(\bar J\bar Z)+CB\sqrt{sd}\\
 &\le \mu\int Jd\Pi_1+CB\big(s^{-1/2}+(sd)^{1/4}+\sqrt{sd}\big).
 \end{aligned}
$$
首行用 (5)，以及
$\int(Y-Z)U\,d\Pi_1\le B(\Pi_1(R_1>4)^{1/2}+\|U-1\|_2)$。
次行只添入非负对角项。末行用 (6)。取 $s=d^{-1/3}$，若 $d=0$ 则送 $s\to\infty$。对 $1-J$ 同样估计并用
$|\int Y U d\Pi_1-\mu|\lesssim B\sqrt d$
得到另一侧。选取条件误差正、负部的指示，按共同余图分解 $\Pi_2$，得到 (1)。一般实权拆成正负两项即可。

## 自适应选择小盒与实际访问预测

现在取[宽二荷纪录](../scales/border.md#结论)的三维零场最近邻模型、周期磁化率阈值 $\beta_*$ 及周期极限态，$b=b_R$，$b_l\lesssim(R/l)^\rho b$，允许整个 $1<\rho<3$。用该文同窗和分离盒 $I$，取二进 $h\in[1/R,1]$ 与盒相容。两种实色的常数在首尾用同一方差归一后消去。先固定 $R$ 取足够大的偶周期图。

记 $I_i$ 为访问指示，
$$
       p_i=\int I_i\,d\Pi_1,\qquad
       p_i^q=\int I_i\,d\Pi_1^q,\qquad n=R^3 .
$$
$U$ 仍是余图质量。对 $I$ 内边长 $h$ 的小盒 $C$，写 $p(C)=\sum_{i\in RC}p_i$，$p^q(C)$ 同理。则
$$
 \boxed{\qquad
   \mathbb E_{\Pi_1}\frac{\sum_C|p^q(C)-p(C)|}{nb}
       \lesssim d^{1/6}h^{-\rho/2}(1+\log(1/h))^{A}+b .
           \qquad}                                                  \tag{7}
$$
右端的 $b$ 可在把 $p_i^q$ 换成 $q_i p_i^q$ 时去掉。允许乘任意由整条旧桥决定的盒权，绝对值不超过一。也可在 $p(C)$ 前附加因子 $U$，增加 $O(\sqrt d)$，即得到在归一同图旧桥边缘下，条件预期访问数与原图预期访问数之差的估计（两边再除以 $m_2$）。

确实，按[钉点时间律 (4)](../../reconnect/pin.md#真实时间在钉点的分配)，$p_i=(\kappa+1)\int T_i d\Pi_1$，$q_i p_i^q=(\kappa+1)\int T_i d\Pi_1^q$，$\kappa=N/2$。令 $Y_C=\sum_{i\in RC} T_i$。由[逐对时间界 (2)](../scales/border.md#结论)在 $hR$ 内分壳，因 $3-\rho>0$，
$$
      \|Y_C\|_2\lesssim nb\,h^{3-\rho/2}(1+\log(1/h))^A .
$$
对各盒用 (1) 求和。再由 $1-q_i\le I_i$ 和[共同访问上界 (1)](../../reconnect/pin.md#钉点后的同号源)之前的有限图结论，
$$
        \mathbb E_{\Pi_1}(1-q_i)p_i^q
            \le \int I_i^1 I_i^2\,d\Pi_2
            \le \frac{\kappa}{\kappa+1}p_i^2 .
$$
$p_i\lesssim b$ 由同一宽纪录的一访估计，故补上半径至多付 $Cb$。

## 给定旧桥时同时压低逐格预测和保留盒预测

取[宽纪录的一访下界](../scales/border.md#距离求和与真桥相遇)给出的端窗、盒和子列，$\sum_{RI} p_i\gtrsim nb$。只假设该窗的 $d\to0$，并令 $h$ 是满足
$$
            (d^{1/6} h^{-\rho/2}(1+\log(1/h))^A+b) h^{-\rho}(1+\log(1/h))^{2A}=o(1)
$$
的任意相容分辨率。可取 $(d+1/R)^{1/48}$ 向上取二进，因为 $b\lesssim R^{-1}$，见[轴值和四腿上界](../meeting/sets.md#把停留时间换成访问指示)。存在固定 $c>0$，以至少 $c$ 的单桥概率，旧桥在 $RI$ 内至少访问了 $cnb$ 个满足下式的格点，
$$
 \boxed{\quad
           p_i\ge cb,\qquad
           p_i^q\le (1-c)\,U p_i,\qquad
    \left|\frac{p^q(C_i)}{U p(C_i)}-1\right|=o(1).
        \quad}                                                     \tag{8}
$$
$C_i$ 是含 $i/R$ 的小盒。小阶量可取对这些点和旧桥都一致的确定数。旧桥的抽样也可用归一同图第一条桥的边缘。这里 $p_i^q/U$ 正是读完第一条桥后第二条的真实命中概率。

证明如下。$a=\sum_{RI}p_i^2\asymp nb^2$ 由 Cauchy 和一访上界得到。置 $\delta=1/(\kappa+1)$。则
$$
      \mathbb E_{\Pi_1}\sum_{RI} I_i\big((1-\delta/2)p_i-p_i^q\big)
                    \ge \delta a/2 .
$$
只保留正部和 $p_i\ge c_0 b$ 的点，固定 $c_0>0$ 充分小，损失期望至多 $c_0^2|I|nb^2$。因 $p_i\lesssim b$，满足 $p_i\ge c_0 b,\ p_i^q\le(1-\delta/2)p_i$ 的已访问点数期望至少为 $c'nb$。总访问点数的二阶范数为 $O(nb)$，由[宽纪录时间二阶界](../scales/border.md#结论)及给定单桥步列后每个已访问点的平均时间有正底（[单点 Beta 比较](../meeting/pressure.md#先给定步列)和条件 Jensen）。故以固定正概率有至少 $c''nb$ 个这样的点。因 $U\to1$ 依概率，逐点上界可改为 $(1-\delta/4)U p_i$。

最后删掉 $|p^q(C)-U p(C)|>\epsilon_R p(C)$ 的盒，其中 $\epsilon_R\downarrow0$ 足够慢。由 (7)，删去的 $p(C)$ 总量除以 $nb$ 依概率趋零。即使选择依赖旧桥，删去的**实际访问点数**是否也小，尚需一步。记 $N_C=\sum_{i\in RC} I_i$，则由上述同样的条件 Jensen 和二访界，
$$
    \mathbb E\sum_C N_C^2
         \lesssim (nb)^2 h^{3-\rho}(1+\log(1/h))^{2A} .
$$
先忽略 $p(C)\le \epsilon_R nb h^3$ 的全部盒，按原单桥律这些盒内访问点数期望至多 $C\epsilon_R nb$。对其余盒，令 $\mathcal D$ 为删去的盒集合，$e_R=d^{1/6} h^{-\rho/2}(1+\log(1/h))^A+b$。由 (7) 及删去标准，$\mathbb E|\mathcal D|\lesssim h^{-3}e_R/\epsilon_R^2$。于是
$$
 \mathbb E\sum_{C\in\mathcal D} N_C
       \le (\mathbb E|\mathcal D|)^{1/2}
                       \left(\mathbb E\sum_C N_C^2\right)^{1/2}
       \lesssim nb\ \frac{\sqrt{e_R h^{-\rho}}(1+\log(1/h))^A}{\epsilon_R}
       = o(nb)
$$
对足够慢的 $\epsilon_R$ 成立。故上述正概率下界在减小常数后仍成立。最后同图旧桥边缘的密度为 $U/m_2$，与一在一次范数中相差 $O(\sqrt d)$。这证明 (8)。

(8) 描述旧桥造成的条件预测变化。对抽出一条新桥后许多共同点同时出现的概率，仍需另外估计。即使预测的盒和几乎不变，盒内个别点的损失也可能由其它点补足。这种补足对四点亏损本身的代价尚未控制。

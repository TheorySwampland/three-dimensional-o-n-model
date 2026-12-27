# 真实齐次场按磁化定标的二荷及分离词

研究推导，待复核。三、四分量最近邻，采用[三分量减轴带](../loading/triple.md#真实减轴带)或[四分量减平面带](interior.md#结论)的 (A) 及其中几乎处处的好参数 $0<q<q_*$。写 $P_i=X_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i}$，$a_i=r_i^2$。符号
$$
 g_j=E_0[P_0\bar P_{je_1}],\quad
 b_j^2=E_0[P_0^2\bar P_{je_1}^2],\quad
 a_j=\sqrt{g_j},\quad d_j=b_j/g_j
$$
只在标量格距下取后一种 $a_j$。采用[全格距的相对幂](board.md)、[二荷严格相对幂](valve.md)为输入，三分量对应的输入在本页同样列为前提。即存在 $p<3/2$ 及 $\delta>0$，在 $1\le t\le s$ 有
$$
 (s/t)^{1+\delta}\lesssim g_t/g_s \lesssim(s/t)^p,\qquad
   b_t/b_s\lesssim(s/t)^p,\qquad d_s/d_t\lesssim(t/s)^\delta .
$$
$E_h$ 表加**真实**活动齐次场 $hX$ 后任一偶周期局部极限，$\lambda_h$ 是同一极限下的表律。$C_h(B)$ 为真实带号磁词，负号为共轭，保留每枚半径。写 $m=E_h X_0,\ U=E_h P_0^2,\ G_h(i,j)=C_h(i-j)$，并取充分小的固定 $\epsilon>0$，
$$
          s=\max\{j\ge1:m\le\epsilon a_j\},\qquad \tau=hms^3 .
$$
各位置间用最大范数，标记距离至少按一计。

## 结论

对充分小的 $h>0$，上述任一极限，
$$
 \boxed{\begin{aligned}
    m&\asymp_\epsilon a_s,\qquad \tau\lesssim1,\qquad U\asymp_\epsilon b_s,\\
    G_h(i,j)&\asymp_\epsilon g_{l},\qquad
           0\le C_h(i+j)\lesssim_\epsilon b_s/d_l ,
               \qquad l=\min(s,1\vee|i-j|).
 \end{aligned}}                                                     \tag{1}
$$
固定有限枚带号磁腿，分成单枚组及同号二枚组，异组距至少 $l$，$1\le l\le s$，组内直径加一为 $t_i$。不要求总荷为零。若有 $e$ 个单枚组，则
$$
    \boxed{\quad C_h(B)\lesssim_\epsilon
            a_l^e\prod_{i:\,\text{二枚组}}
                   \min(g_l,b_l/d_{t_i\wedge l}) .\quad}            \tag{2}
$$
各常数可读标签数，(2) 无总直径限制。以下先以 $m\le\epsilon a_s$ 作弱场吸收，再用 $m\asymp_\epsilon a_s$ 作两团交换。二荷的标定不需要先知道 $\tau$ 的正下界。

## 真实场的普通端

由[小场严格幂及其证明 (3)](../loading/field.md#单张表上的下界)及零场盒均值可比，在 $h_j=1/(j^3 a_j)$ 有 $m(h_j)\gtrsim a_j$，参见[真实磁化的识别](../passage/slope.md#真实期望的存在)。有限周期上 $m$ 随场上升，$m/h$ 由横向 Ward 随场下降。后一条所需的真实 $E_h Y_iY_j$ 单调，四分量见[换块 (7)](cross.md#两头相距时的单点界)，三分量改取 $XZ$ 对 $Y$，后者条件于其绝对值是一张零场符号图，同一证明适用。故常数倍改变 $h_j$ 或取 $j$ 的相邻二进值不影响上述量级下界，对充分小的固定 $\epsilon$ 必有 $h\lesssim h_s$。$m\asymp_\epsilon a_s$ 用相邻倍率即可。又 $c h\le m\le C h^{1/5+\delta'}$，$\delta'>0$，故 $s$ 在 $1/h$ 的两个严格正固定幂之间。

补一枚自由角 $\star$，与各点仅按活动耦合 $h$ 相接，补齐任何不平衡词的荷。可先用同分量球面先验并加 $-n(1-|P_\star|^2)$，再送 $n\to\infty$，最后旋转到 $P_\star=1$。故[真实四标签三角、同点抽取及多标签交换](../../../ising-to-o-n/work/large-charge/labelexchange.md)及[有向反平均值](../../../ising-to-o-n/work/non-gaussianity/schur/report.md#结论)全都适用。前者球内定位增加的权是对数凹权，新增各边的被动强度为零，后者直接允许这个负平方项。$P_i+P_j$ 这样的单枚非负组合仍按[同号线性组合](bundle.md#同号线性组合)办理。令 $K_h(i,j)=E_h Y_iY_j$。由上述换块、正关联及对 $\star$ 的普通配对，
$$
   G_0(i,j)\le G_h(i,j)=2K_h(i,j)+C_h(i+j)\le G_0(i,j)+2m^2,
                 \qquad G_h(i,j)\ge m^2 .
                                                                    \tag{3}
$$
左端用活动磁词随场增加。连同零场方向比较得 (1) 的 $G_h$ 结论。对 $l\le s$、$|i-j|\ge c l$，其上盖 $C_c g_l$ **不读**小常数 $\epsilon\le1$。

## 先保留二荷上盖

记 $k_r=C_h(2\cdot0-2r e_1)$，
$$
                    B=1\vee\max_{1\le r\le s}\sqrt{k_r}/b_r .
$$
由空间反射正性，间距至少 $c r$ 的二荷二点至多 $C_c B^2 b_r^2$，$1\le r\le s$。在最大坐标中垂面作 Cauchy，若更远则用轴向非负转移谱下降，都是**有场的真实律**。对 $y=r e_1$，同号三角和反射给
$$
    U G_h(0,y)\le4m C_h(2\cdot0-y-\star)
                \le4m\sqrt{k_r G_h(0,y)} .
$$
故
$$
                         U\lesssim\epsilon B b_r .                 \tag{4}
$$

暂时只看**合点**二枚组，间距至少 $c r$，每枚单腿付 $a_r$，每组合点二荷付 $B b_r$。所得乘积为真实磁词的上盖乘固定常数，不读 $\epsilon$。核对[短偶极递推](bundle.md#递推)的输入如下。

* 一枚二荷 $+2x$ 对两枚异号孤腿的上盖为 $C B b_r g_r$。在同一侧反射可将两孤腿与 $x$ 隔开、距离均至少 $c' r$ 时，二荷反射范数已知，另一侧用普通配对，所有配对跨面。任意两端按[轴点链 (6)](bundle.md#反射上盖)用三角连接，取每个中继轴点距 $x$ 为 $\lfloor c' r\rfloor$，近者的普通分母由 (3) 至少为 $c''g_r$，远者的分子至多 $C g_r$。反向轴之间经垂直轴点。对有 $\star$ 的情形，只剩一个或零个物理孤腿，可直接在物理场下作反射，空侧费用一，每个 $\star$ 的费用也为一。
* 两枚相反二荷各附一枚本处反向的短辅助腿，用[带背景六点式 (2)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)。在二荷中心间距 $O(r)$ 时，由上一项和普通配对，除以 $\gtrsim g_r$ 的中心二点后得 $C B^2 b_r^2 g_r$。更远时如[反射上盖 (7)](bundle.md#反射上盖)在两中心各向内固定小比例 $r$ 处先取反射范数，空带转移为收缩。
* 每个中心的辅助点相距 $\lfloor\kappa r\rfloor$，$\kappa>0$ 固定充分小。其普通偶极至少 $g_{\lfloor\kappa r\rfloor}$，远大于异组间的 $C_c g_r$，故多辅助偶极的背景分母每个至少付 $c_\kappa g_r$，按[短偶极下界 (5)](../../../ising-to-o-n/work/large-charge/hardycharge.md)的逐次三角证明。沿用[逐腿权递推](../../../ising-to-o-n/work/large-charge/tensorhardy.md#从标签交换到逐腿权)，每个非物理孤腿 $\star$ 与物理孤腿的核至多 $m\le C a_r$，在每个交换输出中仍对 $\star$ 付一。初始 $\star$ 标签全为同号。取出一枚二荷的两根腿只能与负腿配，两个 $\star$ 同时配到也已在上一项处理。递推不把 $\star$ 作为另一个二荷中心。于是全部输入齐备。

有界小 $r$ 用常数放大。以下吸收只需总荷零的二荷组，无需在 (4) 以外用含 $\star$ 的扩充。

## 两个直接配偶与没有直接配偶

固定两处不同物理点 $x,y$，距离 $\asymp r\le C s$。先在有限周期上，给定表作[一条真实场路的标记](../../../ising-to-o-n/work/xy-cft/amplitude/layer.md#一条场路穿过多个标记)。记 $\mu_{hh}$ 为两端按实际场强求和的横向实路，$T_i$ 是消耗的平方半径，初值 $r_i^2$。以下用 $\int^*$ 表先作指定路积分，再平均其实际有场表，最后取周期上极限。切口比逐点将该文的时间乘 $r_i^2$，正好补入两枚外腿半径。于是
$$
 \begin{aligned}
   \int^* T_x\,d\mu_{hh}&=2U,\\
   \int^* T_{x_1}\cdots T_{x_j}\,d\mu_{hh}
     &\lesssim_j\sum_{\substack{\sigma_i=\pm1\\\sum\sigma_i=0}}
                  C_h\left(\sum_i 2\sigma_i x_i\right)
                            \quad(j\text{ 偶，位置互异}),\\
      C_h(2x-2y)&\lesssim b_r^2+\int^* T_xT_y\,d\mu_{hh}
                                      + U^2 .
 \end{aligned}                                                       \tag{5}
$$
前两行直接按所引文 (6) 及一次切口。说明末行，尤其是**不能把不同位置的条件磁化直接相乘后换成真均值的乘积**。

在实配对中，若两正标签到两负标签恰有一对直配，按场、$x$、$y$、场的次序接回，给末行中项。若没有直配，四枚物理标签均接到场，改变 $y$ 的两枚标签同为正号保留全部配对权，且同号不能配。此项因此恰为 $C_h(2x+2y)$。在真实增广图上四枚负腿都在 $\star$，由[同点的两根一起抽 (5)](../../../ising-to-o-n/work/large-charge/labelexchange.md#同一双荷的两根必须一起抽)至多 $C U^2$。

若两对直配，固定表后只保留两条链都在两根周围 $h^{-2}$ 邻域之并内的部分。否则先抽走太长的一条，另一条用一上盖，按[统一步数尾 (1)](../passage/local.md#按步数的指数尾)费用 $O(h^{-1}e^{-c/h})$。在保留的两条链上先撤场，再删邻域外全部边，依[真空配分比](quartet.md#同一局部的两个估计)逐路密度只增。求和后得到该有限邻域的零场条件二荷矩，由局部表收敛，平均该矩可直接使用 $\lambda_h$。按[有场表的有限窗夹逼 (1)](../passage/field.md#结论)，对充分小固定 $\sigma>0$，$u\in[h,2h)$ 取二进值，所需平均至多
$$
                  C_{q+u^\sigma,0}(2x-2y)+h^{20} .
$$
这里在较大的减量取零场表，再补角边到全格，核在固定 $q+u^\sigma$ 的好点由真表条件角识别。好点的要求只多可数批平移。将 $r$ 向下取相邻二进格距的充分小固定倍，用反射及轴向单调，上式至多 $C b_r^2$。实际上对全部二进 $1\le j\le h^{-3}$，$\log(b_j^2\vee h^{20})$ 的 $q$ 变差至多 $C\log(1/h)$ 且非降，故[短段积分](meso.md#窄区间上的一致上盖)使在 $[q,q+u^\sigma]$ 的增量于几乎每个 $q$ 同时为 $o(1)$。原来的 $b_j^2\gg h^{20}$。这就证明 (5)。

## 体积吸收

按[分格与吸收](../../../ising-to-o-n/work/xy-cft/amplitude/layer.md#层内分格与吸收)改用三维盒。对边长 $r\le s$ 的盒 $F$，写 $D_F=\sum_{i\in F}T_i,\ \Gamma_r=r^3 b_r$，由 (4)、(5)，
$$
    \int^* D_F\,d\mu_{hh}\lesssim\epsilon B\Gamma_r,\qquad
    \int^* D_F^j\,d\mu_{hh}\lesssim_j (B\Gamma_r)^j
                                     \quad(j\ge4\text{ 偶}).
$$

确实先取 $r=L^n$。按时间比例独立取 $j$ 点，若互距至少 $r/L$ 的概率不足一半，则必有某个边长 $r/L$ 子盒承载至少 $c_j D_F$。否则用 (5) 第二行及上述合点二荷上盖。因 $\Gamma_{r/L}/\Gamma_r\lesssim L^{-(3-p)}$，前一种情形的递推系数至多 $C_j L^{3-j(3-p)}<1/2$，取固定大 $L$ 即可。底层 $T_i\le1$，其余边长用固定多个盒覆盖。取 $j=4$，有限体积先插值，得
$$
              \int^* D_F^2\,d\mu_{hh}
                          \lesssim\epsilon^{2/3}(B\Gamma_r)^2.
$$
若 $B>1$ 且在充分大格距 $r$ 取到，取中心为 $0,r e_1$ 的两个边长 $\kappa r$ 的盒。对 $x,y$ 分别在两盒有
$C_h(2x-2y)\ge B^2 b_r^2/2$，$\kappa$ 充分小固定。具体由[二荷的一阶格差](history.md#适用于两块不等强的格点输入)，每步至多 $C B^2 b_r^2/r$，有场转移仍用三组法向跨固定比例空带，反射范数用前面的二点上盖。平均 (5) 末行后得到
$$
                   B^2\lesssim1+\epsilon^{2/3}B^2 .
$$
故取 $\epsilon$ 充分小便有 $B\lesssim1$。有界小半径由定义即可。选取这个 $\epsilon$ 只用固定四组，之后 (2) 可用任意固定阶数。

## 裂腿与二荷下界

令 $t$ 充分大，$t\le A s$，$A$ 固定。背景远端 $w$ 可以是 $\star$，也可以是距 $x$ 至少 $C_0t$ 的物理点，$C_0$ 为大固定数。则对任意另一点 $w'$，
$$
 C_h(w+w'-x-y)
       \lesssim_A d_t^{-1}
             [C_h(w+w'-2x)+C_h(w+w'-2y)]
                           \qquad(|x-y|\le t).                      \tag{6}
$$
给出[裂腿比较](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#一个局部比较)在本模型的做法。$G_h(w,z)$ 在 $x+Q_{8t}$ 内可比于某个 $M>0$，由 (1) 的普通端，或恒为 $m$。在 $E_0=x+4t e_1+Q_t$，对 $v=x,y$ 均保留满足
$$
                  W_z(v)=C_h(2v-w-z)\gtrsim_A M b_t
$$
的 $z$，得到 $|E|\gtrsim t^3$。确实对 $z,z'\in E_0$ 互距至少 $\eta t$，有
$$
    c_\eta M g_t b_t\le G_h(v,w) C_h(2v-z-z')
                   \le2 W_z(v)G_h(v,z')+2 W_{z'}(v)G_h(v,z) .
$$
首式用增场及[真分离三点下界](azimuth.md#结论)，后式为四标签三角。故每个 $v$ 的例外集直径至多 $\eta t$。充分小的固定 $\eta$ 即可。

取背景 $+w,-v$，核 $A(i,j)=C_h(w+i-v-j)/G_h(w,v)$。$A(z,v)\gtrsim b_t$ 对 $z\in E$ 成立，且按普通配对
$$
     \sup_{z\in E}\operatorname{av}_{j\in E} A(z,j)
      \lesssim_A \sup_{z\in E}\operatorname{av}_{j\in E}
                           [G_h(z,j)+g_t]\lesssim_A g_t .
$$

在[有向反平均值 (3)](../../../ising-to-o-n/work/non-gaussianity/onset/fuse.md#两个方向)取 $w'$ 至 $v$，中间集 $E$，即得
$\operatorname{av}_{z\in E} C_h(w+w'-v-z)\lesssim_A C_h(w+w'-2v)/d_t$。再对 $x,y,z$ 用以 $w'$ 为背景的四标签三角，平均 $z$ 得 (6)。若 $t$ 有界，活动 Ginibre 给
$$
    2C_h(w+w'-x-y)G_h(x,y)
           \le C_h(w+w'-2x)+C_h(w+w'-2y),
$$
因乘开多余的 $a_x$ 或 $a_y$ 可在条件期望后用一上估，此处 $G_h$ 有正底。

取 $w=w'=\star$。对 $|x-y|\le s$ 用 (6) 和 (4) 即是 (1) 的同号上盖，更远处用 (3)。要得 $U$ 的下界，取 $|x-y|\asymp A s$，$A$ 充分大，由 (3) 与 $2K_h\le G_0$ 得 $C_h(x+y)\ge m^2/2$。再用 (6)，$d_{A s}\asymp_A d_s$，故 $U\gtrsim b_s$。

## 二枚组

最后证明 (2)。若 $t_i\le\kappa' l$ 且组内分别为 $x,x'$，改用 $Z_i=P_x+P_{x'}$，两枚腿均改成 $Z_i$，非负展开只增上盖。仿照[反射上盖 (5)](bundle.md#反射上盖)，当中心和镜面相隔固定的 $c l$ 以上时，$Z_i^2$ 的反射范数至多
$$
                          C b_l/d_{t_i}.
$$
具体地，对与镜像组成的每一项，先后在两侧用 (6)，最后用 $B\lesssim1$ 下的二荷二点上盖。取 $\kappa'$ 充分小，$C_0 t_i$ 小于任何用到的跨面间隔。常数选择按总阶数、辅助偶极比例、$\kappa'$ 的次序进行。其余 $t_i>\kappa' l$ 的组直接当两根普通同号腿，彼此不能配对，费用与所需上盖可比。用上述逐腿递推，每枚被保留的二荷费用由 $B b_l$ 换成 $C b_l/d_{t_i}$，其余不变，即得 (2)。由于 $d_{t_i}\gtrsim d_l$，将费用与 $g_l$ 取最小只差常数。

# 磁化起点本身的普通二点严格幂

研究推导，待复核。取三维最近邻零场铁磁 XY 的全格自由态。原单元在**磁化率起点** $\beta_\chi$ 给出了[普通二点严格幂](../../../ising-to-o-n/work/large-charge/magneticpower.md)。这里处理允许 $\beta_\chi<\beta_c$ 时的**磁化起点** $\beta_c$，不在其附近假定有任何零场可和的逼近。记 $G(x)=\langle z_x\bar z_o\rangle$，$K(x)=\langle z_x^2\bar z_o^2\rangle$，轴值为 $g,k$，$X_R,Y_R$ 分别为 $G,K$ 在 $Q_R$ 的和，距离用最大范数。

## 结论

存在固定 $0<\varepsilon<1/2$，令 $p=1+\varepsilon$，则
$$
 \boxed{\qquad
              G_\beta(x)\le C(1+|x|)^{-p}
                          \qquad (0<\beta\le\beta_c).
 \qquad}                                                            \tag{1}
$$
特别在整个假设中间温带和两个端点，轴线一荷、整面二荷、全格三荷都可和，分别还有任意小于 $\varepsilon,2\varepsilon,3\varepsilon$ 的距离幂矩。三、二荷用同一对位置的荷数对数凹，见[较高整数荷](../../../ising-to-o-n/work/large-charge/chargedrop.md#较高整数荷)。

写 $m_R^+$ 为 $Q_R$ 正边界的中心磁化。对同一个 $p$，在 $0<\beta\le\beta_c$ 一致有
$$
         m_R^+\le C R^{-(p-1)/2},\qquad
         M_\beta(h)\le C h^{(p-1)/(5-p)}
                                       \quad(0<h\le1).             \tag{2}
$$
在任意 $0<b<\beta_c$ 上，$0<\beta\le b$ 时有
$$
 \boxed{\begin{aligned}
    M_\beta(h)&\le C_b h^{p/(p+4)},&
              m_R^+&\le C_b R^{-p/(p+2)},\\
    m_X(\beta,\beta,u)&\le C_b u^{p/4},&
          \mu_w(\beta)&\ge c_b w^{-2/(2p-1)} .
 \end{aligned}}                                                     \tag{3}
$$
其中 $m_X$ 为加 $u X^2$ 后的最大纵磁化，$\mu_w$ 是厚度 $w$ 的[自由薄层水平质量](slab.md)。还可由[任意外角比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)把中心磁化模的界搬至所有确定外角。并未控制所有中性局部读数。这里不声称 (3) 能延至 $\beta_c$。

## 在磁化起点构造轴谱

以下至证得 (1) 取 $\beta=\beta_c$。由[磁化起点的选态](../../../ising-to-o-n/work/os/vector/magnetic.md)及[连续性与纯性](../../../ising-to-o-n/work/continuity/boundary.md)，该参数下零场平移不变态唯一且纯，$m^+=0$，自由态即从严格下侧所得的选态。可用该文的普通磁场定标紧性、矩收敛、极限旋转不变性和分离点实解析性。还有
$$
     X_R\ge c R,\qquad X_R/R^2\lesssim X_l/l^2\quad(l\le R),\qquad
             G(x)\lesssim X_R/R^3\quad(|x|=R).
$$
注意严格下侧只能用来取局部极限，不能据此写零场可和谱。

取[去掉可和性后的条件谱](../../../ising-to-o-n/work/infrared/sharpness/extension.md#条件一维谱)的密度 $f$，并取[窄锥比较](../../../ising-to-o-n/work/os/vector/magnetic.md#不要求可和的频率估计)的轴向极限 $F(t)$。有
$$
       X_R\asymp F(1/R),\qquad
       F(|u|_1)-C\le f(u)\le F(|u|_\infty)
                      \quad(0<|u|_1\le\pi/2).
$$
右侧界在整个频率盒几乎处处成立。令
$$
           x_R=2(1-\cos(1/R)),\qquad H(R)=x_R F(1/R).
$$
则 $H$ 不增，且每个固定 $a>0$ 下有
$$
           |H(aR)-H(R)|\lesssim_a H(R)-H(2R)
                           \qquad(R,aR\ge1).                       \tag{4}
$$
为说明 (4) 不要求邻近的可和参数，先固定横频 $v$，对几乎全部这样的 $v$，$x_R f(1/R,v)$ 是
$$
                    \frac{(1-t^2)x_R}{(1-t)^2+t x_R}
$$
对 $t\in[0,1)$ 上同一非负测度的积分。这里把横频边缘的密度乘入测度，对一列可数的 $R$ 同取满测集即可，其余用离轴连续性。被积函数的差有分子 $(1-t^2)(1-t)^2(x_R-x_{R'})$，分母为对应两个分母之积。故不增性和 (4) 都在积分前成立，常数与横频无关。沿满测集从正横频送到零即得 (4)，横向坐标单调性保证与所取 $F$ 一致。

固定光滑非负窗 $f_0$，支在 $[-5,5]^3$，在 $[-4,4]^3$ 至少为一。$r_j=2^j$，$M_j$ 为 $\sum f_0(x/r_j)z_x$ 除以二阶矩平方根，$e_j=1-\frac12\langle|M_j|^4\rangle$。记
$$
                   S_j=H(r_j),\qquad d_j=\log_2(S_0/S_j).
$$
对任意固定 $\zeta>0$，有 $\lambda_\zeta>0$，使
$$
              e_j>\zeta\quad\Longrightarrow\quad
                 d_{j+1}-d_j\ge\lambda_\zeta                         \tag{5}
$$
对充分大 $j$ 成立。确实若 $S_{j+1}/S_j\to1$，(4) 给 $F(a/r_j)/F(1/r_j)\to a^{-2}$。因此[一步平坦极限](../../../ising-to-o-n/work/large-charge/exponent.md#一步几乎不降就见到高斯自由场)的频率证明完全适用。用 $F(1/r_j)$ 归一，极限密度夹在 $|u|_1^{-2}$ 与 $|u|_\infty^{-2}$ 之间，窗口外频率由 $\max(1,|u|_\infty^{-2})$ 控制，故无接触项。极限旋转不变性迫使它是 $|u|_2^{-2}$。再用[调和性及可去奇点](../../../ising-to-o-n/work/os/vector/infrared.md)，极限为高斯自由场，必有 $e_j\to0$。此处需要的单轴配对和跨组比较在磁化起点的自由态仍然成立。

## 二荷的增长

令 $U_j=\max_{0\le i\le j}2^{-i/2}Y_{r_i}$。凡 $U_j>U_{j-1}$，有
$$
                      Y_l\le\sqrt{2l/r_j}\,Y_{r_j}\qquad(1\le l\le r_j).
$$
所以在所有充分大的这些指标上，$e_j$ 有一致正下界。具体用[荷二增长判据的有限尺度形式 (2)–(3)](../../../ising-to-o-n/work/large-charge/chargecriterion.md#有限尺度形式)。该步在 $\beta_\chi$ 的原证明中用到温度的位置是[分离双荷](../../../ising-to-o-n/work/large-charge/dipole.md)的滑动红外界，见[相遇二阶矩的输入说明](../../../ising-to-o-n/work/large-charge/encounter.md#对临界问题还需要什么)。其它输入是有限图的振幅 FKG、交换和全格反射位置比较，均在本温度可用。把方窗换为 $f_0$ 只需逐项配对亏损非负和两种方差可比。

由 (5) 和 $U_{j+1}/U_j\le C$，存在 $a>0$ 使 $S_j U_j^a\le C$，只需在严格增长指标支付 $S_{j+1}/S_j$ 的固定降幅，再移回一个指标。令 $a$ 足够小使 $C^{2a}<2$，这里 $C$ 用增长比的上界。因 $K\le G^2$，按位置估计分壳得
$$
      Y_{r_j}\le \sum_{Q_{r_j}}G^2
                  \lesssim \sum_{i\le j} 2^i S_i^2
                  \lesssim 2^j U_j^{-2a}.
$$
故 $Y_R\lesssim R^{1-2\tau}$，$k(R)\lesssim R^{-2-2\tau}$，其中 $2\tau=a/(1+2a)>0$。这一步是[荷二幂的计数](../../../ising-to-o-n/work/large-charge/chargedrop.md#同时控制两个增长量)。由闭温带的[近腿估计 (1)](../../../ising-to-o-n/work/embedding/association/residence-power.md#结论)，普通单臂一访 $A(v)=a_{2v-o}$ 因而满足
$$
                            A(v)\lesssim (1+|v|)^{-1-\tau}.          \tag{6}
$$

## 用单臂传递普通磁窗

若 $j-d_j$ 创历史纪录，允许平手，称 $j$ 合格。则
$$
        X_l/X_{r_j}\le C l/r_j\qquad(1\le l\le r_j).
$$
这是 $S_i\asymp 2^{-2i}X_{r_i}$ 和纪录定义的直接结果。删去一个固定小倍率的内球后保留半数以上质量，再用轴向对数凸及位置比较，得每个固定倍率上 $G\asymp g(r_j)\asymp X_{r_j}/r_j^3$。置 $t_j=A(r_j e_1)/g(r_j)$。对充分大合格的 $i<j$，有常数 $c>0$，使
$$
 \begin{aligned}
              t_j&\ge c\, 2^{i-j}t_i,\\
              t_j&\ge c\,t_i \qquad
       (j-i\le m,\ e_j\le\zeta_m),
 \end{aligned}                                                       \tag{7}
$$
给定任意正整数 $m$ 可取相应的 $\zeta_m>0$，其中 $c$ 与 $m$ 无关。

为核对所用的合格性，写 $L=r_i,R=r_j$，在 $L/8\le |z|\le L/4$ 平均。取 $|x|\ge R$。由[有限窗口二访 (4)](../../../ising-to-o-n/work/embedding/association/finite-loss.md#平均窗口)及 $A$ 的同侧比较，
$$
               \operatorname{Avg}_z a_{o+z-x}
                           \le C\,A(R e_1)/t_i .
$$
该二访式只用这组点的列和、$A(z)\ge A(L e_1)$ 及 $L$ 处磁化率和轴值可比，故到 $L=R/2$ 也成立。取 $x=Re_1$，由[四点定向三角](../../../ising-to-o-n/work/embedding/association/peak.md#两个磁化率纪录之间)将另一端送远给 $a_{o+z-x}\ge G(x-z)-G(x)$。当 $L/6\le z_1\le L/5,\ |z_2|,|z_3|\le L/100$ 时，右边至少 $g(R-\lfloor L/8\rfloor)-g(R)\gtrsim (L/R)g(R)$，末步由固定大倍率下降及轴向凸性。对这固定比例的 $z$ 求和得第一式。

对第二式，由[固定同号插入 (1)](../../../ising-to-o-n/work/large-charge/uniformtilt.md#有限图估计)，将第四腿放在 $b$ 并除以 $G(b)$ 送到无穷，得
$$
      \sum_{x,z\in Q_{3R}}
          [G(x)+G(x-z)-a_{o+z-x}]
                       \le C\sqrt{e_j} R^6 g(R).
$$
确实先把三枚有限腿按 $M_j$ 求和，未归一四点亏损和除以 $G(b)$ 后至多 $2\sqrt{e_j}\lim_{|b|\to\infty}\langle M_j\bar z_b\rangle/G(b)\lesssim\sqrt{e_j}/\sqrt{g(R)}$。在 $Q_{4R}$ 中每个窗权至少 $c/(R^3\sqrt{g(R)})$。三枚有限腿取 $y,y+z,y+x$，$y\in Q_R$，用一荷系数对共同平移不变，再除以 $|Q_R|$ 即得。各项非负。把 $x$ 限在 $R\le|x|\le2R$，$z$ 限在原内壳，平均损失至多 $C\,2^{3m}\sqrt{e_j}g(R)$。所以 $\zeta_m=c'2^{-6m}$ 取足够小，平均 $a_{o+z-x}$ 至少为 $c''g(R)$，即得 (7)。

现在按[普通二点计数](../../../ising-to-o-n/work/large-charge/magneticpower.md#累计例外长度)累加。若合格指标有限，则 $j-d_j$ 有界，已有 (1)。否则固定充分大的合格起点，走到任一更大的合格 $n$。每次若前方 $m$ 步内有合格指标，便取最远者，否则取下一个合格指标。至多走 $2n/m+2$ 次。到 $n$ 为止不合格指标至多 $d_n$ 个，因为历史最大值每次至多增加一。长于 $m$ 的步除终点外不经过合格指标，故总长度至多 $2d_n$。长度不超过 $m$ 但终点亏损大于 $\zeta_m$ 的步，由 (5) 总长度至多 $C_m(1+d_{n+1})$。于是 (6)、(7) 给
$$
         c_{i_0}c^{2n/m+2}2^{-C_m(1+d_{n+1})}
                  \le t_n\lesssim 2^{-\tau n+d_n}.
$$
先取 $m$ 足够大，使 $2\log_2(1/c)/m<\tau/2$，这里将 $c$ 限在 $(0,1)$。又 $d_{n+1}-d_n\le C$，故 $d_n\gtrsim n$。对非合格的 $k$，若上一个合格指标不小于 $k/2$ 用 $d_k$ 不减，否则用不合格计数。由此 $S_k\lesssim 2^{-\varepsilon k}$，得 (1) 在 $\beta_c$ 的结论。其余温度由 Ginibre。

## 正边界及均匀正场

为证 (2)，先固定在 $\beta_c$。[两端扭转 (5)](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)及裸梯度界 $\mathcal T_r\le C r$ 给
$(m_R^+)^2\lesssim X_R/R^2\lesssim R^{1-p}$。把全格正场的盒外点都钉到零角，再从内部零场加到 $h$，利用[正场纵向截断上界](../../../ising-to-o-n/work/lee/response.md#正场与分离源)有
$$
                     M_{\beta_c}(h)\le m_R^++ h X_R/2.
$$
取 $R\asymp h^{-2/(5-p)}$ 得第二式。温度减小只会降低这两种磁化。

对 (3) 第一式用[五次方论证的幂次版本](../../../ising-to-o-n/work/xy-threshold/field.md#有幂次输入时)。具体地对 $b<b'<\beta_c$，在整个 $[b,b']$ 上用 (1) 得首次 $g_s(r)\le M_s(h)^2$ 的半径 $r\lesssim M_s(h)^{-2/p}$。近邻点积增量至少 $c M_s(h)^4 r/X_r(s)\gtrsim M_s(h)^{2+4/p}$。对从零场到 $h$ 的体增压 $P_s(h)$，有 $M_s(h)\ge P_s(h)/h$，所以对 $-P_s(h)^{-1-4/p}$ 的温度导数在 $[b,b']$ 积分，再将 $h$ 增至 $2h$ 用凸性即得所述场上界。

再看 $Q_{4r}$ 的正边界，在 $Q_r$ 内给所有点加统一的场 $h$。[两端扭转的增压比较](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)中保留内部真实增压，用增边增场至全格得
$$
       h |Q_r| m_{5r}^+\le |Q_r|P_b(h)+ C_b r .
$$
左边用区域单调性及 Jensen，右边的最后一项仍只用裸梯度。取 $h=r^{-(p+4)/(p+2)}$，由 $P_b(h)\le h M_b(h)$ 得 (3) 第二式。最后两式分别由[易轴压强的幂次版本](tilt.md#在可求和的尺度上取场)和[薄层投影 (2)](slab.md#结论)给出。前者在假设中间温带内可先把 $b$ 增到 $(\beta_\chi,\beta_c)$ 中，在 $b<\beta_\chi$ 则由[可和区稳定性](../disorder/stable.md)小易轴下磁化为零。薄层只需在 $b$ 处计算。

(1) 还把[单源叉积通量](../../../ising-to-o-n/work/xy-threshold/profile.md#同一壳上的放大要求)在假设中间温带的逐壳下界提高到 $\sum_{R\le|x|<2R}j_d(x)^2/G(x)\ge c R^{p-1}$。仍缺与温度预算的上界。允许在该上界中损失比 $R^{p-1}$ 严格小幂的因子。

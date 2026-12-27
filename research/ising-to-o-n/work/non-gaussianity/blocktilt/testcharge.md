# 一张三色稳定表检验真实三荷的磁投影

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$，设 W。用[两访半幂相乘](diamond.md#结论)的 $z,g_R,b_R,k_R,C_h$。把[真实三荷可见性](../replica/visible.md#假设与结论)中的第一步改为一张多重仿射表，无需普通磁核是牛顿核，也不用单层磁窗张成整面预测。

## 结论

取 $R\to\infty$ 为同一 $3/2<\rho<2$ 的宽纪录，并设
$$
                     k_{\lfloor cR\rfloor}\lesssim_c k_R
                                     \qquad (0<c<1).               \tag{1}
$$
$f$ 是 $c R\le|i|\le C R$ 上的非负概率窗，$f_i\le C/R^3$，允许随格距变化。若
$$
                \pi[z_0^3\bar z_f^3]
                            =o(\sqrt{k_R}\,g_R^{3/2}),              \tag{2}
$$
则下文一张普通桥和余图上存在非负读数 $H_A,H_B$，满足
$$
         \mathbb E_* (H_A+H_B)\to0,\qquad
                        \liminf\mathbb E_*H_AH_B>0 .
$$
在下列任一附加条件下，这不可能，从而有
$$
     \boxed{\qquad
          \pi[z_0^3\bar z_f^3]\asymp\sqrt{k_R}\,g_R^{3/2}.
             \qquad}                                                \tag{3}
$$

* 全部向内二进尺度 $1\le d\le R$ 都是共同常数的宽纪录，且有某个 $\sigma<4$ 使 $k_d\lesssim (R/d)^\sigma k_R$。
* 或者满足末节的加权求和条件，允许部分内层不在宽纪录上。

不从宽纪录的定义单独推出任一附加条件。上界只用 (1)。事实上[三荷窗之间的比较 (1)](compare.md#结论)允许把 $f$ 换到 $e_1$ 附近固定小盒的光滑窗，在中间留正距反射面，两侧分别付 $\sqrt{k_R}$ 与 $g_R^{3/2}$ 即可。

## 先让两个一次系数消失

令 $A,B$ 为 $0,e_1$ 附近充分小的实心立方盒，在 $(1/2,4,0)$ 附近的固定小盒取非零非负光滑体窗，$w$ 为格点权乘 $1/(R^3\sqrt{g_R})$。取 $i/R\in A,\ j/R\in B$，置
$$
       X=z_i,\qquad Y=\bar z_j,\qquad U=s^1_w+\mathrm i s^3_w,
         \qquad H=X^2Y^2.
$$
有 $\pi H\asymp b_R^2,\ \pi[HXY]\asymp k_R$。后者在精确中心即为定义；由 (1) 及[跨空带格差](../../continuity/prediction.md#跨空带的微分)，在第一坐标留出正比 $R$ 间隙后，一步法向或横向差至多 $C k_R/R$，故两盒取充分小即可。

在 (2) 下，一致有
$$
       \pi[HXU]+\pi[HYU]=o(\sqrt{k_R}\,b_R).                       \tag{4}
$$
说明首项。由总荷，只保留 $U$ 投到 $\bar z_w$ 的分量，系数为 $1/2$。令 $v$ 为 $j$ 周围半径 $\epsilon R$ 上的光滑概率窗。取第一坐标约为 $R/4$ 的镜面把 $i$ 与 $j,w$ 分开。用 $\alpha=1/\sqrt2$，有
$$
       \lim_{\epsilon\downarrow0}\limsup_R
        \left\|\left(\frac{Y^2}{b_R}
                   -\alpha\frac{\bar z_v^2}{g_R}\right)
                          \bar z_w\right\|_{\rm RP}=0 .             \tag{5}
$$
确实反射平方只用[分离的一、二荷](../frame/rigid.md#分离词)，同侧都是同号，跨面边有严格正距。对窗内近碰可用[近面费用](diamond.md#近面费用)中至多二重的逐腿权去掉，先固定 $\epsilon$，再用跨面核的连续性让两项抵消。此步只须连续性，没有调用球平均。

另一侧 $X^3$ 的反射范数为 $O(\sqrt{k_R})$。替换后的普通三腿项在每个固定 $\epsilon$ 都趋零，由 (2) 与[普通窗比较](compare.md#结论)，允许把 $i$ 平移到零并将各窗平移。对另一个中心反向同证。这里和以下的一致性均可沿所选格点的任意进一步收敛子列证明。

## 两个自由变量和一个整块

固定 $m\ge1$，令 $\lambda=b_R/\sqrt{k_R}$，
$$
        P(a,b,t)=\pi\!\left[H(1+a\lambda X)(1+b\lambda Y)
                                      (1+t U)^{2m}\right]/\pi H .
$$
这是一张右半平面稳定的实多项式，各系数非负，如[四标签的平方根](diamond.md#四个标签的平方根)。常数项为一，二次项有界，特别 $at,bt$ 系数趋零。$t^2$ 系数只需分离的一、二荷和固定普通磁窗。于是全部系数有界，因为在 $a=b=t$ 上为偶实稳定的右半平面多项式，按 $1+\gamma t^2$ 分解后 $\gamma\ge0$ 的和有界。

还需消去只含 $a,b$ 之一的高次项。用 $b=0$，$a$ 替换为 $L a$，$L$ 是任意固定正数。取系数极限后仍有界的二次和与 $L$ 无关，故任意固定阶的系数界都与 $L$ 无关。送 $L\to\infty$，得所有带 $a$ 的系数为零；交换 $a,b$ 亦然。故极限有形式
$$
                          P_0(t)+ab P_1(t) .
$$
$P_0(0)=1,\ P_1(0)>0$，两者在 $\Re t>0$ 无零点，分别取 $a=b\to0$ 和在最高次除后取 $a=b\to+\infty$ 即知。对每个这样的 $t$，$ab$ 遍历除非正实轴以外的全平面，稳定性迫使 $P_1(t)/P_0(t)>0$ 为实数。解析性使此商恒定。读出所有固定阶，即
$$
     \boxed{\qquad
          \frac{\pi[X^3Y^3 U^{2m}]}{\pi[X^3Y^3]}
                    =\frac{\pi[X^2Y^2 U^{2m}]}{\pi[X^2Y^2]}+o(1).
             \qquad}                                                \tag{6}
$$

取 $m=2$。右侧有一致正下界，由[分离球谐](sphere.md#结论)，四条 $U$ 腿互不配对，另两种各接两条，内积均为 $1/2$，分离核为正。可只保留 $w$ 里四个互离小盒，用非负性及分离紧集极限。故在[有编号的指定配对](../arrival/linear.md)上，
$$
      \frac{27}2\,\|\Pi(ij,iw,iw,jw,jw)\|
                         =\pi[X^3Y^3 U^4]\gtrsim k_R.              \tag{7}
$$
系数是 $3^2\cdot4!/2^4$，两真根各留一枚标签互接。这里已经对两个小盒的每个位置同时成立，无需先在一对镜像点取得正下界再平移外窗。

## 一条桥上的两个非负读数

沿[余图两色检验 (4)–(6)](../replica/vanishing.md#一条普通桥上的非负读数)，在一条 $w\to w$ 普通桥的实际余图上给两根实轴 $a=1,2$ 各读绝对值 $y_i^a=\sqrt2 |s_i^a|$（包含余图半径），条件独立开出相应的 Ising 簇。记 $D_i^a$ 为含 $i$ 的簇，$v_D^a=\sum_{i\in D}w_i y_i^a$，置
$$
 \begin{aligned}
      H_E&=\frac1{R^3\sqrt{k_R}}\sum_{i/R\in E}\sum_{a=1}^2
                               T_i y_i^a v_{D_i^a}^a,
       & S&=\sum_{a=1}^2\sum_{D}(v_D^a)^2 .
 \end{aligned}
$$
$\mathbb E_*$ 表包含未归一普通桥的期望。可逐有限体积使用，以下均按先热力学上极限或下极限。由单次切口和 (2) 得 $\mathbb E_*H_{A\cup B}\to0$，因为一根轴每项的均值是 $\pi[z_i^3\bar z_w^3]/6$，仍可将 $i$ 平移到零。 在乘积中保留不同轴的项，按两个时序切桥及 (7)，得 $\liminf\mathbb E_*H_AH_B>0$。

若 $A_1,A_2\subset A$ 互距至少 $\eta$，还有
$$
        \mathbb E_*[S H_A H_B]\lesssim1,\qquad
        \mathbb E_*[H_{A_1}H_{A_2}H_B]\lesssim_\eta1 .              \tag{8}
$$
第二式交换两盒也成立。确实所引页证明中的两、三枚三荷与普通腿的指定配对界仍适用。具体地，分离的四处或八处同平面三荷反射只需[同距上界](diamond.md#近面费用)和 (1)。真点只有两处时沿第一坐标把 $A$ 对 $w,B$ 分开；取三处时把独占一盒的点与其余两处及 $w$ 分开。含 $w$ 的一侧作反射平方后，沿第二坐标把全部普通腿和真点分开。两处不同方向三荷的乘积在第一道反射前按[所引页的张成论证](../replica/vanishing.md#三枚三荷的分离费用)化为同一平面上互为共轭的方向，故第二道只用同平面三荷。与面窗相同，固定体窗的一切所需磁矩有界，镜像后仍留第二坐标间隙。逐簇求号和放开颜色限定于是给 (8)。

## 短距判据

以下是一份允许坏尺度的精确条件。对同盒两点 $i,j$ 以不小于 $1\vee|i-j|_\infty$ 的最小二进数 $d$ 分档，假设
$$
      \int T_iT_j V_q(i,j)\,d\mu_{ww}
                                     \le k_R W_R(d),\qquad
      \lim_{\eta\downarrow0}\limsup_R
          \sum_{d\le\eta R}(d/R)^3 W_R(d)=0 .                       \tag{9}
$$
只须在足够小的 $\eta$ 下选权。若全部小尺度是宽纪录，且有第一种附加条件，则[两访 (1)](diamond.md#结论)允许取
$W_R(d)=C(R/d)^{\sigma-1}$，$\sigma<4$ 恰给 (9)。

在一般 (9) 下，按边长 $\eta$ 分割 $A$，子盒记 $E_j$。对每一轴的格点和按簇作 Cauchy，留在 $S\le L$，再对同一簇两点作符号平均，恰以 $L$ 乘 (9) 的核计费，见[短距平方和](../replica/vanishing.md#短距只在二阶出现)。因每档至多 $C R^3d^3$ 对，得到
$$
      \lim_{\eta\downarrow0}\limsup_R
          \mathbb E_*[\mathbf1_{S\le L}\sum_j H_{E_j}^2]=0,
            \quad \limsup_R
          \mathbb E_*[\mathbf1_{S\le L}(H_A^2+H_B^2)]<\infty.
$$
后式只须先固定一个使 (9) 中和有界的网格，再乘格数。由 (8)，$S>L$ 时乘积 $H_AH_B$ 至多付 $C/L$。在余下事件，若 $H_A^2\le54\sum H_{E_j}^2$，由上述两式付 $o_{\eta\downarrow0;L}(1)$。否则在 $H_A>K$ 时将 $H_A$ 换成 $H_A^2/K$，其中非邻格已占至少一半，用 (8) 付 $C_\eta/K$。$H_A\le K$ 部分至多付 $K\mathbb E_*H_B\to0$。依次送 $K,L$ 之间的网格误差至零，即先 $K\to\infty$，再 $\eta\downarrow0$，最后 $L\to\infty$，与 (7) 给出的正下界矛盾。

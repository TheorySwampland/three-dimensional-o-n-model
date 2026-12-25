# 横向二荷增长项受初图二荷控制

**研究推导，待复核。** 取[高斯磁窗下横向二荷的奇异点对](../larger/pair.md#结论)的有限图列及记号，分量数 $N\ge3$ 固定。假定一共留出 $m+2$ 根空轴，$m\ge1$，其中两根给横向平面 $Y,Z$，另 $m$ 根包括 $X$。在零场图取 $m=N-2$。各实轴均为实际自旋坐标乘 $\sqrt2$，$\zeta=(Y+\mathrm iZ)/\sqrt2$。$F$ 非负，$G(F,F)=1$，磁四阶亏损趋零。对非负速率 $v$ 有
$$
 k_{ij}=\langle\zeta_i^2\bar\zeta_j^2\rangle,\qquad
    K(v)=\sum_{ij}v_i v_j k_{ij}\le C,\qquad
    b_i(F,F)=\tfrac12\langle\zeta_i^2\bar\zeta_F^2\rangle .
$$
这里 $k_{ij}$ 没有除以二。以下标 $t,h$ 表用 $e^{t X_h}$ 倾斜，无 $h$ 时取 $F$。

## 在奇异点对上也有相对上界

可以选取[奇异点对 (1)](../larger/pair.md#结论)中的同一张非负表 $e_{ij}$，使
$$
                  \boxed{\qquad m e_{ij}\le k_{ij}.\qquad}        \tag{1}
$$
也就是说，对每个固定实数 $t$，
$$
 \begin{aligned}
   \sum_{ij}v_i v_j |k_{ij}(t)-k_{ij}-t^2e_{ij}|&\longrightarrow0,\\
   \sum_{ij}v_i v_j\min\{e_{ij},b_i(F,F)b_j(F,F)\}
                                                 &\longrightarrow0 .
 \end{aligned}
$$

记前 $m$ 根空轴的磁读数为 $\mathbf X_F$。给定 $Y,Z$ 平面以外的全部坐标，剩下是确定振幅的零场 XY 图。故
$$
              W_{ij}=\mathbb E[\zeta_i^2\bar\zeta_j^2
                        \mid Y,Z\text{ 平面以外的坐标}]\ge0
$$
由角度展开成立。于是
$$
  \langle\zeta_i^2\bar\zeta_j^2 e^{u\cdot\mathbf X_F}\rangle
                       =\langle W_{ij}e^{u\cdot\mathbf X_F}\rangle
$$
是 $\mathbb R^m$ 上**非负测度**的矩母函数，其实参数取值只依赖 $|u|$。

用引文[按位置的归一化](../larger/pair.md#按位置的归一化)中的 $D_{ij}$。在那里的点对极限测度几乎处处，上一式除以 $D_{ij}$ 后的实参数极限为
$$
                      e^{|u|^2/2}(k_0+k_1 |u|^2).
$$
确实标量参数的收敛和 $k_2=0$ 正是该文的结论，利用 $m$ 根空轴间的旋转即可。此函数仍是非负测度的矩母函数。沿逼近该点的点对列，质量和任意固定指数矩有界，所以可取测度弱极限，固定指数矩也传到极限。但该函数相对于标准高斯测度的密度必为
$$
                         k_0+k_1(|x|^2-m)
$$
即用高斯分部积分和矩母函数的唯一性。故 $m k_1\le k_0$。引文的 $e_{ij}$ 因而满足 $\sum v_i v_j(m e_{ij}-k_{ij})_+\to0$。将其截为与 $k_{ij}/m$ 的较小者即得 (1)。

## 可用另一枚高斯窗提供分母

假设沿图列对每份可变的点对集 $E$ 有
$$
    \boxed{\qquad
       \sum_{(i,j)\in E}v_i v_j b_i(F,F)b_j(F,F)\to0
           \quad\Longrightarrow\quad
       \sum_{(i,j)\in E}v_i v_j k_{ij}\to0 .
        \qquad}                                                    \tag{2}
$$
例如在速率的支撑上，$b_i(F,F)\ge c b_*$，并有 $k_{ij}/b_*^2$ 关于质量元 $v_i v_j b_*^2$ 的一致可积包络，即可用 (2)。对 $E=\{e_{ij}>b_i(F,F)b_j(F,F)\}$ 先用上节的最小项，再用 (2) 和 (1)，在补集上直接用最小项，得到 $\sum v_i v_j e_{ij}\to0$。

进一步，取任意另一枚非负窗 $h$，只要求磁范数有界及
$$
                 3G(h,h)^2-\langle X_h^4\rangle\to0 .
$$
则对任意固定实数 $t$，
$$
              \boxed{\qquad
       \sum_{ij}v_i v_j |k_{ij}(t,h)-k_{ij}|\to0.
              \qquad}                                              \tag{3}
$$
这里不要求 $b_i(h,h)$ 有下界。固定 $0<\delta<1$，先用 $h_\delta=h+\delta F$。由[高斯回归](../arrival/gaussian.md#结论)，$h,F$ 的任何联合聚点都是联合高斯。因而 $h_\delta$ 除以磁范数后近高斯，其磁范数介于 $\delta$ 与统一上界之间。又 $b_i(h_\delta,h_\delta)\ge\delta^2 b_i(F,F)$，所以 (2) 仍成立。对经归一化的 $h_\delta$ 使用上一段，并取磁范数收敛的子列，即得 (3) 在 $h_\delta$ 的结论。

所用的高斯回归允许其余实轴预先带场。只对空轴中的磁窗使用该证明，逐次插入时用空轴闭锥方向，平面源取两根空轴，转动也限于这些轴。证明最后的实场协方差比较本已允许其余轴任意实场。

说明这里使用的场强连续性和撤去 $\delta$ 的依据。令
$U_{ij}(a,b)=\langle W_{ij} e^{a X_h+b X_F}\rangle$。对实 $|a|,|b|\le T$，两个一阶导数的模均可由
$$
            C_T\sum_{\alpha,\beta=\pm1}
                     U_{ij}((T+1)\alpha,(T+1)\beta)
            \le 4 C_T U_{ij}(T+1,T+1)
$$
上控。第一步用 $W_{ij}\ge0$，第二步用横向标签和实色配对使 $U_{ij}$ 的 Taylor 系数非负。对 $v_i v_j$ 求和，右侧由[非负物理量的磁源比较](imaginary.md#二荷的六腿矩)和磁矩界一致有界。在其余实轴保留实场时，同一证明成立，因所用的两个空轴源继续满足[平面荷源稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，而空轴的指定桥仍是带余实场的正测度。无插入的磁配分和导数也一致有界，且配分至少为一。因此在 (3) 的和中换回 $h$ 的费用至多 $C_t\delta$，令 $\delta\downarrow0$ 即得。

## 弱端的一个推论

以下取零场。若 $0\le u\le v$ 且 $B_u(h,h)=\sum_i u_i b_i(h,h)\to0$，(2) 和 $h$ 的近高斯性给出
$$
             G\left(h,\left(\frac{u_i b_i(F,F)}{G(i,F)}
                                      \right)_i\right)\to0,         \tag{4}
$$
其中零分母处取零。确实 (3) 给每个固定实数 $t$ 下横向二荷方差的上极限至多 $C$。按[大实场下的混合项](../larger/divide.md#大实场下的混合项)，
设右窗为 $g_u$，则 $t^2\limsup G(h,g_u)^2\le 4C$。这里 $B_u(h,h)\to0$ 保证两种二荷方向在极限律上同分布，且由 $h$ 自身近高斯和[回归 (2)](../arrival/gaussian.md#结论)，$t^{-1}\langle X_{g_u}\rangle_{t,h}-G(h,g_u)\to0$。若 $G(h,h)\to0$ 则直接用 $\|g_u\|$ 有界。送 $t\to\infty$ 得 (4)。

特别若 $g=g_v$ 的每一列非负子窗 $0\le h\le g$ 都满足上述近高斯假设，则[预留分母](../arrival/damped.md#在逐点下界中预留分母)的二分步骤可以对任意固定 $N\ge3$ 使用，只需以 (4) 代替那里的混合一访消失。结合[终窗交换](../larger/endpoint.md#只用承受二荷的一个六腿矩)和[非负物理量 (3)](imaginary.md#二荷的六腿矩)，即得对所有弱端的实际概率结论。此处 (2) 和子窗近高斯都是额外输入，在任意有限图序列上尚未从 $K(v)$ 有界和 $F$ 近高斯单独得到它们。

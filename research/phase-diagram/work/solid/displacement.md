# 同时移动外荷、实偏移和记录中心

研究推导，待复核。使用[任意线性读数](laplace.md)的有限图、符号及高斯尺度混合 $L_g$。本页在三荷比较中移动各项记录的中心。由此得到任意阶、任意数量的真实有向计数下降阶乘的两侧乘积下界。尤其可对每份记录用净数均值的平方收紧真实计数下界。

## 三种位移

对任意中性整数外荷 $p,q$、任意实边表 $h,k$ 和任意两张实记录 $y,z$，
$$
 \boxed{\qquad
 \frac{\sqrt{F_{y+z}(p+q,h+k)\,F_{y-z}(p-q,h-k)}}{F_y(p,h)}
                          \ge\frac{F_z(q,k)}{F_\circ(0,0)} .
 \qquad}                                                          \tag{1}
$$
这里每项的方向和混合测度在所有配分中相同。

证明固定各精度 $t_g$，记 $F_{T,y}$ 为这一项的配分。先按[固定全部精度 (2)](laplace.md#固定全部精度)，在两侧移荷式中用
$$
                  h+\sum_g t_g y_g w_g,\qquad
                    k+\sum_g t_g z_g w_g .
$$
配方的常数由 $(y_g+z_g)^2+(y_g-z_g)^2=2y_g^2+2z_g^2$ 精确合并，故固定精度时已得 (1)。再对左侧分子用 Cauchy，得到 (1) 右侧的固定精度表达式在实际精度律 $\Lambda_{p,h,y}$ 下的均值。对每个 $t_g$，
$$
   \partial_{t_g}\log\frac{F_{T,z}(q,k)}{F_{T,\circ}(0,0)}
      =\tfrac12\Big(\mathbb E_T(w_g\cdot I)^2
               -\mathbb E_{q,k,z}[(w_g\cdot I-z_g)^2\mid t]\Big)
                                                           \le0
$$
仍由固定精度协方差下界。因此用[精度的随机序](laplace.md#把精度全部积分)将该均值放低至 $\Lambda_*$ 下的均值，得到 (1)。

当 $L_g$ 是可归一的加性噪声密度、读数方案确定时，令 $P_{p,h}$ 为报告的密度。(1) 给出报告与移动后的报告的平方根内积下界
$$
     \int \sqrt{P_{p+q,h+k}(y+z)\,P_{p-q,h-k}(y-z)}\,dy
            \ge\frac{F_J(p,h)}{\sqrt{F_J(p+q,h+k)F_J(p-q,h-k)}}
                      \frac{F_z(q,k)}{F_\circ(0,0)} .
$$
若各方向在整数表上取整数值，噪声和 $z$ 也取整数，则可按计数测度读该式。

## 同时抽出一批箭头

记 $N_e^+,N_e^-$ 为参考向和反向的真实 Taylor 箭头数。取非负整数表 $r=(r_e^+,r_e^-)$，$\bar r$ 表示同时交换所有正负。令
$$
   U_r=\prod_e (N_e^+)_{\underline{r_e^+}}
                    (N_e^-)_{\underline{r_e^-}},\qquad
       (n)_{\underline j}=n(n-1)\cdots(n-j+1),
$$
零阶取一。则逐记录有
$$
 \boxed{\qquad
      \sqrt{\mathbb E_{p,h,y} U_r\ \mathbb E_{p,h,y} U_{\bar r}}
                                    \ge\mathbb E_* U_r .
   \qquad}                                                         \tag{2}
$$
同样适用于把 $U_r$ 换成任意非负线性组合，反向量取同一组合的 $U_{\bar r}$。

确实取 $d=r^+-r^-$、$b=\partial d$ 和 $u_g=w_g\cdot d$。按标号从表中拿掉所选箭头，其阶乘消去相应权，故
$$
   \mathbb E_{p,h,y}U_r
       =e^{h\cdot d}\prod_e(J_e/2)^{r_e^++r_e^-}
                            \frac{F_{y-u}(p-b,h)}{F_y(p,h)} .
$$
反向则 $d,b,u$ 同时变号。把 (1) 用于这两个配分，即得 (2)，组合用 Cauchy。特别是只用各总数 $N_e$ 的混合下降阶乘或普通幂时，同时反向不改变量，期望本身即有中心真空下界。

单条键取一枚箭头，(2) 给出
$$
 \boxed{\qquad
         (\mathbb E_{p,h,y}N_e)^2
            \ge(\mathbb E_* N_e)^2+(\mathbb E_{p,h,y}I_e)^2 .
     \qquad}                                                       \tag{3}
$$
所以真实计数的额外部分同时约束可预测的方向。即使直接报告的是含这条键在内的净数线性组合，右侧基准也只用同一读数在中心零处的真空图。

## 先读再标记的费用

取实际外荷 $p$ 且无实偏移。定好一批线性读数，各自加独立噪声。取任意键 $e$，记
$$
    g_e=\mathbb E_0 N_e,\qquad g_e^*=\mathbb E_* N_e,\qquad
    b_e=\mathbb E_p N_e-g_e,\qquad v_e=g_e-g_e^* .
$$
前三处无星的期望不条件于读数。有 $b_e,v_e\ge0$。取决于报告的任意事件 $H$，由 (3) 得
$$
 \begin{aligned}
   -v_e\Pr_p(H)
      &\le \mathbb E_p[(N_e-g_e)\mathbf1_H]
                   \le b_e+v_e\Pr_p(H^{\mathrm c}),\\
   \mathbb E_p
      \frac{\mathbb E_p[I_e\mid Y]^2}
           {\mathbb E_p[N_e\mid Y]+g_e^*}
      &\le b_e+v_e .
 \end{aligned}                                                       \tag{4}
$$
第一行上界只须对补事件用下界。第二行也允许进一步忘掉任意部分读数，由条件 Cauchy 即得。

若 $b_e>0$，实计数差除以 $b_e$ 在报告上的有符号律精确等于
$$
           (1+v_e/b_e)\,\widehat P_{p,e}-(v_e/b_e)P_{p,0},
    \qquad
   \frac{d\widehat P_{p,e}}{dP_{p,0}}=
                \frac{\mathbb E_p[N_e\mid Y]-g_e^*}{b_e+v_e},
$$
右侧两律均为概率。这个分解只取一份物理流，尚不能直接换成[合计表的单键改权](onset.md#匹配及亏量)。

若所有方向都只用键集 $B$，且 $e\notin B$，还有
$$
     0\le v_e\le J_e\big(G_J(e)-G_{J\setminus B}(e)\big)
         \le C_B'\sum_{f\in B}\ \sum_{i\in e,j\in f}G_J(i,j)^2 .
                                                                    \tag{5}
$$
最后常数只用键强统一上界。确实在中心图给定 $B$ 上全部有向次数后，余图是带确定外荷的普通流，故在 $e$ 上的总数均值至少为删图真空的均值，由 Ginibre。末步逐键恢复，用[普通四点配对](vacancy.md#单条路径的剩余权)上界每个两边协方差，再用点积单调性。若取[实心子层](onset.md#结论)中的稀疏键，(5) 可使 $v_e=o(1)$，但不保证它比 $b_e$ 小。

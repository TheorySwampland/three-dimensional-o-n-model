# 将盒内为正的势延到全空间

**研究推导，待复核。** 用[正势下的全程布朗律](../itinerary/identify.md)的 W、三维牛顿核、可积纪录、$N\ge3$。本页只要求纵势在所读盒内严格为正。应用于[面扫掠的紧支势](sweep.md)时得到严格留侧的**整条实际步列**在一致路径拓扑的极限，并允许在任意固定普通桥表的末图读。这也适用于直角盒内的扫掠。本页独立于[共截断的正倾斜](formal.md)。

## 盒内限制

取开坐标半空间或有界开直角盒 $D$，实窗 $f_\epsilon\in C_c^\infty(\mathbb R^3)$ 和纵势
$$
          p_\epsilon=G*f_\epsilon\to p>0\qquad\text{在 }C^\infty_{\rm loc}(D).
$$
对 $D$ 外不作要求。场为 $tX_{f_\epsilon}$。先送热力学及格距，再令 $(t,\epsilon)\to(\infty,0)$。允许固定 $f_\epsilon=f$。$g,l$ 为固定非负光滑紧支窗，$\mu_{gl}$ 为不接纵源的普通桥。按[实际插值](../itinerary/identify.md#结论)取定标总时长和曲线 $(T_R,X_R)$，终点后恒延拓，时长取通常拓扑，曲线取一致拓扑。

令 $B$ 为生成元 $\Delta/(4\pi\alpha)$ 的布朗运动，$\tau_O$ 为首次离开开集 $O$ 的时刻。参考测度为
$$
   \mathcal B^O_{gl}(F)=\frac1\alpha\int_O g(x)\,dx
       \int_0^\infty
        \mathbb E_x\!\left[\mathbf1_{\{s<\tau_O\}} l(B_s)
                                     F(s,B_{\cdot\wedge s})\right]ds.
$$
任意开直角盒 $K\Subset D$，$\mathcal A_K$ 表格步严格留在 $K$。对任意固定有限张表 $(g_i,l_i)$，每条都限于 $\mathcal A_K$，有
$$
 \boxed{\quad
  \int\prod_i \mathbf1_{\mathcal A_K}(\gamma_i)
       F((T_{R,i},X_{R,i})_i)\,d\Pi
       \longrightarrow
       \left(\bigotimes_i\mathcal B^K_{g_i l_i}\right)(F).
       \quad}                                                        \tag{1}
$$
$F$ 是有界连续测试，也允许在参考测度下几乎处处连续。不同桥可用不同子盒，只须这些子盒共含于一座紧含在 $D$ 的直角盒。特别是所读路径内的任意有限组硬盒命中及先后可按布朗律读，取事件边界为零测的测试即可。

## 只在盒外改变势

先固定 $\epsilon,t$。若 $G*f_\epsilon^+=G*f_\epsilon$ 在 $\bar K$ 的邻域，则两份场对左端格点测度的总变差趋零，甚至筛选可读全部格步和停留。具体在零场开给定各桥，在末图 $q$ 乘
$$
              \frac{\langle e^{t X_{f_\epsilon}}\rangle_{q,0}}
                   {\langle e^{t X_{f_\epsilon}}\rangle_{1,0}} .
$$
在任意有界筛选下，[局部化的磁投影](../longitudinal/shadow.md#在占用区域以外的磁读数)说明每个极限泛函对高斯纵色都有有界密度，且该密度只看 $\bar K$ 内的磁场。这里可先用稍大的盒，故格点边界取整无影响。归一高斯指数在该空间的投影仅依赖 $G*f_\epsilon$ 在盒内的值。两份积分的差在每个极限为零，选择差的符号即得总变差。正交性要求的是**势**相同，单有场窗本身在盒内相同尚不够。

固定 $\chi\in C_c^\infty(D)$，$0\le\chi\le1$，在 $\bar K$ 邻域等于一。固定非负、非零、光滑紧支的 $b$，取
$$
           p_\epsilon^+=\chi p_\epsilon+(1-\chi)G*b,\qquad
                   f_\epsilon^+=-\Delta p_\epsilon^+/(4\pi).
                                                                    \tag{2}
$$
于是 $f_\epsilon^+$ 有共同紧支撑，趋于用 $p$ 代替 $p_\epsilon$ 所得的 $f^+$，在 $C_c^\infty$ 收敛。对充分小 $\epsilon$，$p_\epsilon^+=G*f_\epsilon^+$ 在全空间严格为正，极限 $p^+$ 也如此。对固定 $\epsilon$，[正势全程布朗律](../itinerary/identify.md#结论)已经可用。

说明此处允许联合取大场极限的原因。在任意固定紧集，$p_\epsilon^+$ 有一致正下界。为使用[正终窗的抽取](../longitudinal/remove.md#结论)，对所需的每一批端窗选定同一非负光滑紧支 $w$，使
$$
       h_\epsilon^+=f_\epsilon^++\alpha wp_\epsilon^+
$$
非负且覆盖所需终窗。这只须在共同支撑和所需端窗上取足够大的平台。该文所用的带势投影同样适用**固定终窗**
$h^+=f^++\alpha wp^+$。事实上[负轴方程 (5)](../longitudinal/resolvent.md#给定额外整桥)的误差 $C/t$ 与场窗无关；换掉 $h_\epsilon^+$ 的差由共同正光滑包络乘 $o(1)$ 控制，固定场下横色磁矩的格距极限不依赖场。投影常数 $G(g,f_\epsilon^+)\to\int gp^+>0$。因此[可交换抽取](../longitudinal/remove.md#可交换抽取)直接用固定 $w,h^+$。同一处先给指定圈时，[横向平方与中心磁矩](../longitudinal/positive.md#还可先给若干指定圈)的上界也一致，全部磁窗可取共同包络，预测只读固定紧支势乘 $p_\epsilon^+$。于是[横向矩阵](../longitudinal/positive.md#横向矩阵的抽取)和可见轨迹的输入对联合极限成立。最后[排除瞬时偏移](../itinerary/signed.md#任意硬前势和一个正的新终窗)中同样取固定 $w$，差商后涉及的 $h_\epsilon^+,p_\epsilon^+\psi$ 都可按共同包络及紧区时间固定高矩换成极限窗，误差对硬前势一致。后续两色识别只用上述紧性和矩阵公式。这说明 (2) 的正势族也给出同一全程布朗律。

限制真实路径在 $K$ 内是该布朗律的连续集条件。坐标面首次触及时立即跨过，端点在面上为零测。插值格步与停留位置相差至多一个格距，可将各面内外移任意小正距离夹逼。因此对正延拓图的各条全桥同时取该限制，再用总变差比较，即得 (1)。

## 扫掠场中的严格留侧

现在非负光滑紧支 $h\not\equiv0$ 在 $D$ 内，$p=G_Dh$，$p_\epsilon$ 按[半空间](sweep.md#将负电荷放在面附近)或[直角盒](sweep.md#有界盒内的时间结论)构造。两者均满足前述内区光滑收敛。在带该场的图上先读任意固定普通桥表 $\Gamma$，端窗不必在 $D$ 内，保留全部资料。记其末图为 $q$。$g$ 是任意非负光滑紧支内窗，$l$ 为光滑窗，$0\le l\le C_0 h$。则
$$
 \boxed{\quad
     \int\left|\int_{\mathcal A_D} F(T_R,X_R)\,d\mu^q_{gl}
                                       -\mathcal B^D_{gl}(F)\right|
                                                d\Pi_\Gamma\to0 .
       \quad}                                                        \tag{3}
$$
$F$ 同 (1)。特别是**真实格步严格留在整个 $D$ 内**，允许取 $D$ 为盒子而不要求只留在内缩盒。公式同时覆盖硬命中、任意有限次序和总时长。可保留由固定紧区占时多项式控制的连续读数，理由为[固定阶时间矩](damped.md#绝对矩的半径)和高一阶截尾。

先给出两种 $D$ 上共同的总质量投影。取 $K_j\uparrow D$ 的开直角盒穷竭。按 (1)，空表时
$$
       \liminf\mu_{gh}(\mathcal A_D)
           \ \ge\ \sup_j G_{K_j}(g,h)=G_D(g,h)=:c .
$$
最后等式由参考桥单调收敛。另一方面在 $\mathcal A_D$ 上，任意非负紧支光滑外势 $v$ 的时间因子 $e^{-L(v)}$ 等于一。[外势扫掠 (4)](sweep.md#将负电荷放在面附近)给出递增外势，使 $\int e^{-L(v)}d\mu^q_{gh}$ 趋于 $c$，按 $d\Pi_\Gamma$ 积绝对误差。先在空表取差，由上述下界，未严格留在 $D$ 而外势未压低的质量趋零。此正误差由[给定表的比较 (4)](cone.md#给定额外普通桥)传回任意 $\Gamma$。因此
$$
           \int|\mu^q_{gh}(\mathcal A_D)-c|\,d\Pi_\Gamma\to0 .        \tag{4}
$$
其中盒子版本用扫掠的[有界盒外势结论](sweep.md#有界盒内的时间结论)。这里**没有**要求给定整个盒外真自旋的条件预测已知。空表时又得
$$
       \lim_{j\to\infty}\limsup
               \mu_{gh}(\mathcal A_D\setminus\mathcal A_{K_j})=0 .    \tag{5}
$$
加任意固定普通桥表后仍由上面的比较成立。

取 $g\not\equiv0$，$c>0$。对 $n$ 条实际 $g,h$ 留侧桥，各除以 $c$，记联合积分为 $Q_n$。由 (4)，它们对每个固定 $n$ 渐近投影一致且可交换。由 (1)、(5)，无额外表时任意固定条的实际路径联合极限恰为
$(\mathcal B^D_{gh}/c)^{\otimes n}$。确实每条超出内缩盒的误差可将其余各条列为固定普通桥，用 (5) 上控，再用参考紧含于 $D$ 的穷竭。对单条置
$$
           U_i=F(T_{R,i},X_{R,i})\frac{l(X_{R,i}(T_{R,i}))}
                                             {h(X_{R,i}(T_{R,i}))},
          \qquad \beta=\mathcal B^D_{gl}(F)/c .
$$
零分母取零，参考 $g,h$ 终点以 $h$ 加权故该处为零测。若 $F$ 只在 $\mathcal B^D_{gl}$ 下几乎处处连续，在 $l=0<h$ 的位置上乘积仍连续。由一、二条的联合极限及可交换性，
$$
        \limsup \int\left|n^{-1}\sum_{i=1}^n U_i-\beta\right|^2dQ_n
                                                  \le C/n .
$$
在 $Q_n$ 的末图再读任意 $\Gamma$ 和 $[0,1]$ 筛选。其总质量的二阶矩上极限与 $n$ 无关。事实上条件 Jensen 后用固定阶横色磁矩，展开成普通桥，再按 (4) 逐条投掉 $n$ 条留侧桥，见[经验界 (3)](empirical.md#无条件的经验界)。所以给第一条乘 $U_1-\beta$ 的积分，可交换成经验平均后由 Cauchy 控制到 $O(n^{-1/2})$。这个积分又由 (4) 可投回一条。最后送 $n\to\infty$，取筛选为误差符号的正负支撑，即得 (3)。

对任意 $D$ 内两端 $g,l$，也可将 $h$ 换成一列在穷竭内紧集上严格正的 $h_n$，对每个 $n$ 先取上述极限。由于 $g,l$ 固定，最终 $l\le C_n h_n$，右端始终为同一个 $\mathcal B^D_{gl}$，无需控制 $C_n$ 的增长。这里的纵场随 $n$ 改变。

本页的总变差比较只发生在每个固定场强的两张格点图之间。给定额外表时，(3) 的测试针对曲线和时长，未把任意格距相关筛选都认作有布朗极限。

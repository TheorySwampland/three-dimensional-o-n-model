# 在磁谱单位分开可见四阶和其余质量

**研究推导，待复核。** 沿用[内窗根表](spectrum.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期极限、W 和宽二荷纪录。以下全在先取得的连续极限上。$G$ 为主窗单位磁核，$S$ 为[完整四阶型](four.md#四阶型)。正交两色的四阶型写成
$$
              A(fg;hk)=S(f,h;g,k)+S(f,k;g,h)-S(f,g;h,k).
$$
要区别两种方式。第一种把两条振荡腿一起放在 $S$ 的一对内。第二种把它们一起放在 $A$ 的一对内。

## 两个分别半正定的部分

用[荷源坐标](spectrum.md#使用两荷源的一个平面)的 $u(p,h)=((p+h)/\sqrt2,(p-h)/\sqrt2,0,\ldots)$。定义
$$
       S_{\rm v}(p,p;h,h)=\tfrac12 V(u(p,h)),\qquad
                      S_\infty=S-S_{\rm v},
$$
$V$ 为[可见根的四次和](visible.md#结论)。两式在 $p,h$ 各为二次，由配平及四次多项式性可见，按两对极化。它们同样交换两对不变。写 $A_{\rm v},A_\infty$ 为相应的正交式。

对于任意实窗 $p$ 和任意非负连续窗 $h,k$，
$$
        \boxed{\qquad
                0\le S_{\rm v}(p,p;h,k)\le S(p,p;h,k).
               \qquad}                                             \tag{1}
$$
这允许对可见部分和无穷远部分各自作[两对的 Cauchy](../summable/average.md#两对变量的正性)。第一处不等式还允许 $h,k$ 只满足 $u(0,h),u(0,k)\in\overline{\mathscr H}$，其中 $\mathscr H$ 为[报告方向的凸包](hull.md#凸管)。

先取 $k=h\ge0$。固定 $h$ 后，$\Psi(tp,h)$ 的根均实，倒数按符号记作 $\gamma_j(p,h)$。由[实对称矩阵 (4)](spectrum.md#使用两荷源的一个平面)有
$$
      S_{\rm v}(p,p;h,h)=\sum_j\gamma_j(p,h)^2 .
$$
确实两边先对非负 $p$ 由配平成立，再沿 $p$ 与常数一张成的平面用矩阵平方的迹取二次延拓。该文先对非负扰动给表示，任意带号扰动加大常数即可。总的 $S(p,p;h,h)$ 在实稳定多项式逼近时恰为带号根倒数的平方和，因为它是负的二阶对数导数。去掉任何有限批最大正倒根及绝对值最大负倒根，取极限后再放开所去的批数，即得 $S_\infty$。

对混合 $h,k\ge0$，以上两种倒根的模各自随 $h$ 换成 $h+t k$ 不减，$t\ge0$。在多项式逼近上，$\Psi(p,xh+y k)$ 去掉指数后是实稳定的二元式，$p$ 只作实特化，允许带号。其在 $x=y=0$ 取值一。沿正象限的射线增加方向时，每个带号实根都向零移，证明见[实根的一侧运动](hull.md#每枚实根的运动)。这里仅用原点处非零及实稳定性，正负根分开处理。故任一有限段的平方和与去掉该段后的尾和均沿上述方向不减。先过逼近及格距极限再放开段长，所得两份二次型在 $h+t k$ 上均不减。在 $t=0$ 求导即证明 (1)。

说明第一处不等式的推广。固定任意实 $p$，沿第二荷的一致内点 $\mathbf1$ 加一个实方向 $h$。$p$ 特化后仍有第二荷的实稳定多项式逼近，故沿这张平面有[对角矩阵与有界扰动的表示](visible.md#一条实直线上的矩阵)。对角阵 $W_n$ 这次由 $\operatorname{tr}W_n^2$ 有界取极限 $W$，不要求它半正定。具体地，在第二荷源 $x\mathbf1+y h$ 上，行列式是
$\det(I-W_n(xI+y B_n))$，$\|B_n\|\le C_h$，外部指数至多一次。按模降序排列 $W_n$，逐坐标及弱算子取极限后，$W$ 在二阶 Schatten 类中。对任意固定 $x,y$，$W(xI+yB)$ 的平方迹等于 $\Psi(p,t(x\mathbf1+y h))$ 的所有非零根的带号倒数平方和。这里暂许复根。证明正是[二次和的左上块论证](square.md#二次型与整个乘积)：三阶及以上的对数系数用固定有限块截尾，极限固定阵的有限块特征值再以外幂的不等式去掉平方和尾部，由三次及以上的幂和辨认非零谱。因而这次平方和在 $x,y$ 上是一个二次型，与 $S_{\rm v}$ 在 $x\mathbf1+yh>0$ 的开集上一致，故在整张平面一致。

若 $u(0,h),u(0,k)\in\overline{\mathscr H}$，则 $\Psi(p,xh+y k)$ 实稳定。确实让第一组源和第二组源共同沿严格内部方向增加一份正虚部，用凸管后令这份增加量趋零，再用在原点取一。于是沿 $h+t k$ 的根倒数仍实，模仍逐个不减。对刚识别的二次和取一次导数，即得 $S_{\rm v}(p,p;h,k)\ge0$。此处只在极限函数上对扩大的锥作实稳定性判断，未将它用于无穷远部分。

## 频率平均

令
$$
           p(r)=\int_{|x|\le r}G(x)\,dx,\qquad
              q(r)=r^3/p(r),\qquad p_j=p((1+|j|)^{-1}).
$$
将盒子放在固定大平坦环面内，$e_j$ 为模一的指数函数。以下 $\chi,a$ 是固定非负光滑内支窗，$h_j=\chi e_j$。记
$$
   M_j=S(h_j,\bar h_j;a,a),\qquad
                  U_j=A(aa;h_j\bar h_j).
$$
相邻字母在 $A$ 的同一对内代表两根不同的腿。下标另加 $\rm v$ 或 $\infty$ 表示分别用相应部分。则有
$$
   \boxed{\begin{aligned}
       &0\le M_{j,{\rm v}}\le M_j,\qquad
               M_{j,{\rm v}}+|U_j|+|U_{j,{\rm v}}|\lesssim p_j,\\
       &\lim_{L\to\infty}
           \frac1{L^3}\sum_{|j|\le L}
                   \frac{M_{j,{\rm v}}+|U_{j,{\rm v}}|}{p_j}=0,
                   \qquad
           \frac1{L^3}\sum_{|j|\le L}\frac{M_j}{p_j}\lesssim1 .
   \end{aligned}}                                                    \tag{2}
$$
第一行右侧三个逐项上界，在两个高频相异时还有矩阵形式：以 $h_j,\bar h_l$ 代替 $h_j,\bar h_j$，上界可换成
$C_k\sqrt{p_j p_l}\,(1+|j-l|)^{-k}$，$k$ 任意。因而这些矩阵在两端各除以 $\sqrt{p_j}$ 和 $\sqrt{p_l}$ 后算子范数有界。式中用的是磁谱的单位，正 Yukawa 混合给出
$$
             \widehat G(\xi)\asymp p(1/|\xi|)\qquad (|\xi|\ge1).
$$
确实每份质量 $m$ 的核在半径 $r$ 球内积分可比于 $(r^{-2}+m^2)^{-1}$，常数与质量无关。

第一行左侧由 (1)。为证其余逐项界，用
$$
             \|G h_j\|_\infty\lesssim p_j .
$$
在[两条振荡腿 (3)](frequency.md#两根或三根横色)的分部积分中，按距奇点的半径 $d$ 分圈，导数放到核后该圈至多付 $C_k(|j|d)^{-k}p(d)$。$p(t r)\le t^2p(r)$ 对 $t\ge1$ 成立，因 $rG(r)$ 不增。所以所需和由 $k>2$ 给出。对可见部分用[各腿的有号势](slot.md#结论)，每条振荡腿各付 $C\sqrt{p_j}$。对 $U$ 用[同对的两条振荡腿](frequency.md#两根或三根横色)及同一分部积分。总频率的任意快速衰减由[共同平移](frequency.md#总频率的衰减)得到，这些类型中并无变化的分母。

## 小窗的两根腿

取非负光滑紧支窗 $\psi$，大小选成 $\widehat\psi$ 在单位球上有正的模下界。令 $b_x(y)=\chi(y)\psi((y-x)/r)$，在环面上积分 $x$。$r$ 足够小时支撑仍在给定的内紧集。记
$$
       M(b)=S(b,b;\mathbf1,\mathbf1),\qquad
          M_{\rm v}(b)=S_{\rm v}(b,b;\mathbf1,\mathbf1).
$$
则
$$
       \boxed{\quad
         \int M(b_x)\,dx\lesssim r^3p(r),\qquad
         \int M_{\rm v}(b_x)\,dx=o(r^3p(r)).
         \quad}                                                     \tag{3}
$$
第一式用[两次报告 (1)](four.md#结论)得 $M(b_x)\lesssim p(r) S(\mathbf1,\mathbf1;\mathbf1,b_x)$，再用 $\int b_x\,dx\lesssim r^3\mathbf1$。

第二式用[单侧源矩阵 (4)](spectrum.md#使用两荷源的一个平面)，固定第二源为 $\mathbf1$。记该处的对角算子为 $\Gamma$，$\gamma_j$ 暂记其正对角元。对 $b_x$ 的矩阵为 $\Gamma^{1/2} B_x\Gamma^{1/2}$。由 $\|G b_x\|_\infty\lesssim p(r)$，有 $0\preceq B_x\preceq C p(r) I$。按[头部的一次迹](spectrum.md#对低次序的根只用一次迹)，对任意 $\delta>0$ 有
$$
       M_{\rm v}(b_x)\lesssim
          \left(\sum_{\gamma_j>\delta}\gamma_j (B_x)_{jj}\right)^2
            +p(r)\sum_{\gamma_j\le\delta}\gamma_j^2 (B_x)_{jj}.
$$
相同根上 $(B_x)_{jj}$ 的和由[留数 (8)](spectrum.md#逐个压缩和空间平均)给出。它关于 $b_x$ 正线性，且在 $\mathbf1$ 上取重数。因此第二项的积分至多
$C p(r)r^3\sum_{\gamma_j\le\delta}\gamma_j^2$。

固定 $\delta$，第一项为有限正泛函 $\ell_\delta(b_x)$ 的平方。该泛函满足
$\ell_\delta(f)\lesssim_\delta\|G f\|_\infty$ 对任意非负内支窗成立，仍由矩阵上界得到。故它在所取内紧集上有一次可积密度，由核的可积幂界及开集逼近即可。把密度截成有界部分及质量至多 $\epsilon$ 的正尾。有界部分作用于 $b_x$ 给 $O_{\delta,\epsilon}(r^3)$，而尾项至多 $C_\delta p(r)$，积分至多 $C\epsilon r^3$。由于 $q(r)\to0$，先送 $r\downarrow0$ 再送 $\epsilon\downarrow0$，得到这一平方的积分是 $o_\delta(r^3p(r))$。最后令 $\delta\downarrow0$，即证 (3)。

## 折回磁谱

由 (1)，在 (3) 的固定一对内也可将 $\mathbf1$ 换成 $a$，只损失一致范数常数。按 $x$ 积分并展开 Fourier 级数，左边变成固定正常数乘
$$
              r^6\sum_j|\widehat\psi(rj)|^2 M_j
$$
及其可见部分。只须对光滑窗的绝对收敛级数逐项积分。由 $M_j\ge M_{j,{\rm v}}\ge0$ 及 $\widehat\psi$ 的下界，取 $r=1/L$，$p_j\gtrsim p(r)$ 于 $|j|\le L$，即得 (2) 第二行有关 $M$ 的两式。这里同样允许固定一对是 $\mathbf1$。

还要在换配对方向时取绝对值。设 $h$ 为 $h_j$ 的实部或虚部，由[单腿有号次序 (2)](slot.md#一根有号腿的次序)及[把方向推到零方向 (5)](spectrum.md#把矩阵上界从一致范数换成磁势)，
$$
               u(0,C\sqrt{p_j}\,\mathbf1\pm h)
                                         \in\overline{\mathscr H}.
$$
所以由 (1) 的扩大版本，作为实对称型有
$$
       \pm S_{\rm v}(\cdot,\cdot;a,h)
                       \preceq C\sqrt{p_j} S_{\rm v}(\cdot,\cdot;a,\mathbf1).
$$
在右边半范数下用双线性不等式，得
$$
             |S_{\rm v}(a,h;a,h)|\lesssim
                         \sqrt{p_j M_{\rm v}(h)}.
$$
由 $A_{\rm v}(aa;hh)=2S_{\rm v}(a,h;a,h)-S_{\rm v}(a,a;h,h)$，分别代入实部和虚部再相加，使用频率平均的 Cauchy，得到 (2) 中 $|U_{j,{\rm v}}|$ 的结论。

这样，对光滑大窗检测的两种高频排列，任何磁谱单位中**平均不消失**的质量都须由无穷远的四阶余量承担。这里的平均按三维频率球取，尚未断言每一条频率列都趋零。

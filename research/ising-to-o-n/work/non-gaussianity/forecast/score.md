# 两平面条件期望与小圈中心量的双侧指数矩

**研究推导，待复核。** 四分量三维零场最近邻单位球面，偶周期磁化率端点，先取该温度周期热力学极限，再沿 $3/2<\rho<2$ 的宽二荷纪录取格距极限。取有界非负紧支窗 $v$，用[两平面真势](../frame/analytic.md#势下圈表的矩)
$$
          tV_R(v),\qquad D=\operatorname{diag}(1,1,-1,-1),
                        \qquad 0\le t\le T .
$$
下面列出所需的矩条件。剂量范围由这些条件决定，没有假定它们已到磁极点。用 $\mathbb E_t$ 记加势后的无色圈均值，也用于给圈染色后的均值。以 $L_\gamma$ 记窗 $v$ 内第 $\gamma$ 枚圈的定标实际时间，$S_j=\sum_\gamma L_\gamma^j$。在格点读数中省略下标 $R$。

## 命题

取连续 $0\le\chi\le1$，在 $[0,1]$ 为一，在 $[2,\infty)$ 为零，定义
$$
   B_R=\sum_\gamma\chi(L_\gamma)L_\gamma^2-\mathbb E_0 S_2,\qquad
   W_R=\sum_\gamma\Phi(L_\gamma),\qquad \Phi(x)=\min(x^3,x).
$$
允许 $\mathbb E_0 S_2$ 发散。假设下列条件，常数在所用剂量上一致。

* 对定标大盒中的各小盒，具备[高次时间和 (1)](batch.md#假设)，并有[同号二荷表 (8)](batch.md#从同号二荷到-2)，后者只须对互异点。这里的时间表指未乘窗的空间测度，正二荷在优待平面内。
* 具有[势下圈矩 (2)–(4)](../frame/analytic.md#势下圈表的矩)及那里的 $S_3,S_4$ 各固定阶界。具体所用是任意固定间隔的两窗时间乘积和具备所有固定阶的界，以及按原图中心化的任意 $0\le h_{ij}\le1$ 两点和在二阶有界。对零势也作同一要求。以上均只用先去体积、格距的上极限。
* 可取[共同编号的无原子占用极限](../nullcone/wide.md#高次和)，保留各圈空间占用及三次、四次和。这可由上述小盒及分离两窗的矩界按所引分格及[三次和](../frame/analytic.md#势下圈表的矩)的分档得到。盒分面可取一般位置使边界零质量。

则沿任一 $(B_R,W_R)$ 的分布聚点 $(B,W)$，
$$
               \boxed{\qquad
                   \mathbb E_t e^{c (|B|+W)}\le C
                   \quad(c>0).
                       \qquad}                                    \tag{1}
$$
常数只读上述一致界。特别在零势、W 假设下这些条件都已具备。本页不把极限指数矩改成格点上一致的指数矩。

由[大圈指数尾](batch.md#结论)已有 $W$ 的结论，乘入有界 $v$ 只改变常数。要控制 $B$，将两平面各自的角图改权。二阶项只取相隔两组的标记。先固定间隔，按**固定系数**把条件均值和单调性传到极限，放开全部次数后才取对数。这样不必对格点角图预设一致指数矩。

## 相隔两组标记

给两组相距正数的有限盒并 $A,C$，取它们内的时间 $L_{\gamma,A},L_{\gamma,C}$，仍带 $v$。给每一枚圈分到的圆周图上，以 $\eta v$ 乘 $z^2$ 放在 $A$，同样权乘 $\bar z^2$ 放在 $C$，$z$ 取该圆周的两个实际坐标组成的复数。格点权另除 $R^3 b_R$。对应于该圆周的有序矩阵因子为
$$
 F_\gamma(\eta)=\tfrac12\operatorname{tr}
       \prod_{\rm 有序}
          \exp\{\eta\, dL_\gamma
           [\mathbf1_A w w^\top+\mathbf1_C\bar w\bar w^\top]\},
                       \qquad w=(1,\mathrm i)^\top .
$$
这里按圈内停留次序作积，每段 $dL_\gamma$ 是该段在窗中的时间。由[有序切口 (3)](../blocktilt/ordered.md#不同位置的矩阵次序)，每个非零选择须交替染色，$j>0$ 枚给 $2^{j-1}$，$j$ 为偶数。因此
$$
 \begin{aligned}
  &F_\gamma(0)=1,\qquad [\eta^2]F_\gamma=2L_{\gamma,A}L_{\gamma,C},
              \qquad 1\le F_\gamma(\eta)\le\cosh(2\eta L_\gamma),\\
  &0\le \log F_\gamma(\eta)
        \le 2\min(\eta^2 L_\gamma^2,\eta L_\gamma),\\
  &\big|\log F_\gamma(\eta)
               -2\eta^2 L_{\gamma,A}L_{\gamma,C}\big|
                                 \le C\eta^4 L_\gamma^4
                                            \quad(\eta\ge0).
 \end{aligned}                                                     \tag{2}
$$
末式在 $\eta L_\gamma\le1$ 用 Taylor 余项，其余用上一行。

给定无色圈，令 $\xi_\gamma=\pm1$ 为各圈独立的平面色号，条件均值 $\tanh(t L_\gamma)$。置
$$
      U_\pm(\eta)=\prod_{\xi_\gamma=\pm1}F_\gamma(\eta),
       \qquad b=\eta^2\mathbb E_0\sum_\gamma L_{\gamma,A}L_{\gamma,C},
       \qquad X_\pm=\log U_\pm(\eta)-b .
$$
先在格点作定义，$b$ 可随格距变化。固定间隔时它一致有界，去掉间隔时不使用这一点。

给定各点第一平面的真实平方振幅 $r$ 后，两份图独立，各为给定半径的圆周图。势只改 $r$ 的律，仍有[振幅格条件](../frame/sectorpair.md#先按同势的两轴分面)。因此 $U_+$ 的每个系数的条件均值是 $r$ 的递增函数，$U_-$ 的为递减函数。确实用[两种染色](../traceaxis/color.md#一份公共的底层测度)先给每一平面分配各点总时间，条件于它们后两份圈表独立。$U_\pm$ 的有序展开取条件平均，正好是相应角图在两组区域的二荷指数矩逐项展开。每一平衡词的条件均值是圆周字符矩乘实际半径幂，均为非负，并随该块的平方半径增加。

## 先传系数

固定 $A,C$。将 $U_\pm$ 各阶系数、它们的条件均值和两份条件系数律同时取极限。为此每个固定阶均有任意固定次幂的一致矩界。事实上 $[\eta^{2k}]U_\pm$ 至多为
$$
                C_k\left(\sum_\gamma
                        L_{\gamma,A}L_{\gamma,C}\right)^k ,
$$
因为各圈所取两号数目相等。由假设有右侧的矩界。固定阶的极限条件期望按有限阶配对及一致可积确定。更明确地，可以同时保留给定 $r$ 的两份系数表的随机概率分布，紧性由无条件紧性得到。用它们的有界连续函数测试两份系数表的有界连续函数，联合核恰为两份随机概率分布的乘积，取极限仍然成立。再以固定阶的矩界放开截断，便能把各阶条件均值读作该随机律上的积分。

两组系数表加权求和以后，在某个与间隔无关的 $\eta_0>0$ 上有
$$
                   \mathbb E_t U_\pm(\eta_0)<\infty .               \tag{3}
$$
这里 $U_\pm$ 已表示极限随机系数的级数。对 $U_+$，按[永久式求和](batch.md#从同号二荷到-2)用 (8) 即得，可依赖间隔的因子放在指数外。不必要求 $U_-$ 的另一份永久式，因为给定无色圈，每枚被选圈的负色概率不超过正色概率。下面说明为何此处可只用互异点。

对每个固定 $k$，在上面的系数界中逐圈把 $2j$ 枚标记任意两两分成 $j$ 对，每对恰有一枚来自 $A$ 和一枚来自 $C$。令正测度
$$
             \mathcal B_R=\sum_\gamma
                 (L_\gamma|_A)\otimes(L_\gamma|_C)
$$
在此式中 $L_\gamma$ 表带窗的空间测度。两枚不同标记若距离小于 $\delta$，对 $\delta<\operatorname{dist}(A,C)$ 它们必分属于两对。于是只须控制 $\mathcal B_R$ 的任一边缘在 $\delta$ 小盒的最大质量依概率趋零。取边长 $\delta$ 的盒 $Q$，用第一平面二荷的积分和正色条件概率至少 $1/2$，得
$\mathbb E_t\mathcal B_R(Q\times C)\le C_{A,C}\delta^3+o_R(1)$，因二荷两处相隔固定距离。二阶可更直接用两平面之差。按[势下圈矩 (3)](../frame/analytic.md#势下圈表的矩)，
$$
 \begin{aligned}
       \|\mathcal B_R(Q\times C)\|_2
       &\le C\,\mathbb E_t\mathcal B_R(Q\times C)
            + C\Big\|\Big(\sum_\gamma
                   L_\gamma(Q)^2 L_\gamma(C)^2\Big)^{1/2}\Big\|_2\\
       &\hspace{16mm}+ C_\varepsilon\Big\|\sum_\gamma
                  L_\gamma(Q)L_\gamma(C)L_\gamma^2\Big\|_2 .
 \end{aligned}
$$
这里把 $\tanh(tL)$ 拆成不超过小常数 $\varepsilon$ 的部分和至多 $C_\varepsilon L^2$ 的余项，前者吸收。后两项不能单凭每小盒 $O(\delta^d)$ 的界作并集。改在取二次幂后对盒求和，第一项的平方和为 $O(\delta^3)$，第二项的平方和由
$$
        \mathbb E_t\sum_\gamma
               (\max_Q L_\gamma(Q)) L_\gamma^3
$$
控制，第三项的平方和由
$$
    \mathbb E_t\left[
           S_4\sum_\gamma (\max_Q L_\gamma(Q)) L_\gamma^3
                        \right]
$$
控制。两者先去格距再缩小盒时趋零，由共同编号、四次和的高矩及逐圈无原子性。这就给边缘最大质量的结论。对另一边同理。按分离两窗和的高矩放开截断即可，毋须假设 $\sum_\gamma L_\gamma^2$ 在极限有限。

取 $0<\eta<\eta_0$。同时在联合极限中保留两个 $U_\pm(\eta)$ 的实际取值，可得它们等于上述极限级数。这里用依概率而非一次均值。确实
$U_\pm(\eta_0)\le\exp(C\eta_0^2\mathcal B_R(A\times C))$
一致紧，由逐圈的两号配对，单圈第 $2j$ 项至多为
$4^j(L_{\gamma,A}L_{\gamma,C})^j/(j!)^2$。
故从次数 $n$ 起的尾部可在依概率意义用 $(\eta/\eta_0)^n$ 压小。特别有 (3) 的极限一次矩，无需传递格点的整份期望。

## 对数的差

以下均在任一这样的联合极限中计算。先取 $\eta$ 充分小，与间隔无关。则
$$
       \mathbb E_t e^{4|X_+-X_-|}\le C,\qquad
               \mathbb E_t|X_+|+\mathbb E_t|X_-|\le C .             \tag{4}
$$
第一项在给定无色圈后用 $\sum\xi_\gamma\log F_\gamma$。单项取对数矩母函数，$L_\gamma\le1$ 时由有偏符号及 (2) 至多为
$C_T\eta^2 L_\gamma^3+C\eta^4 L_\gamma^4$，$L_\gamma>1$ 时至多为 $8\eta L_\gamma$。故格点条件上界是 $2\exp(C_T\eta W_R)$。保留 $W_R$ 取极限，用有界连续非负的 $W_R$ 测试支在紧集，左端先作下截去尾的有界近似，取极限再放开测试。由 $W$ 的指数矩即得。第二项只需再控制和的绝对值，按 (2) 及中心化两点和的矩界、$S_4$ 的一次矩可知。

以 $\mathcal Q$ 记前节的两份随机条件律，设
$$
                 Y_\pm=\log\mathbb E_t[e^{X_\pm}\mid\mathcal Q] .
$$
由 (3) 有限。两个 $Y$ 条件期望的取值是相反方向单调关联的。具体地，在任意实数 $h,k$ 上
$$
         \Pr(Y_+\ge h,\ Y_-\le k)
                        \ \ge\ \Pr(Y_+\ge h)\Pr(Y_-\le k).           \tag{5}
$$
有限阶部分和的条件均值在格点由振幅 FKG 满足 (5)。先用有界连续单调函数传到固定阶极限，按系数非负及单调收敛传到整个级数，取对数再用单调逼近即可。两个方向互换亦同。

由给定 $\mathcal Q$ 的独立性及 Jensen，
$$
 \mathbb E_t e^{4(Y_+-Y_-)}
       \le \mathbb E_t e^{4(X_+-X_-)},\qquad
 \mathbb E_t e^{Y_+-X_-}
       =\mathbb E_t e^{X_+-X_-}.
$$
交换正负一样。由 (4) 和 $Y_+\ge\mathbb E_t[X_+\mid\mathcal Q]$，两个 $Y$ 的一次绝对矩有统一界。取 $Y_-$ 的中位数 $m$，有 $|m|\le C$。用 (5) 得到
$$
   \Pr(Y_+\ge m+r)
         \le 2\Pr(Y_+-Y_-\ge r)\le C e^{-4r}\qquad(r>0).
$$
同理有 $\Pr(Y_+\le m-r)\le C e^{-4r}$，两号互换仍成立。因而 $\mathbb E_t e^{2|Y_\pm|}\le C$。由给定 $\mathcal Q$ 的独立性，
$$
      \mathbb E_t e^{Y_--X_+}=\mathbb E_t e^{X_--X_+},\qquad
                       \mathbb E_t e^{X_+}=\mathbb E_t e^{Y_+} .
$$
用 Cauchy 得 $\mathbb E_t e^{-X_+/2}\le C$，同样控制负号那份。遂有
$$
                  \mathbb E_t e^{|X_++X_-|/4}\le C .               \tag{6}
$$
只需在振幅条件以后恢复两个指数矩的对数。直接用符号差估计两份指数本身，会损失随真空二点增长的因子。

## 恢复中心量

由 (2)，
$$
       X_++X_- =
       2\eta^2\left(\sum_\gamma\chi(L_\gamma)L_{\gamma,A}L_{\gamma,C}
                     -\mathbb E_0\sum_\gamma L_{\gamma,A}L_{\gamma,C}\right)
                             +O(\eta W_R) .                         \tag{7}
$$
此处 $L\le2$ 时 $L^4\le 8\Phi(L)$，在 $L>2$ 时直接用 (2) 第二行。由 (6) 和 $W$ 的指数矩，括号内任一格距聚点有一致的双侧指数矩，指数与间隔无关。

在包含支撑的大盒内作有限格胞分割，给每胞独立公平正负号，$A,C$ 分别为两种胞的并。在胞界先留细缝。对有限多个着色使用同一子列，由 Jensen 可把 (7) 的括号先对着色平均。这给不同格胞上所有有序位置对的四分之一，仍在格距极限有统一的双侧指数矩。以下说明先填缝，再缩小胞径，括号的平均可恢复 $B/4$。

只须控制去掉的对。把它们的权写成 $0\le h_{ij}\le1$，有界窗权另给固定上界。设 $J_\gamma$ 为在相应圈上积分两点限制所得的量，$0\le J_\gamma\le L_\gamma^2$。把[中心矩的两平面比较 (3)–(4)](../frame/analytic.md#势下圈表的矩)连同证明中的均值比较用于此表，有
$$
  \mathbb E_t\left|\sum_\gamma\chi(L_\gamma)J_\gamma
                             -\mathbb E_0\sum_\gamma J_\gamma\right|
     \le C_T\,\mathbb E_t\left[
         \Big(\sum_\gamma J_\gamma^2\Big)^{1/2}
                             +\sum_\gamma J_\gamma L_\gamma\right].
$$
事实上平面色的偏差因子至多 $tL_\gamma$，补回 $1-\chi$ 的费用也由末项控制。对只保留不同胞而至少一点在缝中的对，先送格距再缩小缝，右端趋零。对同胞对，再送最大胞径到零，右端亦趋零。这正用三次和、四次和的共同编号收敛和逐圈无原子性，分割界面取几乎处处的平移。由下半连续性得 $B$ 的双侧指数矩，再与 $W$ 的界合并即得 (1)。

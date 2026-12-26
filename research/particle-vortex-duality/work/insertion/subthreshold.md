# 整个单分量零压区内部的二次主项

**条件定理，研究推导待复核。** 假设三维最近邻零场 XY 在 $\beta_\chi$ 的标准柱曲率一致有界。取格距 $1/R$、$\beta_\chi/2\le b_R\le\beta_\chi$ 的全格自由真空净流极限 $X$，且
$$
                     0<\lim_R Rm_{\rm ax}(b_R)=\mu<\infty .
$$
记 $a_2>0$ 为[有隙流的 Maxwell 系数](maxwell.md#连续真空的正系数)。对任一单位方向 $e$、任一实光滑紧支标量窗 $f$，
$$
 \boxed{\quad
        \lim_{L\to\infty}\frac1L\log\mathbb E e^{sX(f(\cdot/L)e)}
          =\frac{s^2 a_2}{2}\int |\nabla f\times e|^2,\qquad
                                      |s|\|f\|_\infty<\mu .
       \quad}                                                         \tag{1}
$$
收敛在此开区间内局部一致。这里是长度阶，低于[一般单分量上界](width.md#一致逼近与非均匀长波上界)中的体积阶。与[固定小剂量结论](maxwell.md)相比，保留整个所示区间，不给统一的 $O(L^{-1})$ 误差。

归一 $|f|\le1$，可设 $\|f\|_\infty=1$，在紧剂量区间取 $|s|\le s_*<m_0<\mu$。由旋转只需 $e=e_x$。原格取 $R$ 充分大，有 $R m_{\rm ax}(b_R)\ge m_0$。下界始终由[二次下界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)及[连续方差](maxwell.md#连续真空的正系数)给出。以下证上界。

## 脉冲只沿流向调制

固定 $0<\epsilon<1/10$。取非负光滑函数 $a$ 支在 $(0,1)$ 内，积分为一，$\sup a\le1+\epsilon$，作一周期延拓。令
$$
       H=\lceil C_1\log(2+L)\rceil,\qquad h=\lceil HR\rceil,\qquad
       a_t=h\int_{t/h}^{(t+1)/h}a(v)\,dv .
$$
$C_1$ 将充分大，可依赖 $\epsilon$。给 $f(\cdot/L)e_x$ 的格点线积分表 $A$，记时间键权为 $F_t(z)/R$，$z$ 为横坐标。取表 $A^j$ 把每层乘 $a_{t-j}$，对 $j=0,\ldots,h-1$ 平均恢复 $A$。用凸性上界其对数矩。先在大有限自由盒，把与测试相交的时间段两端平面钉到同一角，各段独立。对每个 $j$，非空板数至多 $CL/H$。无需冻结时间方向的原表。以下把板起点平移到零，并记板上的脉冲表为 $A'$。

在每板，$J$ 为普通内边，$h_{\rm w}$ 为左右两端内点层对应的场，来自通向钉扎壁的键。板的横向可用任意大的有限自由截面。以 $\mathcal C,\mathcal O$ 分别记[闭圈和场端开迹](reach.md)，$w_\gamma=w_\gamma(A')$。有
$$
 \begin{split}
      \mathbb E_{J,h_{\rm w}}\prod_{\gamma\in\mathcal C\cup\mathcal O}
                                      \cosh(s w_\gamma)
       &\le \mathbb E_{J,0}e^{s(I,A')}
                  \cdot\mathbb E_{J,h_{\rm w}}
                           \prod_{\gamma\in\mathcal O}\cosh(s w_\gamma).
 \end{split}                                                          \tag{2}
$$
只对开迹因子展开 $1+(\cosh-1)$。指定选取的一组开迹后，余图的普通边和场分别变成 $J^p,p h_{\rm w}$，见[抽迹积分](../shell/wire.md#幽灵开迹的分组)。在余图上还读全部闭圈的 $\cosh$ 乘积。对这些闭圈再作同样展开，不用任何场标签，撤场只使均值增大。此时剩下的是 $J^p$ 无场图的全指数矩，按纯虚增边不超过 $J$ 的无场全指数矩。再对第一组开迹求和即得 (2)。这样闭圈主项没有任何 Hölder 剂量代价。

## 三类余表的共同界

令
$$
       \Psi(t,z)=R^{-1}\sum_{l<t} a_l F_l(z),\qquad U(z)=\Psi(h,z)
$$
在本板上计算。沿用[两类端点的规约](width.md#左端与侧壁放在同一组)，这里只有时间左右两端。以 $D$ 为普通边的终点减起点差分，
$$
   B_-=A'-D\Psi,\qquad B_+=A'-D(\Psi-U),\qquad
   B_c=B_-+D\left(\eta(t/h)\sum_{i\in c}\rho_i(z)(U(z)-U(z_i))\right).
$$
右端用[板厚尺度的胞](linear.md#把右端胞放大到板的尺度)，边长 $h$，$\rho_i$、颜色 $c$ 及时间切口 $\eta$ 的约定同该文。取 $\eta$ 的支撑靠近右端，在 $a$ 的支撑之后。闭圈用 $B_-$。同壁开迹分别用 $B_-,B_+$，左右穿板开迹在右端第 $i$ 胞时读 $\pm U(z_i)+w_\gamma(B_c)$。特别 $|U(z_i)|\le h/R$，因为脉冲非负且平均一。

每张 $B$ 都满足
$$
          R\|B\|_\infty+hR\|\Delta B\|_\infty\le C_\epsilon H/L.
$$
对 $B_-$ 只留左场，对 $B_+$ 只留右场，对 $B_c$ 只留左场及该色右场，所留场 $g$ 与测试至少有 $c_\epsilon H$ 的物理间隔。允许全撤场。由[小剂量方差的分盒步骤 (3)](linear.md#先用小剂量方差再合计)，对每个固定 $T$，当 $L$ 充分大，
$$
                  \log\mathbb E_{J,g} e^{T(I,B)}
                                         \le C_{\epsilon,T} H .       \tag{3}
$$
具体每片按 $H/L$ 作剂量，在 $H$ 尺度有 $O_{\epsilon,T}(H^3/L^2)$ 的费用，片数 $O((L/H)^2)$。这个常数与任意大的横向截面无关。

## 闭圈给出无场板的原方差

在 (2) 第一项上用[单圈增压](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)。取大常数 $D_0$，在本节和下节可分别取值。直径不超过 $D_0 H$ 的圈，若有贡献，则落在 $O_{\epsilon,D_0}((L/H)^2)$ 张半径 $C_{D_0}H$ 的格盒之一。闭圈上 $w_\gamma=w_\gamma(B_-)$。将 $B_-$ 在相应盒稍外作光滑截断，记为 $\widetilde B$，其以 $H R$ 为格距倒数时的表范数至多 $C_{\epsilon,D_0}H^2/L$。用[局部指数界](guard.md#离正场有一段距离的小测试)，
$$
          \int \left[\cosh\left(\frac L{H^2}
                             w_\gamma(\widetilde B)\right)-1\right]d\nu_0
                                \le C_{\epsilon,D_0}.
$$
当 $L/H^2>2s_*+2$，以四次余项与该式比较，短圈对非二次项的总贡献至多
$$
                   C_{\epsilon,D_0,s_*}(L/H)^2(H^2/L)^4=o(H).
$$

直径大于 $D_0 H$ 的圈，在全板上用 $B_-$。将其切为 $O(H L^2)$ 张单位格盒表，对和用 Cauchy。由[远圈二次矩 (2)](reach.md#远场触及的损失)，
$$
            \int_{\operatorname{diam}\gamma>D_0H}
                         w_\gamma^2\,d\nu_0
                                \le C_\epsilon L^6 e^{-c D_0 H}.
$$
由 (3) 在 $T=2s_*+1$ 及[单圈与全矩](reach.md)的比较，
$\int w_\gamma^6 e^{2s_* |w_\gamma|}\,d\nu_0\le C e^{C_{\epsilon,s_*} H}$。Cauchy 后先选 $D_0$ 大，再选 $C_1$ 大，长圈的四次余项总和为 $o(H)$。所以 (2) 第一项的对数至多
$$
                      \frac{s^2}2\operatorname{Var}_{J,0}(I,A')
                                                        +o(H).        \tag{4}
$$

## 开迹不给长度阶的主项

将 (2) 第二项按[逐迹 Hölder 及删标签](guard.md#删去本组不用的标签)分组。$U(z_i)$ 的穿板常数项给固定指数 $p>1$，使 $p s_*<m_0$。它的对数上界为
$$
                   C L^2 H^2 e^{-(m_0-p s_*)H}=o(H),
$$
用[板厚胞的远端曲率](linear.md#先用小剂量方差再合计)，增大 $C_1$ 即可。各余项得到某个固定实剂量 $T$ 和对应的 $\gamma$ 分组。删去本组不需的正场，随后补上所有其余开迹的 $\cosh$ 因子即可上界，只须证明每组都有
$$
          \log\mathbb E_{J,g}\prod_{\gamma\in\mathcal O}
                           \cosh(T w_\gamma(B))=o(H).                 \tag{5}
$$

先说明一个用于长开迹的界。给任一物理单位盒 $Q$，任意场 $g$ 下，有
$$
          \int_{\rm 开迹}\mathbf1_{\{\gamma\cap Q\ne\varnothing,\
                           \operatorname{diam}\gamma>d\}}\,d\nu_g
                                                  \le C e^{-c d}      \tag{6}
$$
于充分大 $d$。以 $Q$ 中心为原点，在每一类都可删掉该类不需的场。若两端均在半径 $d/8$ 以外，直接用[远场触及](reach.md#远场触及的损失)证明中的触盒条数。若一端在半径 $d/8$ 内而另一端在 $d/4$ 外，按两端间的相对角曲率估计，把内端分 $O(d^3)$ 张单位格盒，每片距另一端场至少 $d/8-O(1)$，仍指数小。余下两端都在 $d/4$ 内的情形，路径必须触及 $d/2$ 以外。将这个外部作为目标组，用[任意目标的触及计数 (1)](../../../ising-to-o-n/work/xy-cft/arm/wire.md#记号与结论)。曲率仍可按内端分片估计。三者覆盖全部情况，得 (6)。

在 (5) 用一次 Cauchy 分开直径大于 $D_0 H$ 的长迹与其余短迹。长迹因子不等于一的事件概率至多为 $C H L^2 e^{-c D_0H}$，由 (6) 覆盖测试。事件上再用 Cauchy，因 $\cosh^2 v\le\cosh(2v)$，所得总指数矩由 (3) 在 $4T$ 处控制。取 $D_0$ 充分大再增 $C_1$，长迹项趋于一。

对短迹，按其经过的第一个**按固定盒序选取**的有效格盒分组，盒边长为 $H$，只计有非零读数的迹。该选择与方向无关。选中同一盒的轨迹全在其 $C_{D_0}H$ 邻域。以固定种颜色使同色这些扩大盒互离，按颜色作 Hölder，剂量只增加固定倍数。在一色中可以删掉每个扩大盒的出边及外部场来放大均值。确实在选迹展开中，删掉的边与标签都不在选迹上，余图配分比 $Z_{J^p,p g}/Z_{J,g}$ 对这些强度的导数非正，由 Ginibre 给出。盒序条件直接写在所选迹上，删边后可再补上盒内其它开迹的因子。这样变成互不相连的盒内开迹乘积。

在每个扩大盒内，$B$ 与保留场仍有 $c_\epsilon H$ 间隔，直接在 $H$ 尺度用[局部指数界](guard.md#离正场有一段距离的小测试)，按当前固定剂量的两倍取矩仍有统一界，因为实际重标剂量为 $O_{\epsilon,T,D_0}(H^2/L)$。另一方面有开迹碰测试的概率至多 $C_{D_0} H^3 e^{-c_\epsilon H}$，由远场触及的条数按单位盒计。分开这个事件再用 Cauchy，得每盒的开迹乘积均值至多 $1+C H^{3/2}e^{-c'_\epsilon H}$。共有 $O((L/H)^2)$ 盒，增大 $C_1$ 即得 (5)。以上各常数只需依次固定 $\epsilon,s_*,m_0$、Hölder 份额、$D_0$、$C_1$，最后才令 $L$ 大。

## 合回原方差

由 (2)、(4)、(5)，每板对数至多为其自由板方差的 $s^2/2$ 倍加 $o(H)$。删掉全图中通向所有时间壁的格边，恰留下这些无场自由板及若干不读测试的分支，因为脉冲在壁邻域恒为零。纯虚增边的二阶比较给各板自由方差之和至多为未钉扎全格的脉冲表方差。对每个 $j$ 均成立，故送自由耗尽以后得到
$$
     \log \mathbb E e^{s(I,A)}
            \le \tfrac12 s^2 \sup_{0\le j<h}
                           \operatorname{Var}_{\rm free}(I,A^j)+o(L).
$$
误差对充分大 $R$ 和 $|s|\le s_*$ 一致。固定 $L$ 先送格距，沿给出上确界的 $j$ 再取 $j/h\to\alpha$。每键上的两个平均之积与乘积的平均，在积分表上相差 $O_{L,\epsilon}(R^{-3})$；差表方差用逐键模界 $b_R\sum_e(\Delta A_e)^2$ 即趋于零。脉冲的物理周期 $h/R\to H$，极限方差对应光滑窗
$$
                    a(x/H-\alpha) f(\cdot/L)e_x .
$$
按[连续方差的正谱表示](maxwell.md#连续真空的正系数)，任一向量窗 $V$ 的方差不超过 $a_2\int|\operatorname{curl}V|^2$。脉冲只沿 $x$ 变化，故本窗上界至多
$$
                  (1+\epsilon)^2 a_2 L
                                       \int|\nabla f\times e_x|^2 .
$$
先令 $L\to\infty$，再令 $\epsilon\downarrow0$，完成 (1)。凸性给开区间内部的局部一致性。

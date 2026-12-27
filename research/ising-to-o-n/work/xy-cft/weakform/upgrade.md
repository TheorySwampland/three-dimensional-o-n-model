# 从单个弱矩的驻定根升到全部有限矩

**研究推导待复核。** 沿用[驻定势弧的互易](reciprocity.md)的共形基场与删中央格的通道。本页降低对驻定势的输入要求。关键是[整格转移在单个有限矩中的实谱](../modulus/moment.md)，特别是其三次方权的临界版本。此处只替换局部势代表。结论不要求原来交出的那份势的高阶实矩存在。

## 三次方权的势和根

取内部带符号置换及空间全立方不变量。对 $1<p<\infty$ 定义
$$
 \mathcal B_p=\left\{
     H=\sum_{r\ge0} H_r,\quad H_r\text{ 支在 }B_r,\quad
                 \sum_r(1+r)^3\|H_r\|_p<\infty\right\},
                 \qquad B_r=[-r,r]^3\cap\mathbb Z^3 .
$$
范数对全部此类分解取下确界。$\mathcal S_\infty$ 表所有有限矩且所有多项式层权均可取的不变测试。记 $\partial H$ 为[根改字总差](../modulus/letter.md#梯度和反向条件期望)，$\mathcal P=\sum_{a\in J_b}\mathcal L\tau_a$ 为实部的整格胞转移。用 $J_\lambda$ 表真实能量投影，$U_\lambda^{\rm cell}$ 表[整格右提升](../modulus/packet.md#结论)，与局部标记的幺幂矩阵区别。$\gamma_\lambda=b^{3-\lambda}$。

有以下三项连续性。
$$
  \partial:\mathcal B_p\to L^p(q)^{\rm alph},\qquad
  \mathcal P:\mathcal B_p\to\mathcal B_{p'}\ (1<p'<p),\qquad
  \partial H=0\Longrightarrow \partial\mathcal P H=0 .                \tag{1}
$$
第一项用单点条件概率下界和 $O((1+r)^3)$ 份平移。按给定 $B_R$ 的条件期望 $\Pi_R$ 截断在 $\mathcal B_p$ 中趋于原测试，因对 $r>R$ 每项只多付原权的固定倍。故定义不依赖分解。

第二项只需对 $H_r$ 做一次后验。从 $n_0=\lceil(r+b)/b\rceil+C_b$ 起，输出 $\mathcal L\tau_a H_r$ 的 $B_n$ 条件逼近满足
$$
        \|(1-\Pi_n)\mathcal L\tau_a H_r\|_{p'}
         \le C(1+n)^C e^{-c(n-n_0)}\|H_r\|_p \quad(a\in J_b).
$$
确实由[匹配分隔 (1)](../relative/matched.md#结果)，两次预测的条件律差的全变差有相应一阶上界。用两律之和控制差的变差测度，以 Hölder 取出 $1-1/p$ 次的全变差，先得一阶小量。两预测的 $p$ 阶上界为 $\|H_r\|_p$，插值即得。以 $2n_0$ 的条件平均作第一层，余层用指数尾，故只付 $C(1+r)^3\|H_r\|_p$。有限个小 $r$ 直接增大常数。

第三项沿用[两个根补法的耦合](../modulus/letter.md#给定同一份粗外表的两份细表)。两份细表 $A',A''$ 几乎处处只差有限位，各自边缘由 $q$ 的固定倍数上盖。第 $r$ 层在位置 $x$ 的差的一阶矩至多
$C\|H_r\|_p e^{-c_p(|x|_\infty-r)_+}$
由两表在外部不同的概率上界给出。故按 $x,r$ 的重和绝对可积，[根处的条件表达式 (5)](../modulus/letter.md#商上的作用)仍成立。若 $\partial H=0$，在统一满测集上任何指定有限改写的平移总差都为零，因单点下界保证有限改写后仍绝对连续，改写集合可数。于是所取两份细表的平移总差也为零。

对任意固定 $k$ 可逐步选稍降的 $p'$，从而在 $\mathcal B_p$ 上使用 $\partial\mathcal P^k$，结果与[弱矩传递](../modulus/moment.md#不扩大势的支撑费用)的 $T_k$ 一致。这里只在证明每个固定 $k$ 的恒等式时降矩，不据此推断 $k$ 一致估计。

## 一份有源的驻定方程

给 $H\in\mathcal B_p$、$G\in\mathcal S_\infty$，设
$$
                           \partial(1-\mathcal P)H=\partial G .
                                                                    \tag{2}
$$
则有 $\widetilde H\in\mathcal S_\infty$，使 $\partial\widetilde H=\partial H$。可以取
$$
 \boxed{\qquad
   \widetilde H=U_3^{\rm cell} J_3 H+
          \sum_{0<\lambda<3}
             (1-\gamma_\lambda)^{-1}U_\lambda^{\rm cell}J_\lambda G
          +\sum_{l\ge0}\mathcal P^l
                 \left(G-\sum_{\lambda\le3} U_\lambda^{\rm cell} J_\lambda G\right).
       \qquad}                                                     \tag{3}
$$
若 $E_3$ 在规定对称性下为空，首项取零。所有非衰减提升都属于 $\mathcal S_\infty$，最后一项在其每个范数绝对收敛，见[所有有限矩的势谱](../relative/variation.md#整格势在所有有限矩的谱尾)。从而对每个 $w$ 有
$$
                |\widetilde H|_w\le C_{w,p}
                      \big(\|H\|_{\mathcal B_p}+|G|_{w'}\big).
$$
其中 $w,w'$ 指任一给定有限矩和多项式权及某个较高的选择。首项若要仅依赖 $\partial H$，可以把 $J_3H$ 正交投到 $\ker(\partial U_3^{\rm cell})^\perp$，对正交补先取实部空间再复化。

**证明。** 用 (1) 对 (2) 逐次作用，得到
$$
              \partial H=\partial\mathcal P^k H+
                                  \sum_{l=0}^{k-1}\partial\mathcal P^l G .
$$
由[三次方权无额外余量时的极限](../modulus/moment.md#不扩大势的支撑费用)，第一项在一阶平均等于
$$
          \sum_{0<\lambda\le3}\gamma_\lambda^k
                        \partial U_\lambda^{\rm cell}J_\lambda H+o(1).
$$
该结论对每份固定 $H$ 即可。第二项按[全部有限矩的谱尾](../relative/variation.md#整格势在所有有限矩的谱尾)求有限几何和。真空被根梯度消去。右侧是有限个严格增长的实幂、一项 $k$ 的倍数、常数加 $o(1)$。左侧与 $k$ 无关，所有增长项必须消失。保留常数便是 (3) 的根梯度。对零梯度的 $H$ 也有 $\partial\mathcal P^kH=0$，由同一比较知 $\partial U_3^{\rm cell}J_3H=0$，证明最后所述的独立性。

## 每一阶只验一次弱矩

用 $h$ 表形式势，常数项零。把右端基准对数比减去，记输出根的对数比变化为 $\Psi(h)$，即[驻定根方程](../relative/formal.md#输入的精确意义)中用省根后验 $\mathscr L_{-0}(h)$ 预测各个 $K_0(c\mid A)$ 再取两字母的对数差。对 $\mathcal S_\infty$ 的形式势，即使没有驻定条件，[后验微分 (7)](../relative/variation.md)给
$$
      \Psi(h)=\partial\,\mathcal T(h),\qquad
      \mathcal T(h)=\int_0^1\sum_{a\in J_b}
                        \mathscr L(\theta h)\tau_a h\,d\theta
                  =\mathcal P h+O(h^2).
                                                                    \tag{4}
$$
积分只是有限多项式。微分用有限后验的 Bayes 公式，所用分母是该后验自己的预测概率。该公式及[零根梯度的消去](../relative/variation.md#零根梯度的整格方向)在这里均不需要 $\nu$ 已经驻定。

给一元弧或任一有限维局部系数代数，按极大理想 $\mathfrak n$ 的幂逐次定系数，取固定线性分裂。在第 $j$ 步，假设已取低阶 $\mathcal S_\infty$ 势 $h_{<j}$，并在这些阶上满足 $\partial h=\Psi(h)$。在 $\mathfrak n^j/\mathfrak n^{j+1}$ 中令
$$
             G_j=[\mathcal T(h_{<j})-h_{<j}]_j .
$$
假设存在一份 $H_j\in\mathcal B_{p_j}$，某个 $p_j>1$，使
$$
                      \partial(1-\mathcal P)H_j=\partial G_j.        \tag{5}
$$
则依 (3) 选取 $\widetilde H_j$，在当前阶加入它即仍满足驻定根方程，并且根梯度正是所给的 $\partial H_j$。逐阶得到一份全 $\mathcal S_\infty$ 驻定势，故[标量磁混合核的互易](reciprocity.md)可用。允许每阶的 $p_j$ 都不同。这一版本的非线性源总用已升级的低阶代表计算，从未将两枚只有临界三次方层权的测试直接相乘。系数代数非分次时，$-h_{<j}$ 的当前阶按选定的分裂取，故 (5) 同样成立。对于根投影相同的低阶代表，由 (4) 及零根梯度消去，源的根梯度相同。

## 一次给定的分阶弱势

另有不必预先递归换代表的情形。若输入是一份满足[分阶驻定根方程](../relative/graded.md#形式根相容)的势，正阶只需属于该文的 $\mathcal S_{q_j}$，其中 $q_j=(m+1)/j$，$\mathfrak n^{m+1}=0$。也允许其它指数，只要每个乘积中势因子的倒数之和严格小于一。则可直接升级成同根梯度的 $\mathcal S_\infty$ 势，省根及完整后验对各固定柱测试的系数不变。

下面补足消去零梯度方向的实矩细节。取固定有限阶的混合项，一枚方向为 $r\in\mathcal S_{p_0}$、$\partial r=0$，其余为 $r_i\in\mathcal S_{p_i}$，$\sum_{i\ge0}1/p_i<1$。给定有界柱 $F$，在省根或全报告的后验导数中，对 $r$ 的所有平移插入求和，结果为零。证明沿用[零根梯度的整格方向](../relative/variation.md#零根梯度的整格方向)，只须在平均意义下处理每一个系数。

* 先分拆有限盒的条件累积量。对于给定位置 $x$ 的 $r$，含 $F$ 与该枚插入的条件累积量在两点间有空档。在输出盒半宽 $n\le C(1+|x|)^3$ 且含该势中心时，按[空档论证](../relative/variation.md)取局部半宽 $(1+|x|)^{1/6}$，有限个插入的截尾可取任意负幂，有限分拆的代价仅为体积的固定幂。空档在根与另一端之间，实际平均下有指数小量。$n$ 超过此门槛时，由[分阶混合估计 (5)](../relative/graded.md#有限阶混合算子)和该处的截断证明先换到门槛大小的盒，误差仍是任意负幂。故 $x$ 可绝对求和。
* 只留 $|x|_\infty\le D$，取 $n=\lceil C(1+D)^3\rceil$ 的盒，误差趋零。把 $R_D=\sum_{|x|_\infty\le D}\tau_x r$ 换成 $R_D^{\rm out}=E_q[R_D\mid A_{B_{\lfloor D/2\rfloor}^c}]$。二者在 $L^{p_0}$ 中的差快于任意负幂。正如[内部重抽](../relative/variation.md#零根梯度的整格方向)，两份真实样本只在里盒有差，总改字费为零，剩下的平移必须取半径至少 $D/2$ 的尾。由 Hölder 和各层的快速尾，换入 $R_D^{\rm out}$ 以及把其它插入截到 $D^{1/6}$，都能支付全部体积幂。
* 每个与 $F$ 同组的 $R_D^{\rm out}$ 可用宽度至少 $cD$ 的完整环带分开。把该组内外的条件联合律换成条件边缘积，包含两侧的累积量变为零。精确地，若某项涉及若干带有条件边缘或条件联合律的独立副本，可把它们都放在同一真实输出下。对其中被替换的因子取条件差测度的全变差，其余因子取相应条件概率，再和输出真律相乘，得正测度。其总质量为 $O(e^{-cD})$，且每个插入坐标的边缘均被两倍相应真律上盖。以各 $p_i$ 作 Hölder，留下 $1-\sum_i1/p_i>0$ 次的总质量，足够吸收位置总数和 $\|R_D^{\rm out}\|_{p_0}=O(D^3)$。这一步不需要外测试的二次矩。

逐次替换低阶代表时，其差满足刚证的条件，故不改更高阶的后验，也不改 $\Psi$。第 $j$ 阶剩下的单个未知项只在线性部分出现，正是 (5)，由 (3) 补齐。根变换的实部、截面上各阶已给的单点条件比因此保持。尚需在真实轨道上构造这样的弱势或有源根方程，不能从每份实际表各自有指数均值尾直接推出步长归一后的 (5)。

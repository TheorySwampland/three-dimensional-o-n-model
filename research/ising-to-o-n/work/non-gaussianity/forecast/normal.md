# 从弱桥实际时间恢复锥壳和的正态涨落

**研究推导，待复核。** 三维最近邻零场球面，偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂及旧路后合格初表 $q$。三分量取[真实锥壳时间](bell.md#结论)的检验，四分量取[四次单位根](../frame/lamp.md#结论)及[两区共轭](../fock/bicolor.md#混合的逐阶公式)的检验。先在有效尺度上固定几何及壳数取格距极限。本页估计均针对任意一份联合聚点，不能将格点指数矩直接带过极限。

## 结论

从任意非负弱端 $W$ 向 $f$ 开质量一的普通桥，再在末图取无色真空圈。记 $B$ 为真实终点，$L$ 为该桥的时间测度，$L_\gamma$ 为各真空圈时间测度。$U=\alpha G$，$\alpha=1/\sqrt2$，$G$ 是分离极限磁核。用[参考方差](variance.md#结论)的 $n$ 枚合格壳，$v=\sum_i w_i$，$\ell=L(v_B)$，$v_B(x)=v(x-B)$。允许对各壳预定自己的方向。取非负光滑终点权 $\chi$，支撑和壳均在许可内区，记 $\mathbb E_\chi$ 为乘上 $\chi(B)$ 的积分，$m=\int \chi f h$ 为其质量。则对复平面的任一固定紧集，
$$
  \boxed{\quad
        \mathbb E_\chi\exp\{z(\ell-n)/\sqrt n\}
                   =m\,\exp\{z^2 V_n/(2n)\}+O(n^{-1/2}).
        \quad}                                                       \tag{1}
$$
$V_n$ 是该页给出的确定二点积分。因而在共同的角直径至多 $\pi/3$ 的锥内，按 $\sqrt{V_n}$ 代替 $\sqrt n$ 归一时，右侧为 $m e^{z^2/2}+O(n^{-1/2})$。这包括沿固定极限取更多内壳，也包括每次重新选择合格图及弱端的极限，只需所有几何及增长条件统一。若需归一为概率，则还要 $m$ 有统一正底。

## 末图上的圈不能同时在许多远隔的壳上花时间

写 $x_{\gamma i}=L_\gamma(w_i(\cdot-B))$，$x_\gamma=\sum_i x_{\gamma i}$。对 $i\ne j$，有
$$
      \mathbb E_\chi\sum_\gamma x_{\gamma i}x_{\gamma j}
                                     \lesssim 2^{-|i-j|}.            \tag{2}
$$
确实先将终点区分成有限份，使每份上两座壳的平移支撑留有正间隙。分块数此处可依赖当前固定半径。在[跨区二访 (1) 和混合的逐阶式 (3)](../fock/bicolor.md#混合的逐阶公式)用 $w_i,w_j$ 作为两种势，取参数各一次。左侧开链的两次时间与右侧对应项相等，由[有序二访 (1)](../frame/restart.md#结论)及移动终点测试。余下的左侧包括所求同圈项及非负二访余量，右侧只有真空二点，正是
$$
          \frac N2\left(\int_{\text{该份终点}}\chi f h\right)
               \iint w_i(x)w_j(y) U(x-y)^2\,dx\,dy.
$$
三分量用[分离的真空二点](../fock/majorant.md#结论)，四分量用[两个正交平面](../frame/tandem.md#结论)。两壳间积分至多 $C 2^{-|i-j|}$，由[壳算子 (2)](../frame/ring.md#壳算子)中的异壳平方和。终点质量相加恢复 $m$，不损失分块数。

由此对任意固定整数 $k\ge N$ 和有限 $p\ge1$，
$$
        \boxed{\qquad
       \left\|\sum_\gamma x_\gamma^k\right\|_{L^p(\mathbb E_\chi)}
                                      \lesssim_{k,p} n .
              \qquad}                                               \tag{3}
$$
先看单个壳，在[单位根单区公式 (1)](../fock/unity.md#逐阶公式)中只用它自己的势，得到
$$
            \mathbb E_\chi
                  \exp\left(c\sum_\gamma
                                 \min(x_{\gamma i}^N,x_{\gamma i})\right)
                      \le C .
$$
三分量用[实际真空级数 (1)](../fock/shellsum.md#壳势和结论)，同向根没有要扣的二次项，四分量直接用[真空行列式](../frame/lamp.md#为负实剂量保留全部闭圈)。这两处均取小正剂量，开链上界由[单壳正轴](bell.md#参考开链的两侧)给出。因此各 $\sum_\gamma x_{\gamma i}^k$ 在所有固定 $p$ 上一致有界。

固定 $k$ 个壳号，以 $Z=\sum_\gamma\prod_{a=1}^k x_{\gamma i_a}$ 记对应的项。按编号用 Hölder，它有各固定阶范数上界。当最小、最大壳号 $i,j$ 不同时，先从这两处各抽出半次幂，按编号和测度一起用 Cauchy，再对余下的总计 $2k-2$ 次幂用 Hölder，得
$$
             \mathbb E_\chi Z\lesssim
                     \left(\mathbb E_\chi
                           \sum_\gamma x_{\gamma i}x_{\gamma j}\right)^{1/2}.
$$
用 (2) 并在一次与高次之间插值，$\|Z\|_p\lesssim_{k,p}2^{-c_p(j-i)}$。按跨度求和，每一固定跨度 $d$ 最多有 $n(d+1)^k$ 份，得 (3)。

## 三分量的二次余量

现在 $N=3$。记 $\Delta$ 为[交替薄层去掉混合真空假设以后](mixed.md#结论)的同一份二次余量。把大于一的圈也按二次项扣除，置
$$
             Y=\Delta+\sum_{x_\gamma>1}x_\gamma^2.
$$
则
$$
        \boxed{\qquad
              \mathbb E_\chi Y=0,\qquad
                   \mathbb E_\chi Y^2\lesssim n .
              \qquad}                                               \tag{4}
$$
事实上在所引公式 (3) 取 $D=\operatorname{diag}(0,1,-1)$。开链没有外加势，$q_D=1/3$。左侧逐阶为
$$
       \mathbb E_\chi\left[
          e^{z^2 Y/3}\prod_\gamma
             e^{-z^2 x_\gamma^2/3} w_D(z x_\gamma)\right],
             \qquad w_D(u)=(1+2\cosh u)/3 .
$$
把单圈和指数分开只按形式系数读，不预设 $Y$ 有指数矩。二次项为 $\mathbb E_\chi Y/3$，右侧已扣二次项。由 $\log w_D(u)=u^2/3-u^4/36+O(u^6)$，四次项为
$$
          \tfrac1{18}\mathbb E_\chi Y^2-
                       \tfrac1{36}\mathbb E_\chi\sum_\gamma x_\gamma^4 .
$$
右侧四次项为 $O(n)$，直接用[最终连通分量](../fock/shellsum.md#保留最终连通分量)的逐项证明。四个标号不能分成两份各至少三个的分量，故在壳号上只付一次 $n$。这比在固定半径上直接用总级数上界强。用 (3) 即有 (4)。

## 用更大的实剂量控制复参数余项

令 $D=\operatorname{diag}(1,-1/2,-1/2)$，$q=q_D=1/4$，$w=w_D$。下式中的 $q$ 仅为数值。记
$$
       W(z)= e^{q z^2\Delta}
             \prod_{x_\gamma>1} w(z x_\gamma)
             \prod_{x_\gamma\le1}
                    e^{-q z^2 x_\gamma^2}w(z x_\gamma).
$$
在本节 $|z|\le A$ 固定，写 $u=z/\sqrt n$。对每个固定 $p\ge1$，有
$$
          \mathbb E_\chi
          \left| e^{u(\ell-n)}W(u)\right|^p\lesssim_{p,A}1 .
                                                                    \tag{5}
$$
只须取 $n$ 充分大。令 $s=4p |u|$，$J(s)=e^{s(\ell-n)}W(s)>0$。由[两种真空公式 (3)](mixed.md#结论)、[壳上的压强界](../fock/shellsum.md#壳势和结论)及[正轴开链 (3)](bell.md#参考开链的两侧)，$\mathbb E_\chi J(s)\lesssim_{p,A}1$。又 $|w(u x)|\le w(|u|x)$，因为 $w$ 的每个 Taylor 系数非负。由对数凸性，
$$
             |w(u x)|^p\le w(sx)^{1/4}.
$$
大圈直接如此比较，小圈及二次项按模比较，即得
$$
    \left|e^{u(\ell-n)}W(u)\right|^p
       \le J(s)^{1/4}
             \exp\left(C_{p,A}
                  \left(\frac{|\ell-n|}{\sqrt n}
                         +\frac{|\Delta|}{n}
                         +\frac{M}{n^{3/2}}\right)\right).
$$
指数的每个固定倍数有一致积分上界，第一项用[锥壳偏差 (2)](bell.md#结论)，后两项用[两侧指数矩](mixed.md#结论)及 Hölder 把 $e^{Cn}$ 取 $O(1/n)$ 次幂。再用 Hölder 得 (5)。

若
$$
             Z=|u|^2|Y|+|u|^3\sum_\gamma x_\gamma^3
$$
小于充分小的常数，则每个 $|u x_\gamma|$ 都小，将大圈二次项也扣掉后，$|\log W(u)|\lesssim Z$。其余区域用 $|W(u)-1|\le |W(u)|+1$，合得
$$
     |W(u)-1|\lesssim Z(1+|W(u)|),\qquad
                            \|Z\|_2\lesssim_A n^{-1/2}
$$
由 (3)–(4) 即知。结合 (5) 及[锥壳偏差](bell.md#结论)，
$$
           \mathbb E_\chi e^{u(\ell-n)}
             =\mathbb E_\chi[e^{u(\ell-n)} W(u)]
                                                   +O_A(n^{-1/2}).
                                                                    \tag{6}
$$

对真空因子用[多壳绝对级数 (1)](../fock/shellsum.md#壳势和结论)，
$$
           \sup_b |A_b(u,D)-1|
                       \le e^{C n|u|^3}-1=O_A(n^{-1/2}).
$$
在 (6) 的右端期望内再乘 $1/A_B(u,D)$，由 (5) 只多 $O_A(n^{-1/2})$。然后才用[混合式 (3)](mixed.md#结论)，允许有界复终点权，由线性即得。这样在终点积分**以前**精确消去真空因子，留下
$$
         \mathbb E_\chi e^{u(\ell-n)}
                 = e^{-nu} R_\chi(u)+ O_A(n^{-1/2}) .
$$
若在复参数下直接把参考开链取模再求和，可能多付 $e^{n(|u|-\Re u)}$，这里避开了这项。现在用[参考方差 (2)](variance.md#结论)及 $H(0)=m$ 即得 (1)。

## 四分量

取 $T=\operatorname{diag}(1,-1,\mathrm i,-\mathrm i)$，沿用 $u=z/\sqrt n$。这时
$$
        W(u)=\prod_\gamma w_4(u x_\gamma),
                  \qquad w_4(x)=(\cosh x+\cos x)/2 .
$$
由[正系数公式及行列式](../frame/lamp.md#为负实剂量保留全部闭圈)，正负实轴的 $W$ 都至少为一，参考行列式在小参数 $t$ 下至多为 $\exp(Cn t^4)$。和[两侧开链 (3)](bell.md#参考开链的两侧)合用，立刻得到
$\mathbb E_\chi e^{t(\ell-n)}\le C e^{Cnt^2}$，$|t|\le t_0$。

为证 (5)，固定 $p$，有 $w_4(x)^{4p}\le w_4(C_p x)$ 于 $x\ge0$。确实 $\log w_4(x)\asymp\min(x^4,x)$，分别在小实点、无穷远及中间紧区估计即可。$|w_4(ux)|\le w_4(|u|x)$，故仍取 $s=C_p|u|$ 及 $J(s)=e^{s(\ell-n)}W(s)$，用 (5) 的证明，只需保留 $\ell-n$ 一项。余项改用
$Z=|u|^4\sum x_\gamma^4$，由 (3) 其二阶范数为 $O_A(1/n)$。于是 (6) 成立。这时真空行列式与终点无关，其与一的差为 $O_A(1/n)$，再用同一参考方差展开即可得到 (1)。

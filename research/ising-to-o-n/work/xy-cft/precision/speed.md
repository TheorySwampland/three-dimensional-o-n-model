# 任意磁三次重数上的实际一步与固定柱

**研究推导，待复核。** 用[双向余量](depth.md)和[固定字母的重启](../analytic/chain.md)。基点 $P$ 无非磁三次正底，$q$ 就取 $P$ 的不动字母律，$r=\dim E_P$。群按[有限二面群](../analytic/anchor.md#选择有限内部群)预选。固定 $\ell=\log b$，在同一等比轴上 $t\to\infty$、磁律趋于 $P$。写 $p_j$ 为时刻 $t+j\ell$ 的实际表律。用 $\iota:E_{\rm coord}\to E_P$ 表[速度坐标的基](../analytic/drift.md#结论)在 $P$ 处的识别。

## 固定柱检测

在 $H_\nu(t)\ge e^{-t^\beta}$ 的列上，对任意有界固定柱 $f$ 有
$$
            (p_1-p_0)f
                   =\ell D_{\iota v(t)} f+o(w(t)).                    \tag{1}
$$
这里 $D$ 是[三次磁势的响应](../equator/reverse.md#结论)，$w$ 如[双向余量](depth.md)。未假设通过 $P$ 的任一条不动弧已经存在。

取任一子列使 $\iota v(t)/w(t)\to A\in E_P$。由[速度上盖与下盖](depth.md#实际速度的有效段)，$A$ 非零，在任何固定有界时移上给出同一极限。以下列出[强导数](../analytic/match.md#相对范数的收敛)和[固定核切向](../analytic/limit.md)中需要改用向量的部分。

* 固定重启深度 $n$，将 $p_{s,D}^n$ 在 $s\in[t,t+\ell]$ 的真实导数除以 $w(t)$。三角核按有限磁窗的指数函数展开，沿[整盒强收敛的碰撞估计](../analytic/match.md#相对范数的收敛)逐个磁词取极限。未微分项趋于 $P$ 的对应磁矩。由[保留时间位移的导数 (2)–(3)](../analytic/pair.md#不改数表时的导数)，各个固定互离词的导数极限是 $\mathcal V_P(A)$，因为 $D(Z(P))=0$。碰撞及 Taylor 尾界只用 $a/w$ 在固定偏移有界。实际方差单位的导数由同一比较的二次词给出。于是极限是 $P$ 上重启 $n$ 步的磁窗实验作一次 $A$ 插入，含单位的显式微分。
* 先按[同一链的重启 (6)](../analytic/chain.md#在同一条原格链上取两步)换两端，费用除以 $w(t)$ 趋零，因为 $L_w=o(M(t))$。再按[不同深度的强比较 (5)](../analytic/chain.md#不同重启深度的比较)积分一步。固定 $n$ 后取极限，令 $n\to\infty$ 得唯一的柱泛函
  $$
                \nu_A(f)=\lim\frac{(p_1-p_0)f}{\ell w(t)} .
  $$
  同一子列以 $t+\ell$ 为起点的极限也为 $\nu_A$，因为速度方向及归一不变。实际通道相同给 $\nu_A(K^* f)=\nu_A(f)$。这项相容性直接来自真实两步。
* [格胞插入](../analytic/fisher.md#球孔插入可按格胞分配)只用一枚维三标量和磁腿主项，估计随 $A$ 线性缩放。按[固定步核的递推 (4)](../analytic/limit.md#迭代中对一次格胞插入保留二阶范数)构造零和核。该处的显式导数取上述一次插入给出的单位导数。子、父球孔改位的 $-4\pi\lambda_A\log b$ 由二点的一次插入给出磁维数的变化，故同一抵消成立。这只比较两种计算同一磁窗插入的方式，未对一族 $P$ 作微分。核收缩后得到[固定核上的势](../analytic/limit.md#固定律上的实际势) $H_A$，满足
  $$
       \nu_A(f)=\sum_i E_q[f\tau_i H_A],
                    \qquad J_{<3}H_A=0,\quad J_3 H_A=A .
  $$
  用已证的 $\nu_A K^*=\nu_A$，按[只剩三次势](../analytic/limit.md#只剩三次势)即可将 $H_A$ 换成 $U_3 A$。因而 $\nu_A=D_A$，对所有速度方向子列如此，得 (1)。

## 同一参照的距离

固定 $1<\rho<2$ 充分靠近一，使用[真实整步 (2)](../analytic/chain.md#结论)的指数范围。令 $a\ge4$，$d_j$ 同[共同距离](input.md#共同上盖)，取 $d=d_0$。若 $H_\nu(t)\ge e^{-t^\beta}$，则
$$
 \boxed{\qquad
      w(t)\le C d^\gamma,\qquad
        \sup_{|j|\le A\log(e/d)}d_j\le C_A d
            \quad(1<\gamma<\rho,\ A<\infty).
        \qquad}                                                     \tag{2}
$$
给定这样的固定参数后，$d\to0$，所需任意固定倍时间深度都有[充分余量](depth.md#任意磁重数时的双向时间余量)。

确实 $p_0\to q$ 由[终端的真实实现](../analytic/cover.md#沿真实原格选步)给出，带权大盒尾自动小。$D_z$ 在 $P$ 的整个不变磁三次层单射，故有一组固定柱使 (1) 的最大差至少为 $c w(t)$。而 $p_1=p_0K,\ q=qK$，固定柱向前只增加固定半宽，故 $w(t)\le C d$，特别 $d>0$ 且 $\log(e/d)\le L_w+C'$。由[实际整步上盖](../analytic/chain.md#结论)、[短段速度 (3)](depth.md#实际速度的有效段)及概率开根距离的三角不等式，每个固定 $A$ 均有
$$
             \sup_{|j|\le A\log(e/d)}d_j\le d^{1-o(1)} .
$$
取 $\gamma<\gamma'<\rho$，在[整盒配对 (1)](../equator/reverse.md#结论)以 $d^{1-\epsilon}$ 为共同上盖，取 $\gamma'(1-\epsilon)>\gamma$，实际窗口可以先取足够长。对 $p_0-q,p_1-q$ 的同一一次项相减，在所选固定柱上得 $w(t)\le C d^\gamma$。再叠加一次真实整步上盖得 (2)。

因此可用[有限柱的检测 (3)](tangent.md#由有限柱检出同参距离)。以 $x=(p_0 f_i)_i,\ x_*=(q f_i)_i$ 取一组单射柱，有
$$
                 d\asymp |x-x_*|,\qquad
             |(p_1 f_i-p_0 f_i)_i|\asymp w(t).
$$
秩零时已有矛盾。主体结论只针对所述速度不被时间余项盖住的列，未要求其余时刻均满足这一下界。

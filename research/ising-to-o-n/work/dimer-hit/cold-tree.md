# 只需一棵强生成树的低温路径比较

固定顶点数上界 $n$ 及常数 $0<\kappa\le K<\infty$。取有限零场单位球面图，作用为
$$
                      \frac Nt\sum_{i<j}J_{ij} C_{ij},\qquad
                  0\le J_{ij}\le K,\qquad C_{ij}=s_i\cdot s_j .
$$
只要求 $J_{ij}\ge\kappa$ 的边包含一棵生成树。其余边可为零或以任意速率趋于零。取非自环测量点对 $e,f$，允许重叠、相同或没有实际作用。在电导 $J$ 上取转移电流 $T^0$，如[低温路径定理](cold-path.md)。定义带电导的路径和
$$
 \mathcal W_t(e,f)
     =\sum_{e=g_0,\ldots,g_{l+1}=f}
         \left(\prod_{i=1}^l t J_{g_i}\right)
                   \prod_{i=0}^l T^0(g_i,g_{i+1})^2 .                 \tag{1}
$$
中间边互异，均异于两端。$e=f$ 时只取直接项。各对相邻边按任一取向计算，平方不变。

## 定理

有仅依赖 $n,\kappa,K$ 的比较常数和 $t_0>0$，使对**全部整数 $N\ge2$** 和 $0<t\le t_0$，
$$
           \boxed{\qquad N\operatorname{Cov}(C_e,C_f)
                                   \asymp t^2\,\mathcal W_t(e,f).\qquad} \tag{2}
$$
特别低温时全部两键正关联，允许在退化极限出现割点。

另有仅依赖同一组参数的 $C,N_0$，使全部 $N\ge N_0$ 及**任意 $0<t<\infty$** 满足
$$
       |N\operatorname{Cov}(C_e,C_f)-L_{ef}(J/t)|
                                 \le (C/N)L_{ef}(J/t),                \tag{3}
$$
其中 $L$ 为[大分量的受限鞍点响应](cubic/cross.md#结论)。故对充分大的分量数，在全温区都有两键正关联。这里没有固定任何边权比值的正下界，唯一的强度条件是最大强度同阶的边能连通图。如果最强边只在若干互不相交的子图内，当前结论仍不足以覆盖全部尺度。

与[固定电导比的大分量结论](saddle-cold.md)相比，证明要处理两处变化。一是原电流为零时，通过一条很弱的边产生的新贡献，可能先于仅用强边的高阶贡献。二是即使逐阶找到了首项，若只有趋向零的边能让两键进入同一块，实际响应可小于 $t$ 的一切幂。下面分别处理。

## 余项也带两条不交路径

写 $m=\binom n2$。允许补上所有零强度边。只须沿任意 $t\downarrow0$ 的序列抽子列得到统一比较，最后用反例列论证。可以先假定全部边正，在结论中以连续性取到零值。取子列使 $J$ 及其边支撑极限 $J^*$ 固定。称极限强度正的边为强边，其余为弱边，强边图连通。

令 $D_*$ 为两条顶点不交的简单路权重乘积的和，分别从 $e$ 的两端到 $f$ 两端的某种排列，空路允许。这里只把**弱边** $J_g$ 计入权重。沿所取子列有
$$
                     \mathcal W_t(e,f)\gtrsim t^m D_* .               \tag{4}
$$
为证，给定两条这样的不交路，再加上两条有编号的测量边，就有经过这两条测量边的简单圈，允许二环。在 $J^*$ 的转移电流中，圈上的边按非零转移相连，所得图必连通。因为转移矩阵是边向量在正定内积
$\langle x,y\rangle=x^{\mathsf T}(\mathcal L^*)^+y$ 下的 Gram 矩阵，此处只在零和列上使用。若分成两组且组间正交，把沿圈的有向边向量相加为零，便使每一组自己相加为零，与简单圈的极小线性相关矛盾。故可在这些边中选一条从 $e$ 到 $f$ 的简单转移路径，全部转移在极限都非零。此路径只使用原两路中的部分弱边。因所取路径数有限、强边权有正下界、弱边权最终小于一，得到 (4)。两个测量边相同时直接用电阻的正下界。

取 $\eta=1/N$，使用[低温归一化](saddle-cold.md#归一化)的 $T_\eta,V_{\eta,f}$，$\eta=0$ 表示鞍点。对任意固定整数 $R$，令方括号表示截取到 $t^R$ 的 Taylor 多项式。写
$$
               E_\eta=V_{\eta,f}(e,e)-[V_{\eta,f}(e,e)] .
$$
有
$$
        |E_\eta|\lesssim_R t^{R+1}D_*,
     \qquad |E_\eta-E_0|\lesssim_R \eta\, t^{R+1}D_* .                 \tag{5}
$$
事实上[低温端的光滑估计](saddle-cold.md#在低温端一致的光滑估计)只用统一接地正定和电导上界，故仍适用。其余有限个较小分量数的各阶光滑估计由[北极积分](cold-step.md#坐标和条件展开)得到，同样只须强边图连通。于是去掉 $D_*$ 时 (5) 已在弱边变量的一致 $C^m$ 意义下成立。将各弱边改在零与当前值之间变化，强边保持不动。如果支撑内没有两条所需不交路，协方差由割点分解恒为零，$V_{\eta,f}(e,e)$ 及其全部低温系数也为零，$\eta=0$ 时按极限同样成立。故对误差只在弱边上作[逐坐标积分 (10)](saddle-path.md#按支撑控制误差)，每个非零项均带有两条不交路所需的弱边因子，得到 (5)。

## 两种形式扰动

以下对每个固定整数 $N\ge2$ 计算 Taylor 系数。暂时使用[低温差分方程](cold-path.md#精确差分方程)中的小参数，即把作用记作 $t^{-1}\sum J_g C_g$。固定 $N$ 时改用 $t/N$ 不改变下面的阶，最后恢复缩放。写 $\epsilon=\sqrt t$，按[阶的约定](cold-path.md#阶的约定)取子列，将 $\sqrt{J_g}$ 也放进可数个系数生成元。允许某个正量的阶大于所有整数。令
$$
 \begin{aligned}
      \alpha_g&=\nu J_g,\qquad
      \tau_g=1+\alpha_g/2,\qquad \sigma_g=\max(\tau_g,\alpha_g),\\
      b(e,l)&=\nu T^0(e,l)\big|_{\rm 未扰动},\\
      \delta(e,l)&=\min_{\text{转移路径}}
           \left[\sum_{g\text{ 为中间边}}\tau_g
                           +\sum_{\text{相邻两边 }u,v}b(u,v)\right],
                       \qquad \delta_e=\delta(e,f).
 \end{aligned}
$$
因此 (1) 的阶是 $2\delta_e$，且
$$
                     \delta_e\le\delta(e,g)+\tau_g+\delta_g .         \tag{6}
$$
所有非零点对间的代价均有限，允许大于所有整数。事实上正的完全图上共享端点的转移电流非零。零列仍约定阶为无穷。

引入两种代入
$$
 \begin{aligned}
       J_g^{(1)}&=J_g+\epsilon\sqrt{J_g}\,z_g,\\
       J_g^{(2)}&=J_g+\min(J_g,\epsilon\sqrt{J_g})\,z_g .
 \end{aligned}                                                        \tag{7}
$$
第一种只用来比较电势，第二种用于全部热展开系数。两种的接地逆均有阶至少零，因为基准极限仍连通。第一种代入可能产生负边，不需要在它上面计算自旋矩。第二种保留 $J_g$ 本身的阶 $\alpha_g$，且对每个代入后的系数
$$
                         \nu(\partial_g F)\ge \nu F-\sigma_g .        \tag{8}
$$
这里只是把 $\partial_g$ 改成相应扰动幅度的倒数乘 $\partial_{z_g}$。

在第一种代入中，电流转移恰有阶 $\delta(e,l)$。为覆盖超过任意整数的阶，可直接用接地逆的行列式公式代替有限阶 Neumann 余项。每个底边扰动在接地矩阵中秩一，所以分母行列式及计算 $T^0(e,l)$ 的加边框行列式对每个 $z_g$ 都多仿射，分母常数项有阶零。对任意一个平方自由单项式，先按形式 Neumann 展开计算商的对应系数，它由这些边的各个排列形成的转移路径给出，每个中间边贡献 $\epsilon\sqrt{J_g}$。其阶至少为 $\delta(e,l)$。再乘回分母，分母任何非常数项都具有严格正阶。于是分子系数的阶至少为 $\delta(e,l)$。在一条最小代价路径对应的单项式上，达到最小值的排列唯一，因为每走到下一条中间边时加上该边费用 $\tau_g>0$，最短路径的前缀都是最短的，各中间边距起点的最小累计费用严格递增。故分子有一个系数恰有此阶，证明断言。

对第一种代入，固定 $e=p-q,\ f=a-b$，写 $h_i=T^0(e,i-a)$，$\gamma_i=\nu h_i$。有
$$
 \begin{aligned}
    \delta_{i-p}&\ge\min(\delta_{i-k},\delta_{k-p}),\\
    \gamma_i+\delta_{i-p}&\ge\delta_e-1,\\
    \gamma_i+\delta_g&\ge\delta_e-\tau_g,\qquad
    \gamma_i+\delta_{k-p}\ge\delta_e-\tau_g
                                      \qquad(g=i-k).
 \end{aligned}                                                        \tag{9}
$$
第一行用刚证的电流阶和双线性。为证第二行，取 $u_i=T^0(f,i-p)$。在
$$
        \mathcal L(hu)_i=h_i f_i+u_i e_i-
               \sum_{g=i-k}J_g^{(1)}(h_i-h_k)(u_i-u_k)
$$
中，前两项阶至少为 $\delta_e$，和式每项的阶至少为
$\tau_g-1+\delta(e,g)+\delta_g\ge\delta_e-1$，
因为 $\nu J_g^{(1)}=\min(\alpha_g,\tau_g)\ge\tau_g-1$。在 $p$ 接地后取逆得到 $\nu(h_i u_i)\ge\delta_e-1$，且 $\nu u_i=\delta_{i-p}$，故第二行成立。若第三行首式不成立，由 $\nu(h_i-h_k)=\delta(e,g)$ 及 (6) 得 $\gamma_i=\gamma_k<\delta_e-\tau_g-\delta_g$。第二行就迫使 $u_i,u_k$ 的阶都严格大于 $\delta_g$，矛盾。末式用第一行即得。特别地，
$$
         \delta(e,g)+\min(\delta_g,\delta_{i-p},\delta_{k-p})
                                                \ge\delta_e-\tau_g .   \tag{10}
$$

换为第二种代入只会提高或保持各电势的阶，因为它把 $z_g$ 乘以有界因子。故 $\nu T^0(e,l)\ge\delta(e,l)$，(9)、(10) 全部保持。下面固定第二种代入。注意 (9) 第二行比第三行强，在弱边的微分上会用到这一区别。

## 按 Taylor 次数归纳

保留[低温路径证明 (4)–(7)](cold-path.md#精确差分方程)的 $T,V_f,B,R$ 记号。以下关于热展开的阶断言都逐项理解。具体地，若 $F=\sum_u t^u F_u(J)$，则 $\nu F\ge\lambda$ 表示对每个固定 $u$，代入 (7) 第二式后 $\nu(t^u F_u)\ge\lambda$。严格高阶及 $\equiv_\lambda$ 同理。先作关于 $t$ 的形式运算，再对每个系数代入电导并取阶。如此无需将一切整数次余项都视为比目标小。

在此意义下，[主项和导数规则 (14)–(17)](cold-path.md#主项和导数规则)仍成立，其中 (17) 只要求对**强边** $g$ 成立。为便于核对，主项式为当 $e,l$ 有公共端点 $p$ 时，
$$
 \begin{aligned}
     V_f(e,l)&\equiv_{\delta_e+\delta_l}
       T^0(e,f)T^0(l,f)+\frac t2\sum_{g=i-k}J_g
                T^0(e,g)T^0(l,g)\,W_g(p),\\
     W_g(p)&=V_f(g,g)+(d-1)\big(V_f(i-p,i-p)+V_f(k-p,k-p)\big),
                                      \qquad d=N-1 .                  \tag{11}
 \end{aligned}
$$
无向边只计一次。另有
$$
 \begin{aligned}
   \nu(T(e,l)-T^0(e,l))&\ge\delta(e,l)+1,\\
   \nu V_f(e,l)&\ge\max(\delta_e,\delta_l),\\
   \nu V_f(e,l)&\ge\delta_e+\delta_l\quad(e,l\text{ 有共同端点}).
 \end{aligned}                                                        \tag{12}
$$

证明按次数 $u$ 同时归纳。零次由 $T=T^0,\ V_f(e,l)=T^0(e,f)T^0(l,f)$ 的零次项得到，对强边的导数规则也可直接微分这两个因子。对新的次数，先证 (12) 首行，再证其余两行及 (11)，最后对强边微分 (11)。[精确差分式 (5)、(6)](cold-path.md#精确差分方程)中凡含 $t$ 的项只使用旧次数。其余唯一用到新次数的量是 $T(f,l)$，由 (12) 首行先处理。以下列出逐步比较，特别说明与强度有正下界时不同的部分。

### 转移与共点阶

在差分式 (5) 中取电势 $h$ 在 $l$ 的一端为零。$R(i,g,l)$ 的阶至少为 $\delta(g,l)$，每项的阶至少为
$2\tau_g+\gamma_i+\delta(g,l)\ge\delta(e,l)+\tau_g$，
因为 $\nu(tJ_g)=2\tau_g$。由此得到 (12) 第一行。

在差分式 (6) 中取 $h_a=0$，并设 $\delta_e\le\delta_l$。首行的比较不变，在 $\delta_e+\delta_l$ 阶只须保留 $T^0(e,f)T^0(l,f)$。末行各项都含 $tJ_g h_i$，中括号为
$$
       -\partial_g V_f(i-\bar l,l)
              +(\partial_f B(g,l))T(g,l)-B(g,l)V_f(g,l).
                                                                         \tag{13}
$$
由归纳假设与 (8)，第一项的阶至少为 $\delta_l-\sigma_g$。第二项由[差分式 (7)](cold-path.md#精确差分方程)和 (6) 至少为 $\delta_g+\delta(g,l)\ge\delta_l-\tau_g$。末项至少为 $\delta_l$。因 $2\tau_g-\sigma_g=\min(2,\tau_g)\ge1$，得到 (12) 第二行。

现设 $e,l$ 有公共端点 $p$。令 $\lambda=\delta_e-\tau_g-\gamma_i$，$\lambda'=\delta_e-1-\gamma_i$，略去 $h_i=0$ 的项。由 (9)，$g$ 自身、$i,k$ 到 $l$ 任一端点的边均有 $\delta$ 至少为 $\lambda$。其中 $i$ 到 $l$ 任一端点的边还有 $\delta$ 至少为 $\lambda'$。将 $i-\bar l$ 拆成到 $l$ 两端的两条边的平均，$g$ 拆成 $(i-p)-(k-p)$，$\bar g-\bar l$ 拆成四条边的平均，得到
$$
 \begin{aligned}
       \nu V_f(i-\bar l,l)&\ge\lambda'+\delta_l,\\
       \nu V_f(g,l)&\ge\lambda+\delta_l,\\
       \nu V_f(g,\bar g-\bar l)&\ge\lambda+\delta_g .
 \end{aligned}                                                        \tag{14}
$$
因而 (13) 第一项连同外面的 $tJ_g h_i$ 有阶至少
$$
            \delta_e+\delta_l+\min(2,\tau_g)-1 .
$$
第二项同外因子的阶至少为 $\delta_e+\delta_l$，末项则严格更高。故 (12) 第三行成立。

### 导数只须在强边上取主项

在所需的阶上，(13) 首项可换成
$$
                      T^0(l,g)V_f(i-\bar l,g).
$$
对强边 $g$，$\lambda=\lambda'$，由旧次数的[强边导数规则 (17)](cold-path.md#主项和导数规则)得到，详见[同一换项 (19)](cold-path.md#主项的离散分部)。对弱边 $g$，$\tau_g>1$，所以原来的首项连同外因子严格超阶。替换后的项也严格超阶，因为
$$
    \nu V_f(i-\bar l,g)\ge\lambda'+\delta_g,\qquad
           \nu T^0(l,g)\ge\delta_l-\tau_g-\delta_g .
$$
这里 $g$ 与所拆的两条边均有公共点 $i$。

这样 (13) 连同外因子只保留
$$
 tJ_g h_i T^0(l,g)
       \left[V_f(i-\bar l,g)-d\,V_f(g,\bar g-\bar l)\right].
$$
误差中的 $T-T^0$ 由 (12) 第一行多出一阶，$B$ 的导数比较同 (14)。按[两方向求和及离散分部](cold-path.md#主项的离散分部)得到 (11)，所用的分部公式是电导代入第二种扰动后的精确恒等式。最后把 $V_f(i-\bar l,i-\bar l)$ 换成 $V_f(i-p,i-p)$ 时，差的阶至少为 $\min(\delta_{i-p}+\delta_l,2\delta_l)$。外因子现在有阶 $2\tau_g+\delta(e,g)+\delta(l,g)$ 或更高，故 (10) 仍给严格超阶。

### 保持强边导数规则

为完整起见，固定强边 $g$，仍取 $e,l$ 共点 $p$，不再要求 $\delta_e,\delta_l$ 的次序。要证
$$
 \begin{aligned}
 \partial_g V_f(e,l)&\equiv_{\delta_e+\delta_l-1}0
                  &&(\delta_g\ge\max(\delta_e,\delta_l)),\\
 \partial_g V_f(e,l)&\equiv_{\delta_e+\delta_l-1}
                      -T^0(l,g)V_f(e,g)
                  &&(\delta_g\ge\delta_e,\ g\text{ 与 }e\text{ 共点}).
 \end{aligned}                                                        \tag{15}
$$
对 (11) 微分，只损失一个单位，因为 $\sigma_g=1$。将求和边改记 $b=i-k$，取
$\mu_b=\min(\delta_b,\delta_{i-p},\delta_{k-p})$。若 $\delta_g\ge\delta_e$，则
$$
                \delta(e,g)+\delta(g,b)+\mu_b\ge\delta_e-\tau_b .
$$
对 $\delta_b$ 用 (6)。对 $\delta_{i-p}$，取 $g$ 的一端 $x$，由 (10)
$\delta_{x-p}\ge\delta_e-1-\delta(e,g)$、
$\delta_{i-x}\ge\delta_g-\tau_b-\delta(g,b)$，再用 (9) 的点对三角式，$k$ 同理。

因此对 $T^0(e,b)$ 求导换成 $-T^0(e,g)T^0(g,b)$ 后，这个求和项仍有阶至少 $\delta_e+\delta_l$，用的是
$$
       2\tau_b+\delta(e,g)+\delta(g,b)+\delta(l,b)+2\mu_b
                                               \ge\delta_e+\delta_l .
$$
同样导数落在 $T^0(e,f)$ 或 $J_b$ 上不损失单位，因为只有 $b=g$ 时后者才有贡献。对于 $W_b(p)$ 中任一 $V_f(v,v)$，
$$
      2\tau_b+\delta(e,b)+\delta(l,b)+2\delta_v\ge\delta_e+\delta_l .
$$
若严格，求导后严格大于 $\delta_e+\delta_l-1$。若取等，则 $\delta_v\le\delta_e-\tau_b<\delta_e$，故旧次数的 (15) 第一行足以给出同样的严格不等式。

若 $\delta_g\ge\max(\delta_e,\delta_l)$，两条转移边均照此处理，得 (15) 第一行。否则在第二行的情形，只有 $T^0(l,f)$ 和 $T^0(l,b)$ 的导数须保留。设 $g,e$ 共点 $p'$。对照 (11)，尚需将
$$
           tJ_b T^0(l,g)T^0(e,b)T^0(g,b) W_b(p)
$$
中的 $p$ 换成 $p'$。由极化，$i$ 端点引起的差正比于
$V_f(p'-p,i-p)+V_f(p'-p,i-p')$，各项适用 (12) 共点界。分别用
$$
 \begin{aligned}
  \delta(l,g)+\delta(g,b)+\delta_{i-p}
            &\ge \delta(l,b)-1+\delta_{i-p}
                                  \ge\delta_l-1-\tau_b,\\
  \delta(l,g)+\delta(g,b)+\delta_{i-p'}
            &\ge\delta(l,g)+\delta_g-\tau_b
                                  \ge\delta_l-1-\tau_b .
 \end{aligned}
$$
因有 $2\tau_b$ 的外因子，这些差的阶至少为 $\delta_e+\delta_l$，$k$ 同理。故可用刚证的 (11) 合并为 $-T^0(l,g)V_f(e,g)$，得到 (15) 第二行，完成逐次数归纳。

## 有限截断的正性

把 $z$ 置零，恢复作用 $N J/t$，令 $\eta=1/N$。对 $e=l$，(11) 变为
$$
 \begin{aligned}
 V_{\eta,f}(e,e)\equiv_{2\delta_e}{}&
       T^0(e,f)^2+\frac t2\sum_{g=i-k}J_g T^0(e,g)^2\\
   &\cdot\big[\eta V_{\eta,f}(g,g)+(1-2\eta)
     (V_{\eta,f}(i-p,i-p)+V_{\eta,f}(k-p,k-p))\big].
 \end{aligned}                                                       \tag{16}
$$
仍是关于每个 Taylor 次数的等价。按[系数的多项式依赖](saddle-cold.md#低温系数的多项式依赖)，每个固定次数的系数是 $\eta$ 的多项式，用有限多个固定正 $\eta$ 插值，(16) 及相应的阶下界也适用于 $\eta=0$。

对任一固定 $\eta=0$ 或 $\eta=1/N$，每个测量点对 $e$ 的所有阶为 $2\delta_e$ 的 Taylor 项均有正的首项，且至少有一个这样的项出现在次数至多 $m$ 处。按 $\delta_e$ 从小到大归纳。事实上在 (16) 中能贡献的每个新测量对 $v$ 必有 $\delta_v\le\delta_e-\tau_g$，因为
$\nu T^0(e,g)\ge\delta(e,g)$ 并有 (10)。故首项符号由归纳成立，系数均非负。

若直接项没有达到该阶，选一条最小代价路径的首个中间边 $g=i-k$，有
$$
                 b(e,g)+\tau_g+\delta_g=\delta_e .
$$
由 (9) 第一行及 (10)，
$\min(\delta_{i-p},\delta_{k-p})=\delta_g$。所以即使 $\eta=0$ 而 $V_{\eta,f}(g,g)$ 的系数消失，两端点项中仍有一个达到所需的阶。若 $N=2$，则用 $V_{\eta,f}(g,g)$ 自身。每次选出的新测量对都严格降低 $\delta$，非零点对总数至多为 $m$，故递推使用的 $t$ 次数至多为 $m$，无需所有 $\delta$ 都小于某个整数。

现在固定 $R=m+2$。(16) 及正性给
$[V_{\eta,f}(e,e)]\asymp \mathcal W_t(e,f)$，常数先允许依赖固定 $\eta$ 和子列。由 (4)、(5)，截断外误差是更小量，故反例子列论证给每个固定 $N$ 和鞍点的统一比较。再在这个固定截断上对 $\eta$ 作多项式插值，有限个正插值点的上界给出
$$
       |[V_{\eta,f}(e,e)]-[V_{0,f}(e,e)]|\lesssim\eta\,\mathcal W_t(e,f).
$$
用 (5) 第二项补回余项，得到 $V$ 的相对误差 $O(1/N)$。由[归一化恒等式 (2)](saddle-cold.md#归一化)及二点 $g=G+O(t/N)$，得小 $t$ 下的 (3)。结合有限个较小分量数的对应估计，得到 (2) 的全分量一致性。余下温区的 (3) 用[缩放耦合有上界的定理](saddle-path.md#结论)，证明完成。

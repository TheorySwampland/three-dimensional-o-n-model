# 物理恒磁源和固定磁密度自由能的连续唯一性

**研究推导，待复核。** 用[实恒源的高层窗口](descent.md)及[共同热压强](../diagonal/bulk.md)。固定原 GG 参数、配平与三向整数周期 $K$，$\epsilon=d5^{-N}$，$C_e=e^2/(4\pi^2)$，实质量平方平移 $t$。在物理边长 $R=n\epsilon$ 的立方环面乘 $e^{RH\cdot K}$，$H\in\mathbb R^3$ 按物理单位。$B=K/R^2$ 按单位磁通计。$G_N(t,H)$ 与 $A_N(t,B)$ 分别为[每物理体积的恒源压强增量和指定密度代价](../insertion/burden.md)，$P_N(t)$ 为扣去零点切线的无源热压强。每层先送体积，随后去格距。

## 结论

有唯一极限，全部变量在各自实紧集上一致，
$$
    \boxed{\quad
       G_N(t,H)\longrightarrow G(t,H),\qquad
       A_N(t,B)\longrightarrow A(t,B),\qquad
       P_N(t)+G_N(t,H)\longrightarrow P(t)+G(t,H) .
    \quad}                                                          \tag{1}
$$
$P$ 是原来的共同热压强。$G,A$ 在磁变量上互为凸共轭，按坐标独立反号与置换不变。$G(t,0)=A(t,0)=0$。固定 $H$ 时 $G$ 随 $t$ 不减，固定 $B$ 时 $A$ 随 $t$ 不增。仍有
$$
       0\le G(t,H)\le C_e |H|^2/2,\qquad
            A(t,B)\ge |B|^2/(2C_e).
$$
相反方向在大磁源与大密度时有[同一主项 (2)](../insertion/burden.md#结论)。本文另证明 $H=0$ 处的一阶可微性、无平台时 $A$ 在所有密度处的一阶可微性，以及固定大正质量时 $A$ 梯度的 Lipschitz 界。一般非零源点并未断言处处可微。

## 在共同高度上读取周期

取共同容许边长，$M=n5^{-N}$，物理体积 $V=(dM)^3$。停止于固定 $h<N$。在高度 $h$ 的原终点窗口中设
$$
        K_h(U)_l=\frac{1}{2\pi}
              \sum_{p\in\Sigma_l} \arg U(\partial p) ,
$$
$\Sigma_l$ 是垂直第 $l$ 轴的整个定向截面，面取约定的星号方向。小主角给闭性，所有这些和皆为整数。在[实际高层窗口事件](../diagonal/guard.md#结论)上 $K_h=K$，由[真实提升与线性平均](../diagonal/entropy.md#熵与逐层涨落)逐级得到。具体地，对 $5$ 倍平均把一个粗截面铺回细格，对每个偏移都恰为一个完整平移截面，细格闭性给相同的整数。

将终点窗 $\mathcal W_h$ 加上 $|Z_h|\le\ell_h^2$ 和 $|\arg U_h(\partial p)|\le C_*g_h\ell_h^6$ 得 $\mathcal W_h^+$，与[修复后的全成功事件](descent.md#结论)取相同常数。记
$$
      J_{N,M,h}(t,H)=
       \int_{\mathcal W_h^+}
           \exp\{-V_h(Z,U;t)+R H\cdot K_h(U)\}\,d\mathrm{vol}(Z,U),
$$
$V_h$ 表[高处有效作用](coarseform.md#结论)。由[恒源下的截断下界 (1)](descent.md#结论)，同时用于 $H$ 和零，再按[空结构有效密度 (3)](../diagonal/cut.md#有效密度)逐点比较，有
$$
    \left|\frac1V\log\mathbb E_{N,n,t}e^{RH\cdot K}
      -\frac1V\log\frac{J_{N,M,h}(t,H)}{J_{N,M,h}(t,0)}\right|
             \le C\ell_h^{-\beta}+\frac{\log 2}{V} .               \tag{2}
$$
确实终点域的附加限制只读同一个高度的坐标，截断正积分允许直接插入。两份真空常数与归一因子精确相消，逐站误差除以体积为 $O(e^{-c\ell_h})$。原恒源的指数不需按体积作有界截断。

取任两列 $N_i,N'_i\to\infty$，对每一对在共同 $M_i$ 上逼近两份固定层压强。可令 $M_i$ 为全部所需的容许倍数并最终被每个固定整数整除，取冻结或实际有限体积配平均可。因为[定层恒源极限](../diagonal/bias.md#同一周期表的平移拼接)与这些周期、冻结误差无关。固定 $h$ 后，$\mathcal W_h^+$、$K_h$、参考体积在两份积分完全一致。按[稳定轨道的逐站比较 (5)](../diagonal/bulk.md#真空项与稳定轨道)，每站差趋零。对正积分取对数再除体积，只损失固定因子 $a_h^{-3}$。由 (2)，两列压强之差上极限至多 $2C\ell_h^{-\beta}$。令 $h\to\infty$ 得到恒源压强逐点唯一。

每层 $P_N+G_N$ 联合凸且有共同局部上、下界，故压强收敛在实紧集上一致。用[全密度双边界及对偶](../insertion/burden.md#同时的曲线聚点)，共轭中对紧集参数可把极值点一致限制在一只紧集，给出 $A_N$ 的结论。原点归一、对称性与质量序均从[定层对偶](../diagonal/magnet.md#结论)传递。

## 周期原子与大偏差

若 $t_N\to t$，在每个固定层沿 $K=k_n$，$k_n/R^2\to B_N$，且 $B_N\to B$，则
$$
     \lim_N\lim_n -V^{-1}\log
                   \mathbb P_{N,n,t_N}\{K=k_n\}=A(t,B).
                                                                    \tag{3}
$$
直接用[固定层的单个扇区](../diagonal/magnet.md#结论)。若以 $H_N\to H$ 的物理恒源改权，则右端改成
$$
              A(t,B)-H\cdot B+G(t,H) .                             \tag{4}
$$
这也是在先送周期再送格距的速度 $V$ 下，$K/R^2$ 的好速率函数。确实固定层各有相应大偏差上下界。闭集先用 $A_N$ 的统一二次下界把极小点限制在有界区域，再用局部一致收敛。开集取任意给定点附近的单个原子即可。故倾斜后 $K/R^2$ 指数集中到 $\partial_H G(t,H)$ 的任意邻域。特别若该点可微，则以此顺序趋向 $\nabla_H G(t,H)$，二次尾给所有固定次矩收敛。

## 导数与平台

固定 $t$，略去第一个参数。$G$ 在原点可微，$\nabla G(0)=0$，由二次夹逼立即得到。定义
$$
       \mathcal P=\{H:G(H)=0\}=\partial A(0),\qquad
       h_*=\max\{u\ge0:u e_1\in\mathcal P\}.
$$
$\mathcal P$ 是紧凸集。由独立反号及置换对称，
$$
       \{H:\|H\|_1\le h_*\}\subset\mathcal P
                          \subset\{H:\|H\|_\infty\le h_*\}.
$$
因此 $h_*=0$ 当且仅当 $A$ 在零可微。由[定层的双副本不等式](../insertion/burden.md#同时的曲线聚点)取极限，又有
$$
  \boxed{\begin{aligned}
       A(B+D)+A(B-D)-2A(B)&\le2A(D),\\
       G(H+K')+G(H-K')-2G(H)&\ge2G(K') .
  \end{aligned}}                                                     \tag{5}
$$
第二式在两个共轭中用 $B+D,B-D$ 作试值，对 $B,D$ 各自取上确界。对任意 $z,z'\in\partial A(B)$，第一式给
$$
           (z-z')\cdot D\le2A(D) .
$$
将 $D$ 缩至零，读 $A$ 的方向导数，即有
$$
               \partial A(B)-\partial A(B)\subset 2\mathcal P .
$$
故 $h_*=0$ 时 $A$ 在每个 $B$ 上可微。此时 $G$ 严格凸，直接用 (5) 第二式也可看出。

对所有充分大的固定 $t$，由[贯穿磁通的两面估计](../diagonal/penetration.md#结论)可取 $D_t<\infty$ 使
$$
        A(B)\le D_t |B|^2/2,\qquad G(H)\ge |H|^2/(2D_t),
                   \qquad D_t\to C_e^{-1}\quad(t\to\infty).
$$
先选任意大的固定比较参数，再选停止高度，所得有限物理门槛以上由质量序一致成立，故有最后的极限。由 (5)，$G(H)-|H|^2/(2D_t)$ 中点凸且连续，因而凸。对 $B_i\in\partial G(H_i)$ 有
$$
        (B_1-B_2)\cdot(H_1-H_2)
                    \ge D_t^{-1}|H_1-H_2|^2 .
$$
代入 $H_i=\nabla A(B_i)$ 即得 $\nabla A$ 全局 $D_t$-Lipschitz。上述结论不将 $G$ 的强凸性当作 $G$ 自身可微的证明。

一般情形下每个固定 $t$ 的 $G,A$ 都在磁变量上几乎处处可微，沿每条直线例外至多可数。$P+G$ 在全部变量上联合凸，故联合可微点的有限格热、磁斜率均由同一个极限确定。精确地，两者按共用零点中心的负热均值密度和 $\mathbb E_H K/R^2$ 读取，在每个固定层取斜率聚点，再令 $(t_N,H_N)\to(t,H)$。用固定正、负步长的差商夹住再缩步长即得。对 $G$ 自身的质量导数，还需减掉零源的 $P'$，此时要求该质量也为 $P$ 的可微点。
